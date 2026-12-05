"""End-to-end checks for the Group 5 MoE agent. Run: python -m unittest discover -s tests -v"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "jpmorgan_quantum"
SLOTS = [f"E{i}" for i in range(1, 8)]


def run(*args, check=True):
    return subprocess.run([sys.executable, *map(str, args)], cwd=ROOT, check=check,
                          capture_output=True, text=True)


def filled_case():
    case = json.loads((ROOT / "cases" / "case_template.json").read_text(encoding="utf-8"))
    return {k: f"Test value for {k}" for k in case}


class FrozenCore(unittest.TestCase):
    def test_frozen_core_intact(self):
        self.assertIn("FROZEN CORE INTACT", run(ROOT / "tools/check_frozen_core.py").stdout)

    def test_specialist_pins_match(self):
        import hashlib
        for e in json.loads((ROOT / "records/specialists.json").read_text(encoding="utf-8")):
            agent = ROOT / e["folder"]
            digest = hashlib.sha256((agent / "specialist_instructions.md").read_bytes()).hexdigest()
            self.assertEqual(digest, e["instructions_sha256"], e["slot"])
            meta = json.loads((agent / "agent_metadata.json").read_text(encoding="utf-8"))
            self.assertEqual(meta, e["metadata"], e["slot"])


class Pipeline(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_template_is_rejected_until_filled(self):
        r = run(ROOT / "orchestrate.py", "prepare", ROOT / "cases/case_template.json", self.tmp / "r", check=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("Clarify required intake field", r.stderr)

    def test_prepare_and_collect_generic_case(self):
        case = self.tmp / "case.json"
        case.write_text(json.dumps(filled_case()), encoding="utf-8")
        rd = self.tmp / "run"
        self.assertIn("Prepared 7 packets", run(ROOT / "orchestrate.py", "prepare", case, rd).stdout)
        for s in SLOTS:
            self.assertTrue((rd / "packets" / f"{s}.txt").exists())
        self.assertTrue((rd / "combined_prompt.txt").exists())
        # no outputs yet -> all unavailable
        out = run(ROOT / "orchestrate.py", "collect", rd).stdout
        self.assertEqual(out.count("unavailable"), 7)
        # one invalid output is reported, not fatal
        (rd / "outputs" / "E2.json").write_text('{"agent": {}}', encoding="utf-8")
        run(ROOT / "orchestrate.py", "collect", rd)
        panel = {p["slot"]: p for p in json.loads((rd / "panel.json").read_text(encoding="utf-8"))}
        self.assertEqual(panel["E2"]["status"], "invalid")
        self.assertTrue((rd / "synthesis_prompt.txt").exists())

    def test_changed_intake_needs_new_run_dir(self):
        case = self.tmp / "case.json"
        case.write_text(json.dumps(filled_case()), encoding="utf-8")
        rd = self.tmp / "run"
        run(ROOT / "orchestrate.py", "prepare", case, rd)
        changed = filled_case(); changed["organization"] = "Different org"
        case.write_text(json.dumps(changed), encoding="utf-8")
        r = run(ROOT / "orchestrate.py", "prepare", case, rd, check=False)
        self.assertIn("fresh run directory", r.stderr)


@unittest.skipUnless(EXAMPLE.exists(), "example run not present")
class ExampleRun(unittest.TestCase):
    def test_bundled_outputs_validate(self):
        for s in SLOTS:
            r = run(ROOT / "tools/validate_response.py", EXAMPLE / "run/outputs" / f"{s}.json")
            self.assertIn("VALIDATION PASSED", r.stdout, s)

    def test_example_reproduces_packets_and_all_valid(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            rd = tmp / "run"
            run(ROOT / "orchestrate.py", "prepare", EXAMPLE / "cases/jpmorgan_quantum.json", rd)
            for s in SLOTS:
                self.assertEqual((rd / "packets" / f"{s}.txt").read_bytes(),
                                 (EXAMPLE / "run/packets" / f"{s}.txt").read_bytes(), s)
                shutil.copy(EXAMPLE / "run/outputs" / f"{s}.json", rd / "outputs")
            self.assertEqual(json.loads((rd / "dispatch.json").read_text(encoding="utf-8")),
                             json.loads((EXAMPLE / "run/dispatch.json").read_text(encoding="utf-8")))
            out = run(ROOT / "orchestrate.py", "collect", rd).stdout
            self.assertEqual(out.count(" valid"), 7, out)
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
