"""Build independent specialist packets and assemble a management synthesis packet."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from jsonschema import Draft202012Validator, ValidationError

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare(case_path, run, panel):
    subprocess.run([sys.executable, str(ROOT / "tools/check_frozen_core.py")], check=True)
    case = read(case_path)
    schema = read(ROOT / "core/input_schema.json")
    Draft202012Validator(schema).validate(case)
    for field in schema["required"]:
        if not case[field].strip() or case[field].strip().upper().startswith("REPLACE"):
            raise ValueError(f"Clarify required intake field {field} before dispatch")
    run.mkdir(parents=True, exist_ok=True)
    (run / "outputs").mkdir(exist_ok=True)
    packets = run / "packets"
    packets.mkdir(exist_ok=True)
    stored_case = run / "intake.json"
    if stored_case.exists() and digest(stored_case) != digest(case_path):
        raise ValueError("Use a fresh run directory when changing case intake")
    stored_case.write_bytes(case_path.read_bytes())
    manifest = []
    for expert in panel:
        agent = ROOT / expert["folder"]
        if digest(agent / "specialist_instructions.md") != expert["instructions_sha256"]:
            raise ValueError(f"Specialist instructions changed for {expert['slot']}")
        if read(agent / "agent_metadata.json") != expert["metadata"]:
            raise ValueError(f"Metadata changed for {expert['slot']}")
        path = packets / f"{expert['slot']}.txt"
        subprocess.run(
            [sys.executable, str(ROOT / "tools/build_prompt.py"), "--agent", str(agent),
             "--case", str(stored_case), "--out", str(path)],
            check=True, capture_output=True, text=True,
        )
        packet_case = path.read_text(encoding="utf-8").split("# CASE CONTEXT\n", 1)[1]
        assert json.loads(packet_case.split("\n# REQUIRED OUTPUT SCHEMA", 1)[0]) == case
        manifest.append({**expert, "case_sha256": digest(stored_case), "packet_sha256": digest(path)})
    write(run / "dispatch.json", manifest)
    shared = (ROOT / "core/common_instructions.md").read_text(encoding="utf-8")
    policy = (ROOT / "synthesis.md").read_text(encoding="utf-8")
    schema_text = (ROOT / "core/output_schema.json").read_text(encoding="utf-8")
    roles = []
    for expert in panel:
        instructions = (ROOT / expert["folder"] / "specialist_instructions.md").read_text(encoding="utf-8")
        roles.append(f"## {expert['slot']} {expert['role']}\n{expert['status']}\n"
                     f"Pinned identity: {json.dumps(expert['metadata'], ensure_ascii=False)}\n{instructions}")
    combined = [
        "# Group 5 combined agent",
        "Apply every specialist once to the shared case. Interpret the frozen single-response "
        "instruction as the schema for each slot. Return seven labeled JSON objects and then the management brief. "
        "Keep the slot judgments separate until synthesis. A combined session shares model context.",
        shared, *roles, "## Common specialist JSON schema", schema_text, "## Shared case",
        stored_case.read_text(encoding="utf-8"), "## Synthesis instructions", policy,
    ]
    (run / "combined_prompt.txt").write_text("\n\n".join(combined), encoding="utf-8")
    print(f"Prepared {len(manifest)} packets on one case")


def collect(run):
    case_file = run / "intake.json"
    manifest = read(run / "dispatch.json")
    validator = Draft202012Validator(read(ROOT / "core/output_schema.json"))
    results = []
    for expert in manifest:
        slot = expert["slot"]
        packet = run / "packets" / f"{slot}.txt"
        if digest(case_file) != expert["case_sha256"] or digest(packet) != expert["packet_sha256"]:
            raise ValueError(f"Run inputs changed for {slot}")
        output = run / "outputs" / f"{slot}.json"
        entry = {key: expert[key] for key in ("slot", "role", "status", "metadata", "case_sha256", "packet_sha256")}
        entry["lineage_status"] = entry.pop("status")
        if not output.exists():
            results.append({**entry, "status": "unavailable"})
            continue
        try:
            response = read(output)
            validator.validate(response)
            if response["agent"] != expert["metadata"]:
                raise ValueError("Agent identity differs from the pinned metadata")
        except (ValueError, OSError) as exc:
            results.append({**entry, "status": "invalid", "reason": str(exc)})
        except ValidationError as exc:
            results.append({**entry, "status": "invalid", "reason": exc.message})
        else:
            results.append({**entry, "status": "valid", "output_sha256": digest(output), "response": response})
    write(run / "panel.json", results)
    policy = (ROOT / "synthesis.md").read_text(encoding="utf-8")
    payload = {"intake": read(case_file), "panel": results}
    (run / "synthesis_prompt.txt").write_text(
        policy + "\n\n## Run data\n\n" + json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("Panel statuses:", ", ".join(f"{r['slot']} {r['status']}" for r in results))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("prepare")
    build.add_argument("case", type=Path)
    build.add_argument("run", type=Path)
    gather = commands.add_parser("collect")
    gather.add_argument("run", type=Path)
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.case.resolve(), args.run.resolve(), read(ROOT / "records/specialists.json"))
    else:
        collect(args.run.resolve())


if __name__ == "__main__":
    main()
