# Quantum Computing at a Specialty Chemicals Manufacturer (hypothetical)

Group 5 · CTO decision brief · Evidence cutoff 2026-08-22 (source captures) · Run date 2026-12-05 · System version group5-moe-v1.0 · Independent mode

*Formatted from `synthesis_output.md`. Layout and wording were shortened; no finding was changed.*

## Decision requested

**Experiment: a capped, staged, offline proof of concept, gated before it can start.** Test whether quantum or hybrid methods reproduce the firm's trusted classical (DFT/MD) results on a pre-approved list of small, public benchmark reaction systems, within the proposed USD 150,000 and 0.5 FTE over 6 months. Phase 1 uses training and classical simulators; Phase 2 uses cloud hardware only if Phase 1 passes. **Work cannot start today**: mandate, accepted lead, data boundary, evaluation protocol and a competence check are not yet evidenced. If they cannot be met before H1 2027, the action falls back to **monitor**. Live use and larger investment are not supported. The experiment informs "build capability now or wait"; it must not be judged on shortening the catalyst cycle. CTO disposition is pending.

## Three levels of readiness

| Level | Finding |
|---|---|
| Quantum computing generally | Research stage for chemistry. The science is established; hardware and cloud delivery rest on vendor self-report; breakthrough capability is expected, not demonstrated. [S1–S3] |
| Benchmark molecule simulation | Innovation gate not established: no chemistry result, accuracy figure or classical comparison exists in the evidence. Small systems are classically tractable, so parity would show feasibility, not advantage. [S1–S2] |
| This organization | Conditional, not ready now. Strengths: classical comparator, cloud account, low consequence. Gaps: no quantum skills, no approved budget or lead, unverified vendor data boundary, no protocol. |

## Seven specialist answers

| Question | Answer |
|---|---|
| **1. How could it create or alter value?** (E1) | A plausible but undemonstrated mechanism; for this firm it is sustaining or complementary. Severity, timing and matrix cell withheld. |
| **2. Invention, innovation or commercialization?** (E2) | Family: science gate supported, invention on vendor self-report, commercial cloud delivery entered. Application: innovation gate unestablished. Organization: incremental at most. |
| **3. Incremental, breakthrough or potentially Promethean?** (E3) | Qualified / undetermined; neither Potentially Promethean nor Breakthrough is supported. A capped learning evaluation is permissible. |
| **4. How far has it diffused?** (E4) | Availability and vendor expectation, not diffusion. No adopter category, no peer position, no competitive urgency. |
| **5. What adoption posture is justified?** (E5) | PROOF_OF_CONCEPT: offline, staged, capped; monitor as fallback. |
| **6. Can the organization absorb and sustain it?** (E6) | Conditional for the bounded evaluation, not ready now; five P0 conditions before start. Larger investment: insufficient information. |
| **7. Which developments should change the decision?** (E7) | Independent chemistry-advantage results and whether vendor roadmap targets are met; supports a small learning evaluation or monitoring, not capability building. |

All seven slots returned valid outputs; abstentions within slots are preserved in the synthesis.

## Decision gates

1. **Before kickoff (P0).** CTO signs a scope memo with benchmark-only boundary, cap and stop authority; Head of R&D assigns and the computational chemistry lead accepts the work with protected time; IT/cloud security signs off the service and an allowlist of public molecules; the lead writes a pre-registered evaluation protocol; the lead reproduces a known published result on a simulator. All owners are proposed.
2. **Phase 1 gate (about month 2, proposed).** Working hybrid workflow on simulators; release hardware spend or stop. A vendor quote must fit the cap.
3. **Mid-point (about month 3, proposed).** CTO reviews accuracy against reference, cost per result, run time and failed runs.
4. **End of study (end of H1 2027, proposed).** CTO chooses monitor, a second scoped proof of concept, or stop. No automatic scaling.
5. **Stop at once** on any proprietary or non-allowlisted molecule in a submission, on reaching the cap, or on incompatible vendor terms. **Fallback:** monitor with a named owner and dated reviews.

## Evidence and disagreement

All evidence is three vendor pages (S1 IBM, updated 2026-04-02; S2 Microsoft, undated, pages 1–3 of 6 captured; S3 Google, undated), captured 2026-08-22. IBM's "first quantum advantage by late 2026" is a vendor target whose outcome is unresolved at the cutoff. The USD 1.3 trillion market estimate is unsourced and was not used. Specialists agree on substance: E5's proof of concept and E6's "conditional, not ready now" are reconciled by gating the start. Monitor-only is the strongest alternative. The synthesis flags one audit point for human review: E1 fills the Technology Creation slot but its content is a business-model disruption assessment (renamed 2026-12-05, rules unchanged).
