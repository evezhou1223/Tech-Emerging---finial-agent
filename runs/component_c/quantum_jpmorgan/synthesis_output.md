# Management synthesis

**Case:** Gate-based quantum computing and hybrid quantum-classical workflows, applied to an offline constrained portfolio construction benchmark on synthetic inputs, at JPMorgan Chase Bank, N.A.
**Requested by:** CTO, JPMorgan Chase Bank, N.A.
**Assessment cutoff:** 2026-12-05 (S1–S9 reviewed up to 2026-12-02; vendor explainers S10–S12 captured 2026-08-22)
**Status:** Advisory only. **The decision is pending human disposition by the CTO.** This brief does not approve deployment, spending, vendor selection or policy changes.

---

## 1. Decision (advisory)

**Primary action: EXPERIMENT. This means a capped, offline proof of concept. It is gated, and it cannot start yet.**

- The panel's evidence supports a bounded 90-day offline benchmark. The benchmark would compare hybrid quantum-classical workflows with the strongest classical solvers on constrained portfolio optimization, using synthetic inputs only, with no execution and no influence on live investment decisions. Classical production systems stay in place (E5, E6, E7, with E1 and E3 concurring within their scopes).
- **The experiment cannot start yet.** Local permission, the data boundary, the sponsor, the budget and evaluation controls are all unknown in the case (intake `capabilities_constraints`). Under the synthesis policy these gaps block the action until they are met. Until the gates in Section 9 are evidenced, there are no submissions to external quantum hardware. The only work allowed is internal design and classical-baseline work; Section 7 covers a narrower view from E6.
- **Live, advisory or production use for portfolio construction is not supported.** All five slots that addressed readiness (E1, E3, E5, E6, E7) found that the technology is research-grade for this use and that the bank has not shown it is ready to use it operationally.
- **The value is information value, not expected advantage.** On current evidence (S4) the most likely benchmark result is "no advantage over best classical." A null result still has decision value (E1, E3, E5, E6, E7).
- **Separate workstream:** Post-quantum cryptography (PQC; S7, S8) is a distinct, conventional security program. It is **not** part of this decision and is neither justified nor governed by it (all seven slots agree).

**Short answer to the CTO's question:** *Can the bank adopt quantum computing, and is it ready?* Not for production or investment-decision use in portfolio construction. The evidence supports bounded research and benchmarking only. *Should the CTO authorize a bounded offline evaluation?* The evidence supports authorization as a management decision once the commencement gates are met. That decision stays with the CTO.

---

## 2. What quantum computing is, what it can do for business, and its main applications (from the run data)

> **Source caution:** S10 (IBM), S11 (Microsoft) and S12 (Google) are **vendor explainers with commercial interest**. They were captured on 2026-08-22. S11 is a partial capture (pages 1–3 of 6), and S11 and S12 show no page date. Statements from them are labelled **[vendor claim]**. Peer-reviewed or independent results are labelled separately.

**What it is**
- **[vendor claim]** Quantum computers use quantum physics to reach computational abilities that classical computers lack (S12). Their state descriptions grow exponentially, so they are hard to simulate classically: 40 two-state locations need about 2^40 numbers, over 130 GB (S11). Quantum hardware was proposed in the 1980s as a more efficient way to simulate quantum systems (S11).
- **[vendor claim]** Qubit technologies include trapped-ion, superconducting and topological qubits, and some need near-absolute-zero temperatures (S11). Hardware is available through cloud access (S10).
- **[vendor claim]** Classical computers remain best for most tasks, and quantum and classical systems work together in hybrid workflows (S10).

**What it can do today (delivered evidence, not vendor claims)**
- **Peer-reviewed experiment:** below-threshold surface-code memory on Google's Willow processor (S1, 2024-12-09). This is one building block of error correction, and the study includes no banking workload.
- **Peer-reviewed experiment:** certified randomness on a remotely accessed 56-qubit Quantinuum H2-1, with classical verification under specified assumptions (S2, 2025-03-26). This result is task-specific.
- No source in the register shows a quantum or hybrid method beating the best classical methods on any business workload at matched quality, runtime and cost (E1, E3, E7).

**Main applications, as vendors describe them**
- **[vendor claim]** Modeling physical systems in chemistry, materials and pharmaceuticals, and finding structure in data (S10).
- **[vendor claim]** Known algorithm families cover factoring (Shor's algorithm, which has implications for RSA/ECC encryption), search, linear systems, and simulation in chemistry, physics and materials (S11).
- **[vendor claim]** Google Quantum AI is *exploring* cleaner fertilization, more efficient batteries and pharmaceutical discovery, and *expects* some problems to be solved exponentially faster than on classical computers (S12). None of these applications is financial (E1).
- For a bank, the relevant research uses are optimization and simulation. Cryptographic risk is handled by the separate PQC program (E7, E5).

**Vendor targets and expectations (not delivered)**
- **[vendor target]** IBM targets Starling in 2029 with 200 qubits and 100 million gates (S6). S10 describes this as a 200-logical-qubit system and adds 2,000 logical qubits and 1 billion gates by 2033.
- **[vendor claim]** IBM states it demonstrated "quantum utility" in 2023 and expects first quantum advantages by late 2026 (S10). **Unresolved:** the register contains no independent confirmation that this happened by the cutoff (E2, E3, E4, E5, E6, E7).
- **[vendor claim, unsourced]** S10 cites an estimate that quantum computing could become a USD 1.3 trillion industry by 2035. The original source is not shown in the capture. All slots that address the figure exclude it as evidence.
- **[vendor claim]** IBM names open challenges: scaling processors and hardware, error correction, algorithm discovery, and software and middleware (S10).

---

## 3. Three-level assessment

| Level | Technology readiness | Business value | Organizational readiness |
|---|---|---|---|
| **Technology generally** | Real but task-specific progress (S1, S2, peer-reviewed). Fault-tolerant scale is a roadmap target only (S6, S10). Access is at the access and experimentation stage, not production (E4). | No delivered business-workload advantage in the register. Market and advantage claims are vendor expectations (S10–S12). | Not applicable at this level. Weak organizational readiness says nothing about technology maturity (E6). |
| **Intended application** (offline constrained portfolio benchmark, synthetic inputs) | Research-prototype invention. Innovation-level usefulness against the best classical baseline is **not** established (E2). S4: mixed-integer programming (MIP) performed strongly, and a bespoke classical heuristic beat the examined quantum approaches at fixed runtime. S5: gains were measured against randomized baselines, and the quantum subproblems were much smaller than the 250-asset universe. | At most sustaining or incremental research value (E1, E2). Significance undetermined and leaning against advantage (E3). The application suits generating the missing evidence because it is low-consequence by design (E7). | Not applicable without local facts. |
| **This organization** (JPMorgan Chase Bank, N.A.) | Group-level research capability: S9 (2021, historical) and the S3 OQC/AMD collaboration announced 2026-06-03. The London platform was *expected* to be fully operational within 12 months; its operational status is unconfirmed. | Information value only. Existing relationships may lower the cost of learning (E1, E7), but they do not shorten hardware maturity (E7). | **Conditional and not ready now** (E6). Approval status, budget, data approvals, platform access, operating capacity and owner are all unknown. Group-level relationships (S3, S9) do not establish this bank entity's access or approvals (E6). |

---

## 4. Seven numbered expert answers

All seven slots returned `status: valid`. No slot is unavailable or invalid. Partial abstentions are reported for each slot below.

**E1 – Technology Creation (business-model disruption)**
- For constrained portfolio optimization, the evidence does **not** support a current disruption mechanism. At most, hybrid quantum workflows are a sustaining or complementary research capability: one more solver component inside the classical stack (S4, S5, S9).
- At the general level, there is a credible long-run mechanism only as a conditional hypothesis (if fault-tolerant machines deliver advantage on economically relevant problems).
- **Readiness:** ready for bounded research and benchmarking, not for production or investment-decision use.
- **Abstains** on disruption potency (beyond the conditional hypothesis), assessed severity and outcome timing. No matrix cell is supported.

**E2 – Innovation classification**
- **General:** the science gate is met (S11). Invention gates are met for components and task-specific systems (S1, S2). Innovation is met only in a bounded, task-specific sense (S2). Commercialization is indicated but sustained profitable ventures are not established. Fault-tolerant scale gets no gate. The method is a breakthrough-class departure, but a breakthrough in business capability is unestablished. Hybrid workflows count as incremental architecture.
- **Application:** research-prototype invention. Innovation is unestablished (S4, S5, S9), and a breakthrough is not established.
- **Organization:** significance is incremental. The evaluation extends an existing research line and is not novel to the bank.
- **Abstains by scope** on adopt, defer or reject, readiness, disruption, diffusion and Promethean status. It routes those questions to E5 and E6.

**E3 – Promethean significance**
- **General:** a *qualified breakthrough* in constrained scientific domains (S1, S2). Potentially Promethean status remains a research hypothesis, and Confirmed is excluded.
- **Application:** significance is *undetermined* and leans against advantage (S4 contrary; S5 and S9 lack best-classical comparators).
- A suppression test, which is inference, finds that classical optimization would continue to serve portfolio construction without loss.
- **Recommendation within scope:** the evidence supports a bounded, reversible offline research evaluation, not production adoption.
- Reports no abstention on the general classification. Local readiness is undetermined.

**E4 – Diffusion**
- The technology is at the access and experimentation stage, not production or scaled use.
- The application is in research experimentation. The register shows no production deployment at any financial institution.
- Only one institution (JPMorganChase) appears in the register, so peer prevalence is unknown, which is not the same as zero. Peer rank and competitive urgency are not evidenced, and diffusion alone creates no deadline.
- Rogers attributes: local relative advantage is unevidenced and currently doubtful; trialability is plausible but local availability is unknown.
- **Abstains** on the bank's Rogers adopter category, peer prevalence and rank, general diffusion rate, and local relative advantage. It does not select an action and defers that to E5.
- Notes that its instructions carried a "proposed team synthesis" header while its metadata says "Team-Approved."

**E5 – Adoption action**
- **CATEGORY: PROOF_OF_CONCEPT.** The CTO may authorize, as a management decision, a 90-day offline synthetic-input benchmark. Commencement is gated on written confirmation of: owner, budget ceiling, approved provider and platform access, and sign-offs from Information Security (InfoSec), Vendor Risk, Technology Risk and Model Risk.
- Until those are confirmed, only internal design and classical-baseline work may proceed.
- Production or live advisory adoption is not supportable now.
- Comparators: a strong MIP solver, a bespoke heuristic (per S4), and the bank's current production optimizer, all on matched instances, constraints, runtime and fully loaded cost.
- Supplies proposed success criteria, stop conditions, rollback and a day-90 decision set (close, continue offline research, or run a second offline validation). Live use is not an option at day 90.

**E6 – Organizational readiness**
- **VERDICT: CONDITIONAL BOUNDED OFFLINE EXPERIMENT.** It is not ready now and must not start until the P0 conditions are accepted and evidenced.
- Phase verdicts:
  - Synthetic preparation: CONDITIONAL
  - Offline experiment: CONDITIONAL
  - Live supervised pilot: INSUFFICIENT INFORMATION (and outside the authorized boundary)
  - Sustained operation: INSUFFICIENT INFORMATION
- **Most constraining gap:** there is no evidenced local approval, funding or platform access for this evaluation at the bank entity.
- P0 conditions:
  - P0-1: signed charter with stop authority
  - P0-2: confirmed platform access
  - P0-3: Vendor Risk, InfoSec and Technology Risk approvals plus a written synthetic-only data boundary
  - P0-4: funded budget and protected staff time
  - P0-5: pre-registered benchmark protocol reviewed by Model Risk
  - P0-6: named owner and backup
- The verdict reflects missing evidence, not evidenced weakness.

**E7 – Technology landscape**
- Quantum computing is research-stage for business optimization and not production-ready for bank portfolio construction (high confidence).
- The evidence supports authorizing a bounded 90-day offline evaluation, **conditional** on confirming platform access, budget, data classification and risk approvals at kickoff.
- Proposes three 24-month scenarios: favorable, uneven progress, and constrained. Current evidence is most consistent with "uneven progress." This is inference, not a probability.
- 12–24-month options: (a) stop and monitor; (b) extend research; (c) a separately governed non-production shadow study on approved non-synthetic data, only if an acceptance condition is met and replicated.
- **Abstains** on ROI, timing and probability of advantage, and regulatory permissibility of third-party quantum cloud use.

---

## 5. Evidence and uncertainty: decision-critical claims

| # | Claim | Status | Scope, date and comparator check |
|---|---|---|---|
| 1 | Classical MIP was strong, and a bespoke classical heuristic beat the examined quantum approaches at fixed runtime on portfolio instances (S4). | **Observed result** (preprint) | First posted 2025-09-22. Bounded to the study's instances. The comparator is best classical. Not yet reproduced on the bank's task. |
| 2 | A hybrid pipeline decomposed a 250-asset set into hardware-executable subproblems, with quality gains (S5). | **Observed result** (preprint). Advantage is **not** established. | 2026-02-27. The comparator is randomized baselines, not best classical. Subproblem size is not universe size. |
| 3 | Below-threshold surface-code memory (S1). | **Observed result** (peer-reviewed) | 2024-12-09. A component only, with no banking comparison. |
| 4 | Certified randomness on a remotely accessed 56-qubit H2-1 (S2). | **Observed result** (peer-reviewed) | 2025-03-26. Task-specific. |
| 5 | OQC, JPMorganChase and AMD research collaboration; London platform expected fully operational within 12 months (S3). | **Reported institutional action** (announcement). Operational status is **unresolved**. | 2026-06-03. Expectation runs to about 2027-06 (E4, E6, E7 inference). Access for this bank entity is unconfirmed. |
| 6 | Bank-affiliated NISQ-HHL test on a Honeywell trapped-ion processor (S9). | **Observed result** (historical, preprint) | 2021-10-29. Shows no current benefit or readiness. |
| 7 | IBM Starling in 2029 (S6); 2,000 logical qubits by 2033 (S10). | **Vendor target** | Not delivered. Outside the 24-month horizon. |
| 8 | IBM expects first quantum advantages by late 2026 (S10). | **Vendor target / unresolved claim** | No confirmation in the register at the cutoff. |
| 9 | USD 1.3 trillion by 2035 market estimate (S10). | **Unresolved claim** (unsourced). Excluded. | Original source not shown. |
| 10 | Main applications: chemistry, materials, pharmaceuticals, structure in data, factoring, search, linear systems (S10–S12). | **Vendor target / expectation** | No independent application benchmark in the register. |
| 11 | Budget, data approvals, platform access, operating capacity and approval status are unknown. All local roles, thresholds and timelines are proposed. | **Case assumption** | Governs commencement. Blocks the start of the experiment. |
| 12 | Classical optimization would continue without loss if quantum were withdrawn (E3). | **Inference** (counterfactual) | Based on S4, S5, S9 and the case. |
| 13 | A bank benchmark will most likely show no advantage (E5, E7). | **Inference** | Rests mainly on one preprint (S4). |
| 14 | No production use of quantum portfolio optimization at any institution; peer prevalence unknown (E4, E7). | **Inference from absence** in the register | Unknown, not zero. |

**Main uncertainties**
- Whether any hybrid method beats tuned classical solvers on bank-relevant synthetic instances at matched cost. This is unknown and leans negative.
- The S3 platform's status and terms.
- Local approvals, budget and capacity.
- Vendor roadmap delivery.
- Peer-review and replication status of S4 and S5.
- The bank's own classical baseline, which no source measures (E2, E4).

**Evidence currency**
- S10–S12 were captured on 2026-08-22, which is older than S1–S9. E7 proposes that they expire for briefing reuse by 2027-02-22 (a proposed date).
- No slot re-opened or independently verified any source. E2 says this explicitly. Findings rest on the team's register.

---

## 6. Strongest alternative

**Alternative: MONITOR or DEFER.** Under this option, no evaluation is authorized now, and the bank watches for independent best-classical benchmarks, delivered hardware, and confirmation that the S3 platform is operational.

- **The case for it:** S4 makes a null result the most likely outcome. The S3 platform may not be operational within a 90-day window that starts soon. All commencement prerequisites are unconfirmed. Authorizing now risks vendor exposure and spending driven by novelty (E5's risk-officer argument; E6 timing note).
- **Why it is not the primary recommendation:**
  - Exposure is synthetic, offline and reversible.
  - The missing evidence is a bank-specific, matched-comparator, cost-accounted result that public sources do not supply.
  - A negative result is itself decision-useful.
  - The risk officer's objections are met by making the prerequisites hard commencement gates (E5) instead of withholding authorization.
- **When MONITOR takes over:** if platform access cannot be confirmed, or a control-function sign-off is refused, the action falls back to DEFER or MONITOR (E5 commencement trigger; E6 P0-2). Classical-only baseline work can continue (E6).

---

## 7. Conflict disposition

The panel does not split on the primary action. E5, E6 and E7 converge on a gated, bounded offline experiment, and E1 and E3 support research and benchmarking within their scopes. E2 and E4 abstain from action selection by design. Votes do not resolve the missing commencement gates, and those gates remain blocking.

The items below are framing differences within the same scope, and a few are true disagreements.

1. **Pre-gate work: E5 vs E6 (same scope, true disagreement)**
   - E5: until the prerequisites are confirmed, "only internal design and classical-baseline work may proceed."
   - E6: even synthetic preparation (benchmark definition, synthetic instances, classical baseline) is CONDITIONAL. P0-1, a signed charter with scope, decision rights and stop authority, "unlocks the start of synthetic preparation."
   - **Disposition:** the synthesis adopts the stricter reading for anything beyond scoping. A signed charter (P0-1) is the trigger for synthetic preparation. External quantum submissions additionally need P0-2 to P0-5.
   - **What would resolve it:** the CTO stating in the charter what pre-approval work is allowed.

2. **"Not ready now" (E6) vs "may authorize" (E5, E7)**
   - These are compatible. Authorization is a CTO decision that can be made now, while commencement is blocked until the gates are evidenced. The brief adopts this two-step reading.

3. **Application classification: "sustaining or complementary" (E1) vs "incremental, innovation unestablished" (E2) vs "undetermined, leaning against" (E3)**
   - These are different analytical lenses (disruption, innovation gates, significance) applied to the same evidence (S4, S5), and they point the same way.
   - No conflict needs disposition. What would move all three is a reproduced best-classical-beating result with the quantum contribution isolated.

4. **General classification: E2 ("breakthrough-class method, business-capability breakthrough unestablished") vs E3 ("qualified breakthrough in constrained scientific domains")**
   - These are consistent in substance. Both rest on S1 and S2, and both deny a business-capability or Promethean label. E2 records the competing reading and its resolving criterion: independent task-level advantage.

5. **S6 qubit count**
   - The S6 register entry says "200 qubits." S10 and some slots (E1, E3, E7) say "200 logical qubits."
   - This is recorded as a source-wording difference, not a substantive conflict. It is resolved by re-checking S6 at the next quarterly refresh.

6. **Process notes for the audit trail, not conflicts**
   - E4's instruction header ("proposed team synthesis") differs from its "Team-Approved" metadata.
   - E3's version string keeps "1.0-team-candidate."
   - The seven-specialist approval reconfirmation on 2026-12-05 is reported by a team member, and separate signatures were not collected (E1, E2, E4, E5, E6 lineage).
   - E5 and E6 report that no human dissent or review records were supplied.

---

## 8. Action owner and checkpoints

All roles below are **proposed** in the case and require acceptance. All dates are **proposed** unless they come directly from a source.

- **Accountable decision-maker:** CTO. This is confirmed as the decision-maker in the case (E6).
- **Proposed evaluation owner:** Applied Research lead, with a named backup (E5, E6 P0-6).
- **Proposed business sponsor:** portfolio quant sponsor (E5, E6).
- **Proposed independent reviewer:** Model Risk (E3, E5, E6).
- **Proposed gating functions:** Information Security, Vendor Risk, Technology Risk (E3, E5, E6, E7).

| Checkpoint | Timing | Reviewer (proposed) | Next decision |
|---|---|---|---|
| Commencement gate: P0-1 to P0-6 evidenced, and S3 or other platform status confirmed | Before the first external hardware submission | CTO | Start the PoC, or DEFER if a sign-off is refused (E5, E6) |
| Mid-point review | About 45 days after kickoff (proposed; E3 proposes a mid-point) | Applied Research, Model Risk | Continue or pause |
| Day-90 readout against pre-registered comparators and total cost | 90 days after approval (case-supplied duration) | Model Risk, portfolio quant sponsor | Close, continue offline research, or run a second offline validation. **No live use.** (E5) |
| Quarterly vendor roadmap and benchmark refresh | First by 2027-03-05, then quarterly (proposed, E5, E7) | Applied Research lead | Whether to widen the offline benchmark |
| Verify the IBM late-2026 advantage expectation (S10) | By 2027-03 (proposed, E5, E7) | Applied Research lead | Update the general maturity view only |
| S3 platform operational check | At kickoff and quarterly; against the about-2027-06-03 expectation (E7) | CTO office, Vendor Risk | If missed, record the slip and do not move the date forward |
| 12-month evidence review | 2027-12-05 (proposed, E5) | Applied Research, Model Risk | Whether a separately governed later experiment could be proposed |
| 24-month strategic reassessment | 2028-12-05 (proposed, E5) | CTO | Maintain research, expand, or MONITOR |

---

## 9. Trial gates, stop and fallback criteria

**Commencement gates.** All are required before any external quantum submission. Sources: E5 and E6 P0, E3, E7.

1. A signed charter with scope, the 90-day boundary, decision rights, explicit stop authority, and a prohibition on live use (P0-1).
2. Confirmed platform access and terms for this bank entity within the window, with operational status checked at kickoff (P0-2).
3. Vendor Risk, InfoSec and Technology Risk approval of the specific provider and access path, including what code, problem formulations and metadata may leave the bank. A written synthetic-only data boundary that prohibits real, redacted or confidential data. A pre-submission data check. Confirmation that the environment is isolated from production and trading systems (P0-3; E5 gates 1–3).
4. A funded budget and compute ceiling set by the CTO, and protected staff time (P0-4). The ceiling is **not supplied** and blocks commencement.
5. A pre-registered benchmark protocol reviewed by Model Risk (P0-5). It must include:
   - matched instances, constraints, runtime and fully loaded cost
   - comparators: tuned MIP, a bespoke classical heuristic, and the bank's production optimizer
   - quantum subproblem size recorded against the full universe size
   - isolation of the quantum step's contribution
   - reproducibility logging: seeds, versions, hardware and calibration dates
   - management-set acceptance tolerances fixed before runs
6. A named owner and backup (P0-6). A commitment, made in advance, to report null or negative results (P1-1).

**Proposed success criterion.** This is a management proposal, not an empirical threshold. Sources: E5 and E3. The hybrid workflow beats the best classical comparator on solution quality at equal or lower wall-clock time and total cost, across a pre-registered majority of instances. Results must be reproducible on rerun, and differences must be larger than run-to-run variation. E7 supplies no numerical gate. Management sets the tolerances.

**Immediate stop conditions.** Sources: E5, E6, E3.
- Real or confidential data is found in the pipeline.
- Any connection to production or trading systems is found.
- An unapproved provider or unapproved terms are used.
- The budget ceiling is reached.
- Results cannot be reproduced.
- Anyone attempts to use outputs in a live investment decision.
- Platform access cannot be confirmed at kickoff.
- The owner or reviewer becomes unavailable without backup coverage.

**Fallback and rollback.**
- End the workstream and delete externally held artifacts under vendor terms. Classical production is unaffected (E5).
- If the platform is unavailable or terms change, pause quantum runs and continue the classical-only benchmark (E6).
- If acceptance criteria fail, record the null result. Any later phase needs a new protocol (E6).
- Inconclusive or modestly positive results do **not** trigger scaling or live use (E5).

**Evidence that would justify a later use decision.** Any later use would still need a separate governance decision. Sources: E1, E3, E5, E6, E7.
- Reproducible, Model-Risk-validated results show the hybrid workflow at comparable or better quality, or better time-to-solution, than the best classical solvers at acceptable total cost.
- The results hold on bank-relevant instance sizes, not just subproblem sizes.
- The gain is attributable to the quantum step and holds or grows with scale.
- The results are corroborated by independent or peer-reviewed external benchmarks beyond vendor claims.
- Delivered (not roadmap) hardware capability is available on accessible terms.
- Data boundaries are approved for any non-synthetic data.
- Continuing ownership and support are accepted.

**Separate supporting workstream.** PQC transition (S7 NIST FIPS 203/204/205; S8 NIST IR 8547). It uses conventional infrastructure. The bank's applicable obligations and implementation status are outside this packet and must be determined separately. It is not bundled into this approval.

---

## 10. Pending human disposition

| Item | Owner (proposed) | Status |
|---|---|---|
| Authorize or decline the bounded offline evaluation | CTO | **Pending** |
| Set the budget and compute ceiling | CTO and sponsor | **Pending** (blocks commencement) |
| Accept the owner, backup and sponsor roles | CTO office | **Pending** |
| Confirm S3 or other platform access and terms | Applied Research lead, Vendor Risk | **Pending** |
| InfoSec, Vendor Risk and Technology Risk approvals and the data boundary | Named control functions | **Pending** |
| Approve the benchmark protocol and acceptance tolerances | Model Risk, management | **Pending** |
| Regulatory or legal view on research use of external quantum cloud services | Counsel | **Pending** (not assumed) |
| PQC obligations and status | Separate security program | Out of scope |

**This synthesis approves nothing.** It does not approve deployment, spending, vendor selection or policy change.

---

## 11. Audit trail

- **Case hash (all slots):** `f620986c63d7449e8e7c0ec42e1779a7c7c7a6cd14d2606d0289389284ee0b31`
- **Evidence register:** S1–S9, compiled and reviewed by the team up to 2026-12-02. S10–S12 are vendor PDF captures reviewed 2026-08-22.

| Slot | Role | Agent and version | Status | Output sha256 | Lineage note |
|---|---|---|---|---|---|
| E1 | Technology Creation | Team Emerging Technology Creation Agent v0.1.1-team | valid | `f13b57ff071a93fef422038dfd154ecbf21ecb037caf0b1b9a79f37edddc0757` | Renamed from the Disruption Agent on 2026-12-05; analytical rules unchanged. |
| E2 | Innovation classification | Team Innovation Classification Agent, SubAgent 2, v1.1-team-synthesis | valid | `a7a6a5f126a3d8d7245a7f02aeb49d593149db877b74896431c41818c1cccd26` | Team-approved package; acceptance confirmed 2026-10-07. |
| E3 | Promethean significance | Team Promethean Technology Classification Agent v1.0-team-candidate | valid | `1119dcec60addf01145e7c0f5689425db1317a74bf3c152cf1b47477ef3f7958` | Team-approved 2026-12-05; keeps the "candidate" label. |
| E4 | Diffusion | Team-Approved Diffusion Agent v1.0-team-approved | valid | `7c48381cbc108c8d45c25d308038c28439ffd10153b28fbab897ec906e286818` | Instruction header still says "proposed." |
| E5 | Adoption action | Team Emerging Technology Adoption Agent v1.0-final-2026-11-04 | valid | `1cc14db53d581ada775c9491ce0782852d4e6df653215094d4c5467fa7262a9b` | Supplied final team package. |
| E6 | Organizational readiness | Team SubAgent 6, Organizational Adoption, v1.0.0 | valid | `b6026a2c475d746bd4a86e70c86fe0d73f5219fdbc9933cf4478e8f2c3e6e48e` | Lab 8 consolidation; approval confirmed 2026-11-11. |
| E7 | Technology landscape | Team Emerging Technology Landscape Agent team-1.1 | valid | `a93385f24bf1f726b05edf01c5bb7f2636df854ca2bea581db120d2594eef4c5` | Team-approved 2026-12-05. |

- The unanimous seven-specialist approval was reconfirmed on 2026-12-05. It was reported by a team member, and separate signatures were not collected.
- The original slot outputs are kept unchanged in the run data. This brief paraphrases them and cites source IDs.

---

# CTO briefing: four-slide outline

## Slide 1 – Decision

- **Recommendation (advisory): EXPERIMENT.** A capped 90-day offline proof of concept of hybrid quantum-classical constrained portfolio optimization, using synthetic inputs only, with no trading and no live influence. Classical production is retained.
- **It cannot start yet.** Permission, the data boundary, the owner and sponsor, the budget, platform access and the evaluation protocol are unconfirmed, and they are hard gates.
- **Not ready for production or investment-decision use.** No evidence shows an advantage over the best classical solvers.
- **What quantum computing is:** cloud-accessible hardware using quantum states that are exponentially hard to simulate classically. Vendors cite simulation in chemistry, materials and pharmaceuticals, finding structure in data, factoring, search and linear systems as main applications **[vendor claims]**. Delivered results are task-specific so far.
- **Value is learning:** a bank-specific, matched-comparator answer, where a null result is still useful.
- **Decision pending the CTO.** This brief approves nothing.

*Slide notes:* E5 PROOF_OF_CONCEPT; E6 CONDITIONAL BOUNDED OFFLINE EXPERIMENT; E7 conditional authorization; E1 and E3 support research and benchmarking. Definitions from S10, S11, S12 (vendor explainers, captured 2026-08-22, S11 partial). Delivered milestones S1, S2 (peer-reviewed). Contrary benchmark S4. Local unknowns from intake `capabilities_constraints`. The USD 1.3T estimate (S10) is excluded as unsourced.

## Slide 2 – What the specialists found (E1–E3)

- **E1 Creation and disruption:** there is no current disruption mechanism for portfolio optimization. At most, quantum is a sustaining solver component. The long-run mechanism is a conditional hypothesis. E1 abstains on severity and timing.
- **E2 Innovation:** for the technology generally, the science gate is met, invention is met for components, and innovation is met only for specific tasks. For the application, it is a research-prototype invention and innovation is *unestablished*. For the bank, significance is incremental.
- **E3 Significance:** a qualified breakthrough in constrained scientific tasks. Potentially Promethean is a hypothesis only. Application significance is undetermined and leans against advantage.
- **Common thread:** the benchmark to beat is tuned classical MIP and heuristics, and no source in the register beats them at matched cost.

*Slide notes:* S1 (2024-12-09), S2 (2025-03-26) peer-reviewed. S4 preprint (2025-09-22): classical outperformed the examined quantum approaches at fixed runtime. S5 preprint (2026-02-27): randomized baselines, subproblems smaller than the 250-asset universe. S9 (2021) historical. S6 and S10 roadmaps are vendor targets. E2 and E3 differ only in wording on the general "breakthrough" label (Section 7, item 4). E2 abstains by scope on action and readiness.

## Slide 3 – Diffusion, adoption, readiness and landscape (E4–E7)

- **E4 Diffusion:** the technology is at the access and experimentation stage, with no production use at any financial institution in the evidence. Peer prevalence is unknown, not zero, and there is no evidence-based competitive urgency. E4 abstains on the bank's adopter category.
- **E5 Adoption action:** PROOF_OF_CONCEPT, gated on written sign-offs. Comparators are MIP, a bespoke heuristic and the bank's production optimizer. At day 90 the options are close, continue offline, or validate again offline. No live use.
- **E6 Organizational readiness:** conditional and not ready now. The most constraining gap is no evidenced local approval, funding or platform access. Six P0 conditions apply. The verdict reflects missing evidence, not evidenced weakness.
- **E7 Landscape:** research-stage and not production-ready (high confidence). Current evidence is most consistent with the "uneven progress" scenario. ROI cannot be estimated.
- **One disagreement to settle:** whether pre-approval synthetic preparation needs a signed charter first. E6 says yes. E5 allows internal design and baseline work. The brief adopts the charter-first reading.

*Slide notes:* S3 (2026-06-03): London platform *expected* fully operational within 12 months, status unconfirmed. Group-level relationships (S3, S9) do not establish this bank entity's access (E6). E4 instruction-header note and the approval-reconfirmation lineage are in the audit trail. Scenario labels are inference, not probabilities (E7).

## Slide 4 – Trial gates, fallback and separate workstream

- **Gates before any external quantum run (all proposed):**
  - signed charter with stop authority
  - confirmed platform access and terms
  - InfoSec, Vendor Risk and Technology Risk approvals
  - written synthetic-only data boundary and pre-submission check
  - budget ceiling set by the CTO
  - Model-Risk-reviewed pre-registered protocol with management-set tolerances
  - named owner and backup
- **Stop immediately if:** real or confidential data appears, a production or trading connection is found, a provider is unapproved, the budget is hit, results are irreproducible, or anyone attempts live use.
- **Fallback:** end the workstream and delete external artifacts. If the platform is unavailable, continue classical-only baseline work. Classical production is unaffected. Inconclusive results do not scale.
- **Later use would need:** a reproduced, Model-Risk-validated, cost-normalized advantage over best classical at bank-relevant sizes, attributable to the quantum step, independently corroborated, plus delivered hardware and approved data and vendor terms, and then a separate governance decision.
- **Separate workstream: post-quantum cryptography.** It runs on conventional infrastructure, its obligations are determined separately, and it is not bundled into this decision.

*Slide notes:* Gates from E5 (gates 1–5, commencement trigger), E6 (P0-1 to P0-6, P1-1, P1-2), E3 and E7. Proposed checkpoints: day-90 readout; quarterly refresh from 2027-03-05; S3 check against about 2027-06-03; 12-month review 2027-12-05; 24-month reassessment 2028-12-05 (E5, E7; all proposed). PQC: S7 (2024-08-13), S8 (2026-10-27). Regulatory permissibility of external quantum cloud use is referred to counsel (E5, E7).
