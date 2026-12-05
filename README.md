# Group 5 — Emerging Technology Mixture-of-Experts Agent

MASY1-GC 1800 · Zijin Su, Wenjie Zhang, Yurui Zhou, Zonghan Yang

A case-neutral, seven-specialist Mixture-of-Experts (MoE) agent for assessing an emerging technology for a specific organization. You fill in one case intake; the orchestrator builds one prompt packet per specialist, collects and validates their JSON answers, and assembles a management-synthesis prompt that produces a CTO decision brief. No API key is required: packets are submitted to a chat model by the operator.

## The seven specialists

| Slot | Specialist | Folder |
|---|---|---|
| E1 | Disruption (provisional Lab 3 Creation slot) | `agents/disruption_agent` |
| E2 | Innovation classification | `agents/innovation_classification_agent` |
| E3 | Promethean significance | `agents/team_promethean_agent` |
| E4 | Diffusion | `agents/diffusion_agent` |
| E5 | Adoption action | `agents/team_adoption_agent` |
| E6 | Organizational readiness | `agents/organizational_adoption_agent` |
| E7 | Technology landscape | `agents/team_landscape_agent` |

Each specialist's `specialist_instructions.md` and `agent_metadata.json` are pinned by SHA-256 in `records/specialists.json`; their lineage is in `records/E1_source_record.md` … `E7_source_record.md`.

## Repository layout

```
orchestrate.py            prepare packets / collect + validate outputs / build synthesis prompt
synthesis.md              management-synthesis policy (seven answers -> one decision)
core/                     FROZEN scaffold: common instructions, input + output JSON schemas
tools/                    FROZEN helpers: build_prompt, validate_response, check_frozen_core, new_agent
FROZEN_CORE_SHA256.txt    hashes of the frozen core
agents/                   the seven pinned specialist prompts + metadata
records/                  specialist inventory and agent source records
cases/case_template.json  blank case intake (fill in every REPLACE field)
templates/                evidence register template, CTO report template
tests/                    automated end-to-end checks
examples/jpmorgan_quantum reference run only (original submission), not the default case
```

## Run the agent on a new case

```bash
python -m pip install -r requirements.txt
python tools/check_frozen_core.py               # FROZEN CORE INTACT

cp cases/case_template.json cases/my_case.json  # fill every REPLACE field
python orchestrate.py prepare cases/my_case.json runs/my_case
```

This writes `runs/my_case/packets/E1.txt` … `E7.txt`, `dispatch.json` (hashes binding packets to the case) and `combined_prompt.txt`.

1. **Independent mode (recommended):** submit each `packets/E#.txt` in a separate chat. Save each JSON answer as `runs/my_case/outputs/E#.json`. Keep the first failed attempt elsewhere in the run directory before retrying once on the same packet.
   **Single-session mode:** submit `combined_prompt.txt` once; it returns seven labelled assessments plus the synthesis (shared model context).
2. Check any single answer: `python tools/validate_response.py runs/my_case/outputs/E1.json`
3. Collect: `python orchestrate.py collect runs/my_case` → `panel.json` (each slot valid / invalid / unavailable) and `synthesis_prompt.txt`.
4. Submit `synthesis_prompt.txt` to get the management brief, then write the CTO report from `templates/CTO_Report_template.md`, citing sources from your evidence register (`templates/evidence_register_template.json` → `records/evidence.json`).

A changed intake needs a new run directory; `prepare` refuses to overwrite a run with a different case.

## Tests

```bash
python -m unittest discover -s tests -v
```

Covers the frozen core, the specialist pins, template rejection, prepare/collect on a generic case, missing and invalid output handling, and (if `examples/` is present) byte-identical reproduction of the reference run's packets with all seven bundled outputs valid.

## Provenance

The frozen core is byte-identical to the supplied MASY1800 scaffold and the seven specialist instructions and metadata are unchanged from the team packages. The Lab 3 Disruption scope provisionally fills the Creation slot. The readiness slot uses Zonghan Yang's individual candidate because a team-approved Lab 8 version was unavailable. Lab 5 and Lab 9 endorsement status is unverified in their supplied records.

Changes from the submitted package: the JPMorgan Chase case, its run, evidence register and CTO report moved to `examples/jpmorgan_quantum/`; `synthesis.md` had its two quantum-specific sentences generalized (the original is kept as `examples/jpmorgan_quantum/synthesis_original.md`); a blank case template, evidence-register and CTO-report templates, and tests were added.
