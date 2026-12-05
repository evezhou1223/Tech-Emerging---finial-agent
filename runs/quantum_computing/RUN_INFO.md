# Run record: quantum_computing

| Item | Value |
|---|---|
| System version | group5-moe-v1.0 (system manifest digest `20100b96061a`) |
| Case | `cases/quantum_computing_specialty_chemicals.json` (hypothetical organization; context chosen by the team on 2026-12-05) |
| Evidence | `evidence_register.json`: three vendor explainer pages supplied by the team as PDF captures dated 2026-08-22 (IBM, Microsoft Learn, Google Quantum AI). The PDFs are not stored in the repository; URLs are in the register. |
| Run date | 2026-12-05 |
| Mode | **Independent mode.** Each of the seven packets was given to a separate, freshly started model session that saw only its own packet (no other files, no web search). The synthesis was produced by another fresh session that saw only `synthesis_prompt.txt`. |
| Model | Claude Opus 5.5 (Anthropic), run through Claude Code at the team's request |
| Packets | `packets/E1.txt` … `E7.txt`, hashes in `dispatch.json` |
| Outputs | `outputs/E1.json` … `E7.json`, each passes `tools/validate_response.py`; `panel.json` reports all seven valid on the first attempt |
| Synthesis | `synthesis_output.md` (unedited model output) |
| Management report | `CTO_Report.md`, a shortened layout of the synthesis; no finding changed |
| Earlier attempt | `superseded_single_session/` keeps the first run of the same packets, done in single-session mode (one session answered all seven in turn). It also returned seven valid outputs and the same primary action (proof of concept). It was replaced because independent mode is the reference workflow. |
| Human disposition | Pending (hypothetical case) |

Reproduce the inputs: `python orchestrate.py prepare cases/quantum_computing_specialty_chemicals.json <new_dir>` produces byte-identical packets (compare with `dispatch.json`). Re-running the packets on a model will produce different wording.
