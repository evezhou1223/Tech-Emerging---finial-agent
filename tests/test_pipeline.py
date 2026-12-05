"""End-to-end checks for the Group 5 MoE agent. Run: python -m unittest discover -s tests -v"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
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


def stub_response(metadata):
    """A schema-valid placeholder answer carrying the pinned identity of one specialist."""
    text = "Synthetic test answer"
    return {
        "agent": metadata,
        "analytical_question": text, "general_et_finding": text, "application_finding": text,
        "organization_specific_finding": text,
        "evidence": [{"claim": text, "source_or_reference": "S1", "date_or_recency": "2026-12-05",
                      "evidence_type": "test", "notes": text}],
        "contrary_evidence_or_limitations": [text], "confidence_and_uncertainty": text,
        "value_opportunity_implication": text, "risk_governance_implication": text,
        "recommendation_management_implication": text, "change_monitoring_triggers": [text],
        "abstention_or_more_information_needed": [],
    }


class FullPanel(unittest.TestCase):
    def test_all_seven_valid_end_to_end(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            case = tmp / "case.json"
            case.write_text(json.dumps(filled_case()), encoding="utf-8")
            rd = tmp / "run"
            run(ROOT / "orchestrate.py", "prepare", case, rd)
            dispatch = json.loads((rd / "dispatch.json").read_text(encoding="utf-8"))
            for e in dispatch:
                out = rd / "outputs" / f"{e['slot']}.json"
                out.write_text(json.dumps(stub_response(e["metadata"])), encoding="utf-8")
                self.assertIn("VALIDATION PASSED", run(ROOT / "tools/validate_response.py", out).stdout)
            out = run(ROOT / "orchestrate.py", "collect", rd).stdout
            self.assertEqual(out.count(" valid"), 7, out)
            # a response claiming the wrong identity is rejected
            bad = stub_response({"name": "x", "specialty": "y", "version": "z"})
            (rd / "outputs" / "E1.json").write_text(json.dumps(bad), encoding="utf-8")
            run(ROOT / "orchestrate.py", "collect", rd)
            panel = json.loads((rd / "panel.json").read_text(encoding="utf-8"))
            self.assertEqual(panel[0]["status"], "invalid")
        finally:
            shutil.rmtree(tmp)


class SystemVersion(unittest.TestCase):
    def test_system_manifest_matches(self):
        """Every file that defines system behaviour matches SYSTEM_MANIFEST_SHA256.txt (version group5-moe-v1.0)."""
        import hashlib
        for line in (ROOT / "SYSTEM_MANIFEST_SHA256.txt").read_text().splitlines():
            expected, rel = line.split("  ", 1)
            self.assertEqual(hashlib.sha256((ROOT / rel).read_bytes()).hexdigest(), expected, rel)


class ContextContrast(unittest.TestCase):
    """Same technology, two organizations: specialist instructions stay identical, only case context changes."""

    def test_context_changes_only_case_section(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            packets = {}
            for name, org in (("a", "Regional hospital network"), ("b", "Global logistics firm")):
                case = filled_case()
                case["emerging_technology"] = "Same technology for both runs"
                case["organization"] = org
                path = tmp / f"{name}.json"
                path.write_text(json.dumps(case), encoding="utf-8")
                run(ROOT / "orchestrate.py", "prepare", path, tmp / name)
                packets[name] = {s: (tmp / name / "packets" / f"{s}.txt").read_text(encoding="utf-8") for s in SLOTS}
            for s in SLOTS:
                a, b = packets["a"][s], packets["b"][s]
                self.assertNotEqual(a, b, s)
                self.assertEqual(a.split("# CASE CONTEXT")[0], b.split("# CASE CONTEXT")[0], s)
                self.assertIn("Regional hospital network", a)
                self.assertNotIn("Regional hospital network", b)
        finally:
            shutil.rmtree(tmp)


class SavedTestEvidence(unittest.TestCase):
    def test_saved_specialist_responses_validate(self):
        files = sorted((ROOT / "test_evidence").rglob("responses/*.json"))
        self.assertTrue(files)
        for f in files:
            self.assertIn("VALIDATION PASSED", run(ROOT / "tools/validate_response.py", f).stdout, f.name)


class SampleRun(unittest.TestCase):
    """Saved runs reproduce their packets from their intake and all seven outputs collect as valid."""

    def check_run(self, case, saved):
        tmp = Path(tempfile.mkdtemp())
        try:
            rd = tmp / "run"
            run(ROOT / "orchestrate.py", "prepare", case, rd)
            for s in SLOTS:
                self.assertEqual((rd / "packets" / f"{s}.txt").read_bytes(), (saved / "packets" / f"{s}.txt").read_bytes(), s)
                shutil.copy(saved / "outputs" / f"{s}.json", rd / "outputs")
            out = run(ROOT / "orchestrate.py", "collect", rd).stdout
            self.assertEqual(out.count(" valid"), 7, out)
        finally:
            shutil.rmtree(tmp)

    def test_quantum_run_reproduces(self):
        self.check_run(ROOT / "cases/quantum_computing_specialty_chemicals.json", ROOT / "runs" / "quantum_computing")

    def test_slm_system_test_reproduces(self):
        self.check_run(ROOT / "cases/tests/slm_claims_summaries_test.json", ROOT / "runs" / "tests" / "slm_claims_summaries")

    def test_component_c_quantum_jpmorgan_reproduces(self):
        self.check_run(ROOT / "cases/quantum_computing_jpmorgan.json", ROOT / "runs" / "component_c" / "quantum_jpmorgan")


if __name__ == "__main__":
    unittest.main()
