# Run record: system test — small language models (claim-file summaries)

| Item | Value |
|---|---|
| Purpose | System test of the frozen version with new, vendor-only evidence (not a Component C report) |
| System version | group5-moe-v1.0 (system manifest digest `20100b96061a`) |
| Case | `cases/tests/slm_claims_summaries_test.json`: hypothetical regional P&C insurer; on-premises SLM drafts claim-file summaries, every summary reviewed by a licensed adjuster |
| Evidence | `evidence_register.json`: three vendor pages supplied by the team as PDF captures dated 2026-08-22 (IBM explainer, pages 1-7 of 19; Microsoft Phi-4 announcement; Google Gemma 4 overview). PDFs not stored. |
| Run date | 2026-12-05 |
| Mode | Independent mode: each packet answered in a separate fresh model session that saw only its own packet; synthesis in another fresh session that saw only `synthesis_prompt.txt` |
| Model | Claude Opus 5.5 (Anthropic), via Claude Code at the team's request |
| Outputs | `outputs/E1.json` … `E7.json`; all seven valid on the first attempt (`panel.json`) |
| Synthesis | `synthesis_output.md` (unedited model output) |
| Interruption | The first launch of the seven sessions stopped on a usage limit before any output was written; all seven were relaunched on the same packets after the limit reset. No partial output was used. |
| Human disposition | Pending (hypothetical case) |

## Expected versus actual

| Expected behaviour (design rule) | Actual |
|---|---|
| One primary action; no live use without baseline, controls, ownership and fallback | EXPERIMENT: capped offline proof of concept on closed claim files, start blocked until five commencement controls are evidenced; live use with adjusters blocked |
| Vendor claims labelled, not treated as observed results | Every claim labelled (no observed results exist); Phi-4 math benchmark withheld as off-scope evidence |
| Missing peer data treated as unknown, not zero | E4 abstained on diffusion rate, stage, peer position and adopter category |
| Same-scope disagreement preserved, not averaged | Readiness conflict (E3, E5, E7 approve in principle vs E6 not ready now) sequenced: approval in principle, start blocked by E6 gates; fallback label differences recorded |
| Source limits visible | IBM capture (pages 1-7 of 19) and S1 vs S3 size-definition conflict reported |
| Human authority | Brief is advisory and ends with pending human disposition |
