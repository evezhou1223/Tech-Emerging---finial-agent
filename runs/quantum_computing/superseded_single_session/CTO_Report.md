# Quantum Computing at a Specialty Chemicals Manufacturer (hypothetical)

Group 5 · CTO decision brief · Evidence cutoff 2026-08-22 (source captures) · Run date 2026-12-05 · System version group5-moe-v1.0

## Decision requested

**Approve a capped, offline 6-month proof of concept for catalyst simulation, to start only once three conditions are met.** The study would compare a quantum or hybrid method with the firm's existing classical DFT results on a few non-confidential benchmark molecules. The conditions are: a study owner who accepts responsibility and stop authority, a cloud account restricted to benchmark data, and approved budget (proposed USD 150,000) and protected staff time (0.5 FTE). The evidence supports learning value only; it does not show that quantum computing beats classical methods for chemistry today. The alternative is to monitor only. CTO disposition is pending.

Post-quantum cryptography readiness is a separate IT security workstream and is not part of this decision. [S1–S2]

## Three levels of readiness

| Level | Finding |
|---|---|
| Quantum computing generally | Hardware and software exist and can be rented through the cloud. Vendors expect chemistry simulation to be an early use. Classical computers remain best for most tasks. Quantum advantage is a vendor expectation (IBM: late 2026), not a shown result. [S1–S3] |
| Catalyst / molecular simulation | A plausible fit, but no measured chemistry result against a classical baseline is available. [S1–S2] |
| This organization | Strong classical computational chemistry, no quantum skills, low-consequence offline use. Readiness for the offline study is conditional on owner, data boundary and budget. (case assumptions) |

## Seven specialist answers

| Question | Answer |
|---|---|
| **1. How could it create or alter value?** (E1) | A plausible mechanism (fewer synthesize-and-test cycles) is unmeasured. It currently looks like a sustaining R&D tool. Severity and timing withheld. [S1–S3] |
| **2. Invention, innovation or commercialization?** (E2) | Science and invention gates supported for the technology family; cloud access is commercial; innovation gate for chemistry simulation not established. [S1–S2] |
| **3. Incremental, breakthrough or potentially Promethean?** (E3) | A breakthrough as a computational method; Potentially Promethean not supported. Should weigh lightly in this decision. [S1–S3] |
| **4. How far has it diffused?** (E4) | Broad developer and research access; no production use in chemistry evidenced; no adopter category; no competitive urgency. [S1, S3] |
| **5. What adoption posture is justified?** (E5) | Proof of concept: offline, capped, with a classical comparator, month-3 checkpoint and month-6 decision. Monitor is the close alternative. [S1–S2] |
| **6. Can the organization absorb and sustain it?** (E6) | Conditional for the offline study. Before start: accepted owner, enforced data boundary, approved budget and time. During: SDK training and a review log. [S1] |
| **7. Which developments should change the decision?** (E7) | An independent chemistry advantage result; whether IBM's late-2026 expectation is met (recheck Q1 2027) and its 2029 roadmap target. [S1] |

All seven slots returned valid outputs (`panel.json`). No slot abstained entirely.

## Decision gates

1. **Before kickoff.** Head of R&D names the study owner (proposed: computational chemistry team lead), who signs a charter with stop authority. IT security confirms the cloud project can hold only public benchmark molecules. CTO and finance approve the cap and protected time. Unmet gates hold kickoff.
2. **Evaluation.** Reproduce reference energies for chosen benchmark molecules with the quantum or hybrid method and compare with the firm's classical DFT results; the accuracy target is set by the team before starting (proposed). Record total cost and staff time. Stop on any proposal to use proprietary data or on reaching the budget ceiling.
3. **Month 3.** Head of R&D checks that a runnable workflow exists; if not, stop.
4. **Month 6.** CTO decides: monitor only, repeat with a harder molecule, or scope a larger evaluation if results justify it.
5. **Monitoring.** Quarterly literature check for independent chemistry advantage results (computational chemistry lead); check IBM's late-2026 expectation in Q1 2027 (Head of R&D).

## Evidence and disagreement

Every source is a vendor explainer, only one is dated, and the Microsoft capture is incomplete. Decision-critical claims are labelled: quantum advantage for chemistry is a vendor target (unresolved); cloud access is vendor self-report; the firm's capabilities and budget are case assumptions. No specialist disagreed on the same question. The Adoption specialist chose a proof of concept while the Organizational specialist made its start conditional; the two are compatible, because the proof of concept is the decision and the conditions control when it may begin.

Sources: `evidence_register.json` (S1 IBM Think, updated 2026-04-02; S2 Microsoft Learn, undated; S3 Google Quantum AI, undated; all captured 2026-08-22). Specialist versions: `records/specialists.json`.
