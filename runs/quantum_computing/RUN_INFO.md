# Run record: quantum_computing

| Item | Value |
|---|---|
| System version | group5-moe-v1.0 (system manifest digest `20100b96061a`) |
| Case | `cases/quantum_computing_specialty_chemicals.json` (hypothetical organization; context chosen by the team on 2026-12-05) |
| Evidence | `evidence_register.json`: three vendor explainer pages supplied by the team as PDF captures dated 2026-08-22 (IBM, Microsoft Learn, Google Quantum AI). The PDFs are not stored in the repository; URLs are in the register. |
| Run date | 2026-12-05 |
| Mode | Single-session mode: one model applied each of the seven packets in turn in one conversation, then wrote the synthesis. Slots therefore shared model context. Not independent separate-chat runs. |
| Model | Claude Opus 5.5 (Anthropic), used by Claude Code at the team's request |
| Packets | `packets/E1.txt` … `E7.txt`, hashes in `dispatch.json` |
| Outputs | `outputs/E1.json` … `E7.json`, each passes `tools/validate_response.py`; `panel.json` reports all seven valid |
| Synthesis | `synthesis_output.md`, written from `synthesis_prompt.txt` |
| Management report | `CTO_Report.md`, formatted from the synthesis; no substantive human correction |
| Human disposition | Pending (CTO decision not made; hypothetical case) |

Reproduce the inputs: `python orchestrate.py prepare cases/quantum_computing_specialty_chemicals.json <new_dir>` produces byte-identical packets (compare with `dispatch.json`). Re-running the packets on a model will produce different wording.
