# Management synthesis

**Case:** Gate-based quantum computing (vendor cloud, hybrid quantum-classical workflows) for exploratory molecular and catalyst simulation on non-confidential benchmark molecules. The firm is a hypothetical mid-sized specialty chemicals manufacturer; all organizational facts are scenario assumptions.
**Decision owner:** CTO. **Decision due:** December 2026. **Exploratory window, if approved:** H1 2027. **Monitoring horizon:** 2027-2029.
**Evidence base:** Three vendor explainer pages (S1 IBM, S2 Microsoft, S3 Google), captured 2026-08-22. The register has no independent benchmark, no peer-reviewed experiment and no local measurement.
**Panel status:** All seven slots (E1-E7) returned `valid`. No slot is unavailable or invalid. Partial abstentions within slots are listed in Section 3 and Section 4.
**Status of this brief:** Advisory only. **Pending human disposition.** It approves no deployment, spending, procurement or policy change.

---

## 1. Decision (advisory)

**Primary action recommended: EXPERIMENT.** This means a capped, staged, offline proof of concept that is gated before it can start. Results are learning outputs only.

- **Scope:** Test whether quantum or hybrid quantum-classical methods reproduce the firm's trusted classical (DFT/MD) results on a pre-approved list of small, well-understood, public benchmark reaction systems. No result feeds production, R&D go/no-go or customer decisions.
- **Envelope:** No more than the proposed USD 150,000 and 0.5 FTE over 6 months. This cap is a case assumption and has not been approved. Staging is a proposal: Phase 1 uses training and classical simulators of quantum circuits, and Phase 2 uses cloud hardware only if Phase 1 passes its gate (E5, E6).
- **Commencement is blocked today.** Under the synthesis policy, a capped offline proof of concept can proceed only after permission, data boundary, sponsor, budget and evaluation controls are met. None of these is evidenced yet (E6: "not ready now"). Section 7 lists the gates. If the gates cannot be evidenced before the H1 2027 start, the action falls back to **MONITOR** with a named owner and dated reviews (E3, E5, E6, E7).
- **Out of scope for this decision:** live use, capability-build investment or any larger investment. On this evidence they are not supported (E1, E3, E5, E6, E7). Live use would also require documented performance against a relevant baseline, approved data and vendor controls, governance approval, operating ownership and fallback. None of these exists.
- **Business need, split:** The experiment can inform the "build early capability now or wait" part of the need. The register does not support the "shorten the catalyst synthesize-and-test cycle" part on any timeline, and that outcome must not be the success criterion (E1, E3, E5, E6, E7).

**Mapping note.** E5 labels this posture `PROOF_OF_CONCEPT` and keeps its own term `BOUNDED_EXPERIMENT` for live use. E6 calls the same activity a "bounded offline experiment". Under the synthesis vocabulary (adopt, experiment, monitor, defer, reject, request more evidence), an offline, capped, non-production proof of concept maps to **experiment**. This is a difference of labels only, not of substance.

---

## 2. Three-level assessment

| Level | Technology readiness | Organizational readiness | Business value |
|---|---|---|---|
| **Technology generally** | Research stage for chemistry. Science gate supported: the classical cost of describing quantum states grows exponentially (S2). The invention gate and commercial cloud delivery rest on vendor self-report only (S1). Breakthrough in enabled capability is *expected, not demonstrated* (E2). Significance is qualified or undetermined (E3). | Not applicable at this level. | The mechanism is plausible but undemonstrated (E1). The USD 1.3 trillion by 2035 estimate is unsourced in the capture, and no specialist uses it. |
| **Intended application** (small benchmark reaction systems compared with DFT/MD) | Innovation gate not established. The register contains no chemistry result, no accuracy figure and no classical comparison (E2, E4, E7). Small systems are classically tractable by design, so parity would show feasibility, not advantage (inference: E3, E5, E6, E7). | Not applicable at this level. | Value lies in learning and option value only. The register gives no basis for cycle-time or cost savings, and ROI cannot be estimated (E5, E7). |
| **This organization** (scenario assumptions) | Not applicable at this level. Org facts do not change the technology evidence (E1, E2, E3, E7). | **Conditional, not ready now** (E6). Strengths: classical DFT/MD comparator, an enterprise cloud account, low consequence, and a cautious-explorer posture. Gaps: no quantum skills, no approved budget or FTE, no accepted lead, the vendor data boundary is unverified, and no evaluation protocol exists. Most constraining gap: no quantum competence combined with no protocol (E6). | Significance is incremental at most: a new learning capability alongside an unchanged workflow (E2). The main value risk is opportunity cost to proven classical work (E3, E5). |

---

## 3. Seven expert answers

**E1. Technology Creation** (Team Emerging Technology Creation Agent v0.1.1-team; content is a business-model disruption assessment)
The register supports a *plausible but undemonstrated* mechanism: cheaper or more accurate simulation of systems that are hard to simulate classically. It does not show the mechanism working today on any chemistry workload. The strongest explanation for this firm in the near term is **sustaining or complementary**: quantum would be added to the classical toolchain inside hybrid workflows. **Abstentions:** E1 does not classify assessed severity or the timing of the named material outcome, and finds no supported assessed matrix cell. A small, reversible learning action fits the information value of the question. Investment premised on disruption is not justified. A larger investment would need independent, reproducible demonstrations of advantage on catalyst-relevant systems, evidence of reduced cycle time or cost, and evidence that competitors have gained a material position. The register has no evidence on competitor activity.

**E2. Innovation classification** (Team Innovation Classification Agent, SubAgent 2 v1.1-team-synthesis)
- **Technology family:** science gate supported. Invention gate supported on vendor self-report. Commercial cloud delivery entered. Breakthrough in method, but breakthrough in enabled capability expected and *unestablished*.
- **Exact application:** the innovation gate is *unestablished*. This means not shown in the register, not shown to be absent. Commercialization for chemistry is unestablished. A parity result on small molecules would be experimental, incremental at most.
- **Organization:** incremental significance at most.

E2 records two internal competing classifications that it leaves open (Section 5). It is classification-only and routes the approve, monitor or defer choice to E5, E6 and the CTO.

**E3. Promethean significance** (Team Promethean Technology Classification Agent v1.0-team-candidate)
Classification: **qualified / undetermined** for chemistry simulation. The packet supports neither Potentially Promethean nor Breakthrough. It also cannot support Incremental, because no performance is measured at all. E3 describes the technology as "research-stage technology with a credible theoretical mechanism and a candidate (unvalidated) breakthrough pathway in quantum chemistry". Its suppression test (an untested inference) suggests that withdrawing cloud access today would remove no essential capability. A capped, reversible learning evaluation is a *permissible* option, with monitoring as the fallback if owners and controls cannot be put in place. E3 also proposes conditions: a baseline, measures, an owner, reviews at month 3 and month 6, and pause or exit rules. **Abstains** from any classification above undetermined.

**E4. Diffusion** (Team-Approved Diffusion Agent v1.0-team-approved)
The evidence establishes *availability and vendor expectation, not diffusion*. **Abstentions:** E4 assigns no Rogers adopter category for the technology, the application or the firm. It makes no finding on peer position or competitive urgency, because the register has no evidence on specialty chemicals peers. It makes no finding on relative advantage over DFT/MD. Its Rogers factor findings:
- Relative advantage: not established.
- Compatibility, complexity and trialability: scenario-based inference only.
- Observability: unsupported.

Diffusion therefore gives no evidence that waiting puts the firm behind or that acting now puts it ahead. E4 does not select a posture and hands that to E5 and the CTO.

**E5. Adoption action** (Team Emerging Technology Adoption Agent v1.0-final-2026-11-04)
**CATEGORY: PROOF_OF_CONCEPT.** E5 proposes an offline, isolated feasibility study with these elements:
- **Staging (proposal):** Phase 1, about 2 months, covers training and classical simulators. Phase 2 uses cloud hardware only if Phase 1 shows a credible method.
- **Cap:** no more than USD 150,000 and 0.5 FTE.
- **Comparator:** the firm's DFT/MD workflow on the same systems.
- **Commencement prerequisites:** a named technical owner, an approved budget, a security-confirmed data boundary and reviewed vendor terms.
- **Fallback:** MONITOR with dated reviews.

E5 rejects DEFER because the benchmark-only scope designs out the only severe irreversible risk, data disclosure, provided that scope is enforced. It also rejects live or implementation categories. E5 states confidence in the posture as moderate and uncertainty about outcomes as high. Scaling is not automatic.

**E6. Organizational readiness** (Team SubAgent 6, Organizational Adoption v1.0.0)
**READINESS VERDICT: CONDITIONAL for the bounded 6-month evaluation, which is not ready now.** Verdicts by phase:
- Monitoring only: feasible, but needs an owner.
- Synthetic preparation (training and simulator work): conditional on CTO approval and an accepted lead.
- Bounded offline experiment on cloud hardware: conditional on P0-1 to P0-5.
- Live pilot: not applicable.
- Larger investment: **insufficient information**.

Most constraining gap: the quantum-competence gap combined with having no evaluation protocol. The main safeguard gap is the unverified vendor data boundary. E6 **abstains** on the overall approve, monitor or defer decision.

**E7. Technology landscape** (Team Emerging Technology Landscape Agent team-1.1)
The landscape is at a research and early-access stage for chemistry. The register has no evidence on adoption, cost, standards or investment. It **supports a small, reversible, learning-framed evaluation, or monitoring only, and does not support capability-build investment.** E7 sets four preconditions for the evaluation:
1. Scope limited to learning and benchmarking.
2. Management-set acceptance conditions for a same-unit comparison.
3. A vendor cost estimate that fits within the cap.
4. A cleared data boundary and cleared contract terms.

If these are not met by the H1 2027 start, monitoring only is the better-supported option. E7 does not recommend deferral without monitoring. It offers three scenarios to 2029 (favorable, uneven, constrained) with no probabilities. It proposes reliance-expiry dates for S1 claims. **Abstains** on ROI, on the timing of chemistry advantage, and on legality, export-control and data-protection questions.

---

## 4. Evidence and uncertainty

### Decision-critical claims by type

| Claim | Type | Source | Verification note |
|---|---|---|---|
| Classical description of quantum states grows exponentially (40 two-state locations ≈ 2^40 numbers, >130 GB); quantum simulation of chemistry is a known algorithm class | Established principle as restated by a vendor | S2 | Page undated; capture has pages 1-3 of 6 only |
| Hardware is available through cloud access; quantum and classical work together in hybrid workflows; classical remains best for most tasks | Reported institutional action (vendor self-description) | S1 (updated 2026-04-02) | Vendor with commercial interest |
| IBM demonstrated "quantum utility" in 2023 | Unresolved claim (vendor self-report) | S1 | Term not defined in the capture; not shown to involve chemistry; not independently verified |
| First quantum advantages by late 2026 | **Vendor target** | S1 | Falls due at the decision date. **Whether it was met is unresolved**: the register stops at 2026-08-22 |
| 200 logical qubits / 100M gates by 2029; 2,000 / 1B by 2033 | **Vendor target** | S1 | Hardware roadmap, not outcome timing |
| Open challenges: scaling, error correction, algorithm discovery, software/middleware | Reported vendor statement (against its own interest) | S1 | Treated by E7 as relatively credible |
| Google is "exploring" fertilizer, battery and pharma applications and "expects" exponential speedups | Vendor expectation / research intent | S3 | Undated; no metrics or comparators |
| Systems "designed to scale" will "likely" exceed supercomputers | Vendor expectation | S2 | Undated, conditional |
| USD 1.3 trillion industry by 2035 | Unresolved claim (secondhand, unsourced in the capture) | S1 | Excluded by all seven specialists |
| Quantum or hybrid matches or beats DFT/MD on any chemistry workload | **No evidence in the register** | None | Withheld |
| Firm profile: 6-person comp-chem team, no quantum skills, enterprise cloud account, proprietary formulations must stay inside the firm, cap USD 150,000 / 0.5 FTE / 6 months | Case assumption (cap proposed, not approved) | Intake | Hypothetical |
| Small benchmark systems are classically tractable, so the realistic outcome is learning rather than advantage | Inference | E3, E5, E6, E7 from S2 | Not measured |
| Experiment would shorten the catalyst cycle | Unsupported; withheld | None | Not a success criterion |

### Withheld performance and dates
- No performance figure for quantum or hybrid chemistry is stated, because none is in the register.
- No date is given for chemistry advantage or adoption.
- Vendor roadmap dates appear only as vendor targets and monitoring signals.

### Principal uncertainties
- What independent post-August-2026 evidence shows about chemistry-relevant advantage, including whether the late-2026 expectation was met.
- Actual cloud quantum pricing, and whether the cap covers meaningful run volumes.
- The vendor's data-use, retention and jurisdiction terms.
- Whether the firm's priority catalyst problems are strongly correlated systems, where quantum methods would matter.
- The S2 capture is incomplete, S2 and S3 are undated, and all three sources are vendors with a commercial interest.

---

## 5. Conflict disposition

**Approval by vote does not settle any of the points below.** The team's reported unanimous approval of all seven specialists is a lineage fact, not evidence. It does not resolve a missing gate.

1. **Is the bounded evaluation ready to approve now?**
   - Competing positions: E5 recommends PROOF_OF_CONCEPT with moderate posture confidence. E6 rates the same activity *conditional, not ready now*.
   - Disposition: these are compatible on substance. E5 itself lists commencement prerequisites that match E6's P0 gates. The synthesis adopts E5's posture with E6's gating: the CTO may approve in principle, but no work starts until the gates are evidenced.
   - What would resolve it: completion records for P0-1 to P0-5 (Section 7).

2. **Experiment or monitor?**
   - Positions:
     - E5 favors the proof of concept, with MONITOR as fallback.
     - E7 treats either as defensible and calls monitor "better-supported" if its preconditions are unmet.
     - E3 calls the evaluation "permissible", not justified by significance alone.
     - E6 abstains.
     - E1 calls a small, reversible learning action "consistent".
     - E2 and E4 take no posture.
   - Disposition: no specialist opposes a gated, capped learning experiment, and none supports deferral without monitoring. The deciding test is whether the gates can be met.
   - What would resolve it: P0 completion, and a vendor cost quote that fits within the cap (E7 precondition 3).

3. **Defer?**
   - E5 says DEFER is not warranted. E7 does not recommend deferral without monitoring. No specialist recommends defer.
   - Disposition: defer is not the recommendation, but it remains a human option.

4. **Breakthrough classification (within E2, same scope).**
   - The competing readings are "breakthrough in method already present" and "breakthrough not yet established".
   - The dispute is whether departure in method is enough, or whether demonstrated enabled capability is required.
   - What would resolve it: an independent, dated demonstration of capability beyond classical methods on a specified task.
   - Status: left open. It does not change the action.

5. **Application innovation (within E2, same scope).**
   - The competing readings are "under way", because hybrid workflows and cloud access exist, and "unestablished", because there is no chemistry result.
   - What would resolve it: benchmark records on small molecules with stated classical comparators.
   - Status: left open.

6. **"Incremental" wording (E2 and E3, different scope).**
   - E2 rates *organizational* significance as incremental at most. E3 declines to call the *general* technology incremental, because nothing is measured.
   - Disposition: these apply to different levels, so there is no conflict.

7. **Review cadence and stage timing (proposals that differ).**
   - E5 proposes a Phase 1 gate at about 2 months.
   - E3 and E7 propose a mid-point review at about month 3.
   - E6 proposes a competence check before any hardware run.
   - E5 proposes a semi-annual external review over 2027-2029. E7 proposes a quarterly review from Q1 2027 for independent results and a semi-annual review for roadmap delivery.
   - Disposition: all of these are proposals. The CTO should set one schedule (Section 7 offers a consolidated proposal).

8. **E1 slot scope (audit flag).**
   - E1 occupies the "Technology Creation" slot, but its specialty and content are a business-model disruption assessment.
   - It was renamed on 2026-12-05 from "Team Emerging Technology Disruption Agent" with "analytical rules unchanged".
   - E2 explicitly routes disruption out of its own scope.
   - The pinned slot instructions are not in the run data, so whether E1's output matches the pinned scope of the Technology Creation slot cannot be verified.
   - Disposition: the output is retained as valid and used for its disruption and sustaining content. This is flagged for human review.

---

## 6. Strongest alternative

**MONITOR only, with a named owner and dated reviews. This can be combined with low-cost synthetic preparation: training and simulator-only work on public molecules.**

- **Why it is strong:**
  - Every advantage claim is still a vendor expectation.
  - Small benchmark systems are unlikely to show anything beyond parity.
  - The firm has no quantum skills, so 0.5 FTE may go mostly to the learning curve.
  - Cloud hardware spend may add little over simulators (E5, the risk-officer objection).
  - It keeps the option open without risking classical work (E6, E7).
- **Why it is not primary:**
  - It gives up safe, low-cost, bounded local learning. The only irreversible risk, data disclosure, is designed out by the benchmark-only scope if that scope is enforced (E5).
  - The decision about building capability is better informed by a firm-owned benchmark harness against the firm's own classical baseline (E2, E5, E7).
- **When it becomes primary:** if any commencement gate cannot be evidenced, if the vendor quote does not fit the cap, or if the vendor's data terms fail security review (E5, E6, E7).

---

## 7. Action owner, gates and checkpoints

All owners other than the CTO are **proposed** and need acceptance. All dates, shares and intervals are **proposed** unless the case states them.

| Item | Owner (proposed unless noted) | Completion evidence | Timing |
|---|---|---|---|
| Decision owner | CTO (case) | Approves or declines the scope, cap and duration | December 2026 (case) |
| **P0-1** Mandate and stop authority | CTO | Signed scope memo with the benchmark-only boundary, cap, mid-course stop authority and end-of-phase go/no-go (E6) | December 2026 (proposed) |
| **P0-2** Accepted evaluation lead and protected 0.5 FTE | Head of R&D assigns; computational chemistry team lead accepts | Written acceptance and a staffing note showing classical work is protected (E6) | Before kickoff |
| **P0-3** Data boundary and vendor terms | IT/cloud security; procurement; legal interpretation goes to counsel | Security sign-off on the specific service; allowlist of public benchmark molecules; check before each submission; summary of terms (data use, retention, jurisdiction, exit, portability) (E5, E6, E7) | Before the first cloud submission. Simulator work may proceed meanwhile |
| **P0-4** Evaluation protocol | Evaluation lead; approved by Head of R&D or CTO | Allowlist, classical reference methods and values, accuracy and reliability metrics, run budget, run log, second-chemist review, pre-registered success and stop criteria, "exploratory" labelling (E3, E6, E7) | Before hardware runs |
| **P0-5** Competence check | Evaluation lead | Documented reproduction of a known published small-molecule result on a simulator (E6) | Before hardware runs |
| Budget fit | Evaluation lead with finance; procurement | Vendor price quote and cost split confirm the work fits within the cap (E6, E7) | Before approval of Phase 2 |
| Spend control | Finance | Hard cap; monthly spend and FTE-hour reports (E6) | Monthly |
| Phase 1 gate | Evaluation lead; reviewed by Head of R&D | Working hybrid workflow on simulators and a comparison protocol. Decision: release hardware spend, or stop (E5) | About 2 months after start (proposed) |
| Mid-point review | CTO | Status of the same-unit comparison (accuracy against reference, cost per converged result, queue/run time, interventions, failed runs) (E3, E7) | About month 3 (proposed) |
| End-of-study review | CTO with Head of R&D and finance | Evidence pack: accuracy, cost and time against the classical baseline; sample-size limits; effort including review time. Options: monitor, a second scoped proof of concept, or stop. **No automatic scaling** (E5, E6) | End of H1 2027 (proposed) |
| Budget displacement check | Finance with Head of R&D | Confirmation that classical simulation capacity has not been displaced (E5) | Annual (proposed) |

---

## 8. Stop and fallback criteria

**Immediate stop:**
- Any non-allowlisted or proprietary molecule found in a submission, or a near miss. Resuming requires an incident review and a renewed security sign-off (E5, E6).
- Spend reaches the approved cap. E6 also proposes escalating to the CTO at a management-set share of the cap, for example 75%; this is a proposal, not an external standard.
- Vendor terms are found to be incompatible with data or IP requirements, or the vendor changes its retention terms (E5, E6).

**Stop or re-scope:**
- No runnable workflow at the Phase 1 or mid-point review (E3, E5).
- Pre-registered stop criteria are met, for example repeated failure to reproduce classical references after the competence check (E6).
- Classical R&D commitments slip, or FTE use exceeds the protected 0.5 FTE (E3, E6).
- A vendor platform, SDK or pricing change breaks portability or cost assumptions (E6).

**Pause:** The evaluation lead leaves or is reassigned. Work falls back to documentation and simulator-only activity until a new lead accepts it (E6).

**Out of scope:** Any proposal to use quantum outputs in catalyst selection or production decisions requires a new case and a full re-evaluation (E6).

**Fallback posture:** MONITOR with a named owner and dated reviews. Code and results are kept inside the firm's environment, with no ongoing commitments (E5, E6, E7).

**Evidence that a larger investment would require** (none of it exists now):
- Independent, peer-reviewed or reproducible results showing quantum or hybrid methods matching or beating strong classical methods on catalyst-relevant systems at useful size and acceptable cost.
- Evidence that such advantage reduces discovery cycle time or cost.
- The firm's own reproducible parity on its benchmarks, plus a credible path to a problem classical tools cannot handle.
- Demonstrated in-house competence, total cost including review, vendor portability, and an accepted continuing owner and budget.

Vendor announcements, peer popularity or market estimates alone do not count (E1, E3, E5, E6, E7).

---

## 9. Supporting workstreams (separate from the primary action)

1. **External evidence monitoring, 2027-2029.**
   - Owner (proposed): computational chemistry team lead, reporting to the CTO.
   - What it tracks: independent chemistry benchmarks; vendor roadmap delivery against the dates in S1 as captured (never silently moving a missed date forward); competitors' reported R&D outcomes; cloud pricing and data terms; vendor-neutral tooling.
   - Cadence: quarterly or semi-annual, as proposed by E5 and E7.
   - A trigger firing starts a reassessment. It does not authorize a rollout.
2. **Evidence refresh.** Proposed by E7:
   - Treat the late-2026 advantage expectation as lapsing for reliance on 2026-12-31 unless an independent confirmation refreshes it.
   - Re-verify S1 roadmap claims by 2027-02-22.
   - Obtain the full S2 capture, page dates for S2 and S3, and the original source of the USD 1.3 trillion estimate.
3. **Monitoring ownership and knowledge retention.** Assign a monitoring owner and keep a repository of code, results and lessons that outlasts individuals (E6 P1-3).
4. **Cryptographic pathway (not part of this decision).** The case does not name a post-quantum cryptography workstream. S2 mentions Shor's algorithm and its implications for RSA/ECC, and E3 identifies this as a separate pathway, irrelevant to chemistry capability. If the CTO or IT security wishes to examine it, it should be scoped as a separate workstream. The run data has no evidence on it and this brief makes no recommendation on it.

---

## 10. Pending human disposition

- **Decision status: PENDING.** The CTO has not approved anything. This brief recommends; it does not authorize spending, procurement, vendor selection, deployment or policy change.
- **The CTO needs to decide:**
  - (a) whether to approve the gated, capped experiment in principle, take the MONITOR alternative, or choose another option, including defer;
  - (b) the cap, staging and stop authority;
  - (c) acceptance of the proposed owners;
  - (d) the acceptance conditions for the same-unit comparison, because the specialists supply no numerical thresholds;
  - (e) a single review schedule.
- **Other humans must sign off:**
  - IT/cloud security: data boundary and service review.
  - Procurement, with counsel: vendor terms.
  - Finance: cap enforcement.
  - Head of R&D: protection of classical work.

---

## Audit trail

**Shared across all slots:** `case_sha256` = `f770b76f950e9b186ce00691045d1a4f819cb4d81b3801b26cfd8bc09cc39c63` (identical in all seven slots). Evidence register: S1 https://www.ibm.com/think/topics/quantum-computing ; S2 https://learn.microsoft.com/en-us/azure/quantum/overview-understanding-quantum-computing ; S3 https://quantumai.google/whatisqc. All three were reviewed 2026-08-22 as PDF captures supplied by the team.

| Slot | Role | Agent / version | Status | packet_sha256 | output_sha256 | Lineage note |
|---|---|---|---|---|---|---|
| E1 | Technology Creation | Team Emerging Technology Creation Agent / 0.1.1-team | valid | 5e2f54d6fa8ee2e4187a26795dee64686973e68a6f5e8a50e6468f1a00fda6dd | c56d821fd936fbbd0cd7047aaf67b88ee4eb3b94988cccfe5935f822b3f78fc7 | Renamed from the Disruption Agent (v0.1.0-team) on 2026-12-05, "analytical rules unchanged". Slot-scope match unverifiable (Section 5, item 8). Unanimous approval reconfirmed 2026-12-05, reported by a team member; separate signatures not collected |
| E2 | Innovation classification | Team Innovation Classification Agent, SubAgent 2 / 1.1-team-synthesis (package 1.1-package.4) | valid | 4e2ce003a0176062a068e3ac1dd5d58b4a06097353fa09cd0737c30d6ba4ffcd | aeeecfdf0acb998ddcdd2697c1e3809afc968ec0c67df808b887aafed2836c7d | Team acceptance confirmed by one named team member on 2026-10-07. The metadata states this does not imply a separate vote, signatures or independent verification. Unanimous reconfirmation 2026-12-05, reported by a team member |
| E3 | Promethean significance | Team Promethean Technology Classification Agent / 1.0-team-candidate | valid | 8f4d3370065ada2f48cddbc93823ac5a2db4f4c2186dd401ec8c06d5cf5910fb | 8306ce9b44ed0646adfe911696e900a41c61ac4b4b71a7491dea1e3c438fd579 | Approved by all four members (confirmed 2026-12-05). The version string keeps its original "candidate" label |
| E4 | Diffusion | Team-Approved Diffusion Agent / 1.0-team-approved | valid | c32a6db715c1edcb7f51f6a7e397aac47aea5d575a93fe3617639f97db5704e5 | fdc2a6a887197631ed279c2665ae4a292b94c257150f344b50371d01ee226fce | The original instructions keep an earlier "proposed" header. Unanimous reconfirmation 2026-12-05, reported by a team member |
| E5 | Adoption action | Team Emerging Technology Adoption Agent / 1.0-final-2026-11-04 | valid | 5b5f3417d34f6a13bedbed61b60d50d0a545f51ffde766add93c8a89e028aa8f | 77e80bf8a74c7ba1ac3162316fed7316343fd4f9c329cda8f7a69b54a237953b | Supplied final team package. Unanimous reconfirmation 2026-12-05, reported by a team member |
| E6 | Organizational readiness | Team SubAgent 6, Organizational Adoption / 1.0.0 | valid | 2592f6a80f5282012c530d57b0c0b066ca56cd1441ca6ea900be56a19045a90c | 9c61561e27128b6c982d61aa2b242b78dcd2298ce73e53f0b405bc6dccdf565b | Lab 8 consolidation; unanimous approval confirmed 2026-11-11. Reconfirmed 2026-12-05, reported by a team member |
| E7 | Technology landscape | Team Emerging Technology Landscape Agent / team-1.1 | valid | 5e239a743d81ff00b3f22c3e708835bfae400c37db4aa705c455995c54b1eb28 | 5cb3f295c2bd7405a03d7fe47b12299bc9f9fb0fda24dddbcb092680908f2ad0 | Approved by all four members (confirmed 2026-12-05) |

**Abstentions recorded:**
- E1: severity, timing, and the assessed matrix cell.
- E2: whether the application has passed the innovation gate; breakthrough in capability; the IBM 2023 utility claim; profitability; organizational significance beyond incremental; it also routes the posture decision out of its scope.
- E3: any classification above undetermined.
- E4: Rogers categories at all levels, peer position, relative advantage and diffusion stage.
- E5: none on posture. It lists missing information.
- E6: the overall approve, monitor or defer decision; vendor selection; legal matters; maturity.
- E7: ROI, timing of advantage, and legal or export-control questions.

The original specialist outputs are kept unchanged in the run data under their `output_sha256` values above.

---

# CTO outline (four slides)

## Slide 1 - Decision: gated, capped offline experiment (pending your disposition)
- Recommended primary action: **EXPERIMENT**. This is an offline proof of concept on public benchmark molecules only, comparing quantum or hybrid results against our DFT/MD baseline.
- Envelope: no more than USD 150,000 and 0.5 FTE over 6 months (proposed, not approved). Staged: simulators first, cloud hardware only after a gate.
- **No work starts until the gates on Slide 4 are evidenced.** If the gates cannot be met, the fallback is MONITOR with a named owner.
- Purpose: learning, a firm-owned benchmark harness, and informing the build-now-or-wait decision. **Not** expected to shorten catalyst cycles. No ROI is claimed.
- Larger or live investment: not supported on current evidence.
- Strongest alternative: monitor only, plus simulator training.

*Notes: Policy mapping of E5 PROOF_OF_CONCEPT to "experiment"; E6 readiness verdict "conditional, not ready now". Evidence: S1-S3 vendor explainers only (captured 2026-08-22); no independent benchmark. Brief sections 1, 6, 10.*

## Slide 2 - What E1-E3 say about the technology
- **E1 (Technology Creation / disruption):** a plausible but undemonstrated mechanism; for us it is *sustaining or complementary* in the near term. Severity and timing are not classified.
- **E2 (Innovation classification):** science and invention gates are supported, invention on vendor self-report only. The application innovation gate is **unestablished**. Organizational significance is incremental at most.
- **E3 (Promethean significance):** **qualified / undetermined**, a research-stage technology with a candidate, unvalidated pathway in quantum chemistry. A learning evaluation is permissible but not justified by significance alone.
- Shared caveat: "late-2026 advantage", "2029/2033 logical qubits" and "USD 1.3 trillion by 2035" are vendor targets or unsourced estimates. None is a result.

*Notes: E1 output c56d821f…; E2 aeeecfdf…; E3 8306ce9b…. Sources S1 (IBM, updated 2026-04-02), S2 (Microsoft, undated, pages 1-3 of 6), S3 (Google, undated). Open items: E2's internal breakthrough-classification disputes (brief section 5, items 4-5); E1 slot-scope flag (section 5, item 8).*

## Slide 3 - What E4-E7 say about adoption, readiness and the landscape
- **E4 (Diffusion):** availability is shown, diffusion is not. No peer or urgency evidence, so the evidence shows neither "behind" nor "ahead". No Rogers category.
- **E5 (Adoption action):** PROOF_OF_CONCEPT. Staged, ring-fenced, with no automatic scaling. DEFER is not warranted; MONITOR is the fallback.
- **E6 (Organizational readiness):** **CONDITIONAL, not ready now.** No approval, no accepted lead, no quantum skills, the vendor data boundary is unverified, and no protocol exists. A larger investment has insufficient information.
- **E7 (Landscape):** a learning-framed evaluation *or* monitor. Monitor is better-supported if the preconditions are unmet by the H1 2027 start. Deferral without monitoring is not recommended.
- No specialist supports capability-build or live use.

*Notes: E4 output fdc2a6a8…; E5 77e80bf8…; E6 9c61561e…; E7 5cb3f295…. Brief section 5, items 1-3 and 7 record that the E5/E6 positions are compatible and that review timings differ. E6 abstains on the overall decision.*

## Slide 4 - Trial gates, fallback and separate workstreams
- **Gates before any work (owners proposed):**
  - P0-1: CTO scope memo and stop authority.
  - P0-2: accepted lead and protected 0.5 FTE.
  - P0-3: IT security sign-off, molecule allowlist, check before each submission, and procurement review of terms.
  - P0-4: pre-registered protocol and acceptance conditions.
  - P0-5: simulator competence check.
  - Budget fit: a vendor quote within the cap.
- **Checkpoints (proposed):** Phase 1 gate at about 2 months, mid-point at about month 3, end-of-study review at the end of H1 2027. The end-of-study options are monitor, a second scoped proof of concept, or stop, with no automatic scaling.
- **Stop:** any proprietary or non-allowlisted data in a submission; spend reaches the cap; incompatible vendor terms; no runnable workflow at the gate; classical work displaced.
- **Fallback:** MONITOR with a named owner. Code and results stay in-house, with no ongoing commitments.
- **Separate workstreams (not the primary action):** 2027-2029 external evidence monitoring, evidence refresh (E7 proposes reliance expiry for S1 claims), and knowledge retention. The cryptographic pathway (S2: Shor's algorithm and RSA/ECC) is out of scope here; the case names no post-quantum cryptography workstream.

*Notes: Gates from E6 P0-1 to P0-5 and the E5 commencement prerequisites; preconditions from E7. Stop rules from E3, E5 and E6; the 75% spend escalation is an E6 proposal. Refresh dates 2026-12-31 and 2027-02-22 are E7 proposals. Brief sections 7-9.*
