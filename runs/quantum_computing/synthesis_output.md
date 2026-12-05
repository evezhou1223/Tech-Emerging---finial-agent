# Management synthesis: quantum computing for catalyst simulation

Run: group5-moe-v1.0, case `cases/quantum_computing_specialty_chemicals.json`, run date 2026-12-05. Panel: E1–E7 all **valid** (`panel.json`). Evidence register S1–S3 (vendor pages captured 2026-08-22).

## Decision

**Primary action: experiment, as a capped offline proof of concept (PoC).** The CTO may authorize a 6-month offline feasibility study on non-confidential benchmark molecules, compared against the firm's own classical DFT results. The study **must not start** until three conditions are met: an accepted study owner with stop authority, a confirmed benchmark-only data boundary on the cloud account, and approved budget and protected staff time (E5, E6). The supporting evidence is vendor-only, so the study is justified by learning value, not by expected business benefit. **Pending human disposition by the CTO.**

## Three-level assessment

| Level | Finding | Claim type |
|---|---|---|
| Quantum computing generally | Hardware and software exist and are reachable by cloud; chemistry simulation is the use vendors expect first; classical computing remains best for most tasks; quantum advantage is expected, not shown (IBM target: late 2026). [S1–S3] | Vendor self-report and vendor target |
| Catalyst / molecular simulation | Plausible fit; no measured chemistry result versus a classical baseline in the packet; innovation gate for this use unestablished. [S1, S2] | Inference from vendor claims; unresolved |
| This firm | Strong classical computational chemistry, no quantum skills, low-consequence offline use; offline study is CONDITIONAL on owner, data boundary and budget. | Case assumption; inference |

## Seven expert answers

1. **Technology Creation (E1).** A value-creation mechanism (fewer synthesize-and-test cycles) is plausible but unmeasured; the sustaining explanation (an extra R&D tool) fits the evidence at least as well. Severity, timing and matrix cell withheld.
2. **Innovation Classification (E2).** Science and invention gates supported for the family (vendor evidence); commercial cloud access exists; the innovation gate for chemistry simulation is not established. Incremental vs breakthrough for the application left open.
3. **Promethean (E3).** Qualified breakthrough as a computational method; Potentially Promethean **not supported** (no functioning-system barrier dissolution, no dependent systems). Significance should weigh lightly in this decision.
4. **Diffusion (E4).** Broad developer and research access; no production use of quantum chemistry evidenced; no adopter category; no competitive urgency evidenced.
5. **Adoption (E5).** CATEGORY: PROOF_OF_CONCEPT, offline, capped, with classical comparator, month-3 checkpoint and month-6 decision. MONITOR is the close alternative.
6. **Organizational Readiness (E6).** CONDITIONAL BOUNDED OFFLINE EXPERIMENT. P0: accepted owner, enforced data boundary, approved budget/time. P1: SDK training, review log. Live and sustained phases not assessable.
7. **Technology Landscape (E7).** Many vendors and qubit approaches; all dates are vendor plans. Priority signals: independent chemistry advantage result; whether IBM's late-2026 expectation is met. Three scenarios, no probabilities.

## Evidence and uncertainty

All three sources are vendor explainers; only S1 is dated; S2 was captured incompletely (pages 1–3 of 6). Decision-critical claims: quantum advantage for chemistry (vendor target, unresolved); cloud accessibility (vendor self-report); firm capabilities and budget (case assumptions). No independent or peer-reviewed evidence, no cost data, and no local measurement exist. Unsupported figures (USD 1.3 trillion market estimate) are not used.

## Strongest alternative

**Monitor only** (E5, E7): no study; quarterly literature review by the computational chemistry lead. Preferable if the CTO judges that learning value does not justify staff time, or if P0 conditions cannot be met.

## Conflict disposition

No same-scope conflict. E5 selects PoC as the current posture while E6 finds the start CONDITIONAL; these are compatible and resolved by sequencing: PoC is the decision, P0 conditions gate its start. E2 and E3 both treat "breakthrough" as a method-level judgment and agree it does not imply local value. No slot abstained entirely; withheld judgments are listed in each output.

## Owner, checkpoints, stop and fallback

- Owner (proposed): computational chemistry team lead, reporting to Head of R&D; accepts in writing.
- Checkpoints (proposed): month 3 runnable-workflow review (Head of R&D); month 6 decision review (CTO): monitor, repeat PoC with a harder molecule, or larger evaluation.
- Stop: any proposed use of proprietary data; budget ceiling reached; no runnable workflow by month 3.
- Fallback: classical DFT/MD remains the production method throughout; no production dependence on quantum results.
- Separate workstream: post-quantum cryptography readiness belongs to IT security, outside this decision (E7, S1–S2).

## Four-slide CTO outline

1. **Decision:** approve a capped offline quantum PoC for catalyst simulation, start gated by owner, data boundary and budget; or choose monitor only. Notes: S1–S3, E5, E6.
2. **E1–E3:** plausible value mechanism but unmeasured; innovation gate for chemistry unestablished; breakthrough method, not Promethean. Notes: S1–S3.
3. **E4–E7:** access but no production diffusion; PoC posture; CONDITIONAL readiness with P0 list; landscape signals and scenarios. Notes: S1, S3.
4. **Gates and fallback:** P0 conditions, month-3 and month-6 checkpoints, stop rules, classical fallback; post-quantum cryptography as a separate IT security workstream. Notes: S1, S2.
