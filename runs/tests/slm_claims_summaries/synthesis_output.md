# Management Brief: On-Premises Small Language Model (SLM) for Claim-File Summaries

**Decision owner:** Chief Claims Officer (CCO)
**Requested use and scope:** an on-premises SLM drafts first-pass summaries of incoming property claim documents (adjuster notes, repair estimates, correspondence). A licensed adjuster reviews and edits every summary. The model makes no coverage, payment or fraud decisions.
**Assessment cutoff:** 2026-12-05. **Evidence:** three vendor pages (S1 IBM, S2 Microsoft, S3 Google), captured 2026-08-22.
**Organization:** a hypothetical regional P&C insurer. Every organizational fact below is a case assumption.
**Status of this brief:** advisory only. It does not approve deployment, spending or any policy change.

**Claim labels used in this brief**

| Label | Meaning |
|---|---|
| OBS | Observed result. None exists in this record. |
| INST | Reported institutional action, such as a vendor release or a team approval. |
| VEND | Vendor target or vendor-stated claim. Not independently observed. |
| CASE | Case assumption. |
| INF | Inference. |
| UNRES | Unresolved claim. |

---

## 1. Decision

**Primary action: EXPERIMENT.** The experiment is a capped, isolated, offline proof of concept (PoC) on closed (retrospective) routine property claim files. It needs conditional approval in principle, and **it cannot start until all five commencement controls are evidenced.** These are permission, data boundary, sponsor, budget and evaluation controls (see section 9).

- **Live use with adjusters is not recommended and is blocked.** None of the live-use requirements is met:
  - documented performance against a relevant baseline
  - approved data and vendor controls
  - governance approval
  - operating ownership
  - fallback
- **If any commencement control cannot be evidenced, the PoC start becomes DEFER.** Monitoring triggers stay active, and only synthetic preparation (no real data) may continue under the conditions in section 9.
- **Starting the PoC is blocked today.** Organizational readiness (E6) is "conditional bounded offline experiment, not ready now." The main reasons:
  - no on-premises GPU compute exists (CASE)
  - no permitted data boundary for historical claim files is in place (CASE, status unspecified)
  - the USD 120,000 cap is not approved (CASE)
- **The unanimous team approval of the seven specialists does not close any of these gates.** That approval was reported, not signed.

## 2. Three-level assessment

| Level | Technology readiness | Organizational readiness | Business value |
|---|---|---|---|
| **Technology generally** | Open-weight SLMs with commercial-use terms, quantized checkpoints and local runtimes (llama.cpp, vLLM) are available for self-hosting (VEND/INST, S3; S1). Quality is shown only by vendor self-report on unrelated tasks (VEND, S2: math benchmark only). | Not applicable at this level. | Main value: generative capability can run in-house, which keeps data local (INF). There is no adoption, cost or independent quality data (UNRES). |
| **Intended application** | Plausible fit: bounded text-to-text task, human in the loop, vendor-stated 128K-256K context (VEND, S3). Faithfulness on claim documents is unmeasured (UNRES): omission, fabrication and handling of scanned estimates. Innovation gate for this exact use: not established (E2). | Not applicable at this level. | Net benefit = reading time saved minus verification and correction time minus cost. All three terms are unmeasured (UNRES). Non-generative alternatives are uncompared. |
| **This organization** | No GPU servers, no ML engineers (CASE). S3 memory figures exclude KV cache for long files, so hardware sizing is unverified (INF). | Offline PoC: conditional, not ready now. Live supervised pilot: remediate first. Sustained operation: insufficient information (E6). | No reading-time baseline exists (CASE), so value cannot be sized. The main near-term value is decision evidence plus option value (E3, E5, E7). |

## 3. The seven expert answers

All seven slots are **valid**. No slot is unavailable, invalid or abstaining as a whole. Partial abstentions inside slots are listed with each answer.

1. **E1, Technology Creation** (Team Emerging Technology Creation Agent v0.1.1-team)
   - **Answer:** the application is a sustaining or complementary efficiency tool, not a business-model disruption. A disruption mechanism is not supported. Severity and timing are unclassified, and no matrix cell is supported.
   - **Bounded implication:** a reversible learning action such as a capped offline evaluation would produce the missing evidence. No live use should be inferred.
   - **Abstains on:** disruption potency beyond "not supported," severity and timing.

2. **E2, Innovation classification** (Team Innovation Classification Agent, SubAgent 2, v1.1-team-synthesis)
   - **SLM family:** has passed the innovation gate and entered commercial delivery (vendor-reported). Classified as **incremental** compared with LLMs. A competing reading, that SLMs are a deployment-mode departure, is preserved.
   - **Exact application:** innovation gate **not established**, because there is no working system and no results. It would be incremental if realized.
   - **Organizational significance:** incremental, unmeasured.
   - **Recommends:** evidence collection only. These are a baseline, a dated evaluation of a named model and version, a documented system boundary, and independent benchmarks.
   - **Abstains on:** the approve/monitor/defer decision, which is outside its scope and routed to E5 and E6.

3. **E3, Promethean significance** (Team Promethean Technology Classification Agent v1.0-team-candidate)
   - **Classification:** "Qualified – Incremental with substantial constraint reduction" in data locality and hardware cost. Breakthrough is possible but not established. Potentially Promethean is not supported: there is no categorical barrier, and alternatives would return.
   - **Application benefit:** low confidence. **Local readiness:** low.
   - **Recommends:** the CCO approve a capped, offline-only evaluation instead of deferring, conditional on gates. Keep monitoring if hardware, budget or owners cannot be confirmed.
   - **Significance should influence the decision only modestly.**

4. **E4, Diffusion** (Team-Approved Diffusion Agent v1.0-team-approved)
   - **Evidence shows:** access-level availability of open-weight SLMs as of mid-2026 (VEND).
   - **Abstains on:** diffusion rate, stage and trend; peer rate and peer position (unknown, not zero); Rogers adopter category; and application-level relative advantage.
   - **Finds:** no competitive urgency and no evidence that waiting is safe relative to peers. Whether the pragmatic-follower condition ("not first in market") is met cannot be tested.
   - **Does not select an action.** An offline evaluation's justification does not depend on peer diffusion.

5. **E5, Adoption action** (Team Emerging Technology Adoption Agent v1.0-final-2026-11-04)
   - **Category:** PROOF_OF_CONCEPT. The CCO may approve an isolated offline PoC on closed routine property files. Live use is **DEFERRED**.
   - **Six commencement prerequisites.** If any is unconfirmed, the PoC becomes DEFER:
     1. CCO approves budget and scope
     2. named business owner and technical owner
     3. written privacy/compliance permission
     4. CISO approval of the isolated environment
     5. a compute path within the cap
     6. model-risk approval of the protocol
   - **Design:** non-generative comparators are mandatory (manual reading, search/highlighting, structured extraction). The evaluation is pre-registered with management-set thresholds. There is no automatic graduation to live use.
   - **Confidence in this posture:** moderate to high.

6. **E6, Organizational readiness** (Team SubAgent 6, Organizational Adoption v1.0.0)
   - **Phase verdicts:**
     - synthetic preparation: conditional
     - bounded offline experiment: **conditional, not ready now**
     - live supervised pilot: **remediate first**
     - sustained operation: **insufficient information**
   - **Blocks the offline start (each alone):** no on-premises compute (evidenced absence) and an unverified data boundary.
   - **P0 items that must be met before start:** evaluation charter, data-use approval, provisioned environment, owner and contractor statement of work, approved protocol with protected reviewer time.
   - **No dimension is averaged.**

7. **E7, Technology landscape** (Team Emerging Technology Landscape Agent team-1.1)
   - **Landscape:** SLMs are an established, actively released class that is technically available for self-hosting. They are unproven for accuracy-critical summarization in regulated settings.
   - **Supports:** considering a capped offline evaluation in Q1-Q2 2027 instead of deferral, once tolerances are set and the cap is confirmed. It does not support live use in the current horizon. Monitoring-only is the fallback.
   - **Scenarios to end-2027:** favorable, uneven or constrained. No probabilities are given.
   - **Evidence expiry:** reliance on S3 lapses 2027-02-22 unless refreshed.

## 4. Evidence and uncertainty

**Decision-critical claims, checked for scope, date, comparator and relevance**

| # | Claim | Label | Scope / date / comparator check | Decision relevance |
|---|---|---|---|---|
| C1 | Open-weight SLMs permitting responsible commercial use can be downloaded and self-hosted (Gemma 4: E2B to 31B; llama.cpp, vLLM) | INST (release) + VEND | S3, updated 2026-07-08, captured 2026-08-22. Licence not legally reviewed. | Supports technical feasibility of keeping data in-house. |
| C2 | Weight-loading memory: 12B is 6.7 / 13.4 / 26.7 GB (4 / 8 / 16-bit); 31B is 17.5 GB (4-bit) / 69.9 GB (16-bit) | VEND | S3. Approximate. Excludes KV cache, context and serving software. | Hardware sizing for long claim files is **unresolved** (UNRES). |
| C3 | Quantization-aware checkpoints perform "nearly identically" to high-precision versions | VEND / UNRES | S3. No independent benchmark. Comparator is the vendor's own high-precision model. | Not transferable to summarization faithfulness. |
| C4 | Phi-4 (14B) outperforms comparable and larger models on math competitions | VEND | S2, 2024-12-12 / 2025-01-08, nearly two years old. Math only. | **Off-scope.** Withheld as performance evidence for this use. |
| C5 | Azure AI Foundry offers groundedness detection and monitoring | VEND | S2. Hosted service. | Likely unusable under the data-residency rule (INF). Not assumed available on-premises. |
| C6 | SLMs are "quickly gaining ground" | UNRES | S1, undated, no data. | Not adoption evidence. Disregarded. |
| C7 | DistilBERT is 40% smaller, 60% faster and retains 97% of BERT's capability | UNRES (secondary citation, original not in capture) | S1. Encoder model; comparator is BERT. | Irrelevant to generative summarization. |
| C8 | SLM summaries are accurate on claim documents, and omission and fabrication rates are acceptable | UNRES | No evidence. | **Decision-critical gap. Blocks live use.** |
| C9 | Adjuster review catches omissions in fluent drafts | UNRES | No evidence. Automation-bias risk (INF). | Blocks live use. To be measured with seeded errors in the PoC. |
| C10 | Adjuster time is saved after verification | UNRES | No baseline exists (CASE). | Blocks any value or ROI claim. |
| C11 | USD 120,000, one contractor, 4 months covers hardware, contractor and reviewer time | CASE (not approved) / UNRES | No quotes. | Commencement gate (budget). |
| C12 | No GPU servers, IT team of 40, no ML engineers, data must stay in-house | CASE | Scenario. | Drives readiness and blocks the start until a compute path and data boundary exist. |
| C13 | State regulators expect explainable, fair claims handling | CASE | Not verified against primary sources. | Live-use gate. Compliance must confirm. |
| C14 | Unanimous approval of all seven specialists reconfirmed 2026-12-05 | INST (reported by a team member; no signatures) | Same day as cutoff. | Audit and lineage only. Does not resolve any gate. |

**No observed result (OBS) exists anywhere in the record.**

**Withheld for lack of support:**
- any performance figure for this application
- any time-saving or ROI figure
- any cost-sufficiency claim
- any regulatory requirement
- any adopter category or peer position

**Main uncertainties:**
- task-specific omission and fabrication rates
- how well the model handles long, scanned or tabular content
- the true hardware footprint with long context
- how effective reviewers are
- whether the work can be sustained after the contractor leaves
- whether the cited models have been superseded since 2026-08-22

**Source-level conflict:** S1 defines SLMs as "a few million to a few billion" parameters, while S3 and the case go up to about 31B. This does not change the decision. The model, size and quantization to be evaluated must be named so that the use is not judged by the most capable model in the family (E2).

## 5. Strongest alternative

**Defer the PoC and monitor.** Begin with low-cost, model-free work: a manual reading-time baseline, and possibly non-generative tools (search/highlighting, structured extraction).

**Case for it** (E5 risk-officer objection, E6 not-ready verdict):
- There is no baseline, no ML capability, no hardware and only vendor evidence.
- The PoC may be inconclusive, create sunk cost and build pressure to "graduate" to live use.
- Simpler tools may capture most of the value with lower fabrication risk.

**Why it is not primary:**
- An isolated offline PoC on closed files exposes policyholders to almost no harm and can be fully reversed.
- It is the only route that produces the missing local evidence (E3, E5, E7).
- Monitoring alone would leave the same gaps open (E5).

**Where the alternative is absorbed into the recommendation:**
- Non-generative comparators are mandatory in the PoC design.
- The baseline is the PoC's first deliverable.
- **This alternative becomes the outcome automatically if any commencement control is not evidenced.**

## 6. How conflicts are resolved

| Conflict (same scope) | Competing claims | Disposition | What would resolve it |
|---|---|---|---|
| **Readiness to start the offline PoC** | E3, E5, E7: approve the capped offline PoC (conditional). E6: not ready now; compute and data boundary each block the start. E6's own contrary note: the infrastructure gap may close quickly. | **Compatible once sequenced.** Approval in principle can be given now, but the start is blocked until the P0 artifacts exist. E6's blockers govern the start date. | Signed charter, written data-use approval, CISO-approved environment passing a synthetic test run, accepted owners and statement of work, approved protocol. |
| **What happens if gates are unmet** | E3, E7: monitor. E5: DEFER. E6: remediate / insufficient information. | Recorded as **DEFER the PoC start, with monitoring triggers active**, plus conditional synthetic preparation (E6). Labels differ, substance agrees. | CCO selects the label when the fallback is triggered. |
| **Significance classification** | E1: sustaining, not disruptive. E2: incremental, with a deployment-mode-departure reading preserved. E3: incremental with substantial constraint reduction, breakthrough possible but not established. | **No contradiction.** The constructs differ and all converge on "not breakthrough on current evidence." Classification does not drive the action (E3: modest influence). | Independent benchmarks comparing local SLMs with cloud LLMs on long-document summarization. |
| **PoC comparators** | E3: compare 2-3 open-weight SLMs. E5: comparators must include manual reading, search/highlighting and structured extraction. | **Combined as a proposal:** manual baseline + non-generative comparators + a small model shortlist, sized to the cap. | Model-risk reviewer approves the protocol. |
| **Evaluation report date** | E3: end of Q2 2027. E5: go/no-go meeting by 2027-07-31. | Both labeled **proposed**. CCO sets the date in the charter. | Evaluation charter. |
| **Action abstentions** | E2, E4: do not select an action (scope-bound). | Recorded as **scoped abstentions**, not dissent. | Not applicable. |

**No numeric vote or average was used.** Unanimity among the experts does not override a missing gate.

## 7. Action owner and checkpoints

All roles below are **proposed** until each person accepts in writing. All dates are **proposed**, except the time horizon given in the intake (decision in December 2026, evaluation window Q1-Q2 2027, review by end of 2027; CASE).

**Owners**
- **Decision owner:** CCO, who also holds stop authority.
- **Evaluation (business) owner:** a claims operations lead designated by the CCO (proposed).
- **Technical co-owner:** CIO / infrastructure lead (proposed).
- **Control owners:**
  - CISO: environment and egress
  - compliance and privacy officer: data-use permission, regulatory memo
  - model-risk reviewer: protocol and thresholds
  - counsel: model licence
  - claims team leads: baseline, reference fact lists, reviewer time

**Checkpoints**

| When (proposed) | Checkpoint | Next decision |
|---|---|---|
| Dec 2026 – 2027-01-31 (E5, E6) | All commencement controls evidenced (section 9) | Start the PoC, or DEFER and name the unmet control |
| Before any hardware purchase (E3, E7) | Costed compute plan including long-context memory, checked against the cap | Buy, rescope (smaller model, shorter inputs) or defer |
| By 2027-02-22 (E7) | Refresh of model-landscape evidence; S3 reliance expires | Update the model shortlist |
| Monthly during the PoC (E5) | Spend against cap; interim high-severity fabrication and omission rates against pre-set limits | Continue, adjust or stop |
| Quarterly from 2027-03-31 (E5, E7) | Watch for regulator/NAIC guidance and independent benchmarks | Update PoC criteria and live-use prerequisites |
| End of Q2 2027 / by 2027-07-31 (E3, E5) | PoC report: baseline, net time, error rates by severity, reviewer catch rate on seeded errors, comparator results, run-rate cost | Stop; adopt a non-generative alternative; extend offline; or prepare a separately approved bounded live experiment proposal |
| By 2027-12-31 (intake) | Full reassessment of the posture | Retain, revise or retire |

## 8. Stop and fallback criteria

**Stop immediately** (E5, E6, E3):
- any policyholder data leaves the approved environment, or any access-control or logging failure occurs
- any PoC output is used on a live claim
- projected spend exceeds the approved cap
- the owner, IT counterpart or contractor is lost without a written replacement
- the interim high-severity fabrication rate exceeds the pre-set limit

**Pause and re-baseline:**
- reviewer workload exceeds the protected hours
- the model version, quantization, prompt or extraction pipeline changes mid-evaluation

**Exit at the report:**
- thresholds missed
- net time is no better than the baseline
- no advantage over the non-generative comparators

**Fallback:**
- Adjusters continue manual reading. No AI drafts are produced at any point outside the PoC.
- Rollback steps: delete outputs and test copies per privacy guidance, then decommission or repurpose hardware.
- If the PoC never starts, the outcome is DEFER with monitoring triggers active.

**Thresholds:** none are supported by the evidence. Management must set the material-omission rate, high-severity fabrication limit, minimum net time saving and turnaround **before testing**. E5's "zero uncorrected high-severity fabrications in the sample" is a **proposed** criterion. A small zero-event sample does not prove rare-error safety (E5).

## 9. Trial gates

**Before the offline PoC starts.** Each of the following must be evidenced by an artifact:
1. **Sponsor:** a signed evaluation charter from the CCO covering scope, success and failure questions, and stop authority. A named business owner and technical co-owner have accepted the roles.
2. **Budget:** the cap and its split (hardware, contractor, reviewer time) are formally approved, and a compute path within the cap is confirmed.
3. **Permission:** written confirmation from the privacy/compliance officer that internal test use of closed claim files is permitted, including de-identification, retention and deletion. Counsel has reviewed the model licence.
4. **Data boundary:** the CISO has approved an isolated on-premises environment with no egress, no vendor telemetry and access logging. A test run on synthetic documents has passed.
5. **Evaluation controls:** the model-risk reviewer has approved a protocol with a representative sample (about 150-300 files is proposed by E5), an error taxonomy, blind adjuster scoring where feasible, seeded-error tests and pre-set thresholds. Reviewer hours are protected.

**Before any live use.** This needs a separate decision and is not authorized here:
- documented omission and fabrication rates by severity, and net time, against the measured baseline
- measured reviewer catch rate
- a traceability design linking each summary statement to its source, plus an audit trail
- CISO, privacy, model-risk and compliance sign-off, including a dated memo on state regulatory expectations
- an accepted live operating owner and post-contract support
- a workflow that enforces the ban on the model influencing coverage, payment or fraud decisions
- reviewer training and monitoring for over-trust
- fallback to manual reading, and a stop right that can actually be exercised

## 10. Supporting workstreams

These are separate from the primary action.

- **W1. Reading-time baseline and reference fact lists** (claims team leads). Model-free, and useful whatever the decision. Needs the same data-handling approval if real files are used.
- **W2. Synthetic preparation** of the protocol, rubric and synthetic test documents (E6). May proceed under the charter plus CISO confirmation of the tool and environment. **No real policyholder data.**
- **W3. Regulatory and standards watch** (compliance, quarterly). Covers state regulators and NAIC.
- **W4. Model-landscape and independent-benchmark refresh** (CIO delegate, by 2027-02-22, then quarterly).
- **W5. Capability continuity:** knowledge transfer from the contractor to an IT counterpart (E5, E6).

The case names no distinct related technology workstream comparable to post-quantum cryptography alongside quantum computing.

## 11. Pending human disposition

- **CCO:** approve, amend or decline the conditional approval in principle for the offline PoC. Set or confirm the evaluation dates, thresholds and fallback label.
- **CCO / Finance:** decide on the budget cap and its composition. It is not approved and is not approved by this brief.
- **Compliance and privacy officer:** decide on data use for closed claim files.
- **CISO:** approve the environment and egress controls, and confirm whether downloading open weights meets software-supply-chain policy.
- **Model-risk reviewer:** confirm that the model-risk framework covers generative models, and approve the protocol.
- **Counsel:** review the licence of the candidate model.
- **Team / course:**
  - confirm the lineage records: E1 was renamed on the cutoff date; E3 keeps the "candidate" version label although it is team-approved; the 2026-12-05 unanimity was reported without signatures
  - verify the hashes listed in the audit trail

---

## Audit trail

Hashes are recorded as supplied and were **not recomputed** in this synthesis. The original expert outputs are kept unchanged in the run data. All slots share case_sha256 `3450df3016d80424cf0d24cde73337c045a190a56d8ba4e89af28ad10e18663e`.

| Slot | Role | Agent / version | Status | packet_sha256 | output_sha256 | Lineage note |
|---|---|---|---|---|---|---|
| E1 | Technology Creation | Team Emerging Technology Creation Agent / 0.1.1-team | valid | 467ce109…4e84b01 | f1b6746a…b9c52a2 | Renamed from the "Disruption Agent" (0.1.0-team) on 2026-12-05; rules said to be unchanged. Unanimity reported, not signed. |
| E2 | Innovation classification | Team Innovation Classification Agent, SubAgent 2 / 1.1-team-synthesis (package 1.1-package.4) | valid | 4b81c00a…d1164c | b9405894…a8ed3e | Team acceptance confirmed by one member on 2026-10-07; no separate vote or signatures. Unanimity reported 2026-12-05. |
| E3 | Promethean significance | Team Promethean Technology Classification Agent / 1.0-team-candidate | valid | d581200d…a3320f | 9d1604ea…b062bb3 | Team-approved 2026-12-05; version label keeps "candidate". |
| E4 | Diffusion | Team-Approved Diffusion Agent / 1.0-team-approved | valid | a223ffb8…924b30 | 9696bca8…4b9d9b | Original instructions keep an earlier "proposed" header. Unanimity reported, not signed. |
| E5 | Adoption action | Team Emerging Technology Adoption Agent / 1.0-final-2026-11-04 | valid | 9d69c793…d61ee43fc | 1017c475…f49f61 | Final team package. Unanimity reported, not signed. |
| E6 | Organizational readiness | Team SubAgent 6, Organizational Adoption / 1.0.0 | valid | 9c1047c2…9a9312 | 9452d49d…ec6 | Lab 8 consolidation; unanimity confirmed by one member on 2026-11-11 and reported again 2026-12-05. |
| E7 | Technology landscape | Team Emerging Technology Landscape Agent / team-1.1 | valid | 7f3b9e8b…ec68 | 93d13203…545 | Team-approved by all four members (2026-12-05). |

**Source pointers.** The `panel[Ex].response.<field>` paths point to fields in each expert's output in the run data.

- Decision basis:
  - E5: `recommendation_management_implication`, `contrary_evidence_or_limitations` (advocate, objection, resolution)
  - E6: `organization_specific_finding` (phase verdicts), `recommendation_management_implication` (P0/P1)
  - E3: `recommendation_management_implication`
  - E7: `recommendation_management_implication`, `change_monitoring_triggers`
- Classifications:
  - E1: `application_finding`, `abstention_or_more_information_needed`
  - E2: `general_et_finding`, `application_finding`, `organization_specific_finding`
  - E3: `general_et_finding` (Steps 1-6)
- Diffusion abstentions: E4 `abstention_or_more_information_needed`
- Evidence register: `intake.additional_context` (S1, S2, S3, with limits and reviewed_on 2026-08-22)
- Organizational assumptions: `intake.capabilities_constraints`, `intake.adoption_posture`, `intake.risk_consequence_context`, `intake.time_horizon`

---

# CTO Outline (four slides)

### Slide 1: Decision
- **Recommendation: EXPERIMENT.** A capped, isolated offline PoC of an on-premises open-weight SLM on closed routine property claim files.
- Conditional approval in principle only. **The start is blocked** until sponsor, budget, permission, data boundary and evaluation controls are evidenced.
- **Live adjuster use is not recommended and is blocked.** There is no measured performance against a baseline, no approved controls, no owner and no fallback.
- If the gates are not met, the outcome is DEFER, with monitoring and synthetic preparation only.
- Advisory only. It approves no spend, deployment or policy change. The CCO decides.

*Notes:* Brief sections 1, 9 and 11. E5 `recommendation_management_implication`. E6 `recommendation_management_implication` (phase verdicts). E3 and E7 `recommendation_management_implication`. Intake `management_question`, `time_horizon`.

### Slide 2: What the technology is (E1–E3)
- **E1 Technology Creation:** a sustaining efficiency tool, not a business-model disruption. Severity and timing are unclassified.
- **E2 Innovation:** the SLM family is incremental compared with LLMs and has commercial entry (vendor-reported). For claims summarization, the innovation gate is **not established**, because there is no system and no results.
- **E3 Significance:** qualified incremental with substantial constraint reduction (data locality, hardware cost). Breakthrough is not established; Promethean is not supported. Supports a gated offline evaluation.
- **Evidence limits:** three vendor pages, captured 2026-08-22. The only benchmark is Phi-4 on math (off-scope). Memory figures exclude KV cache. There is no faithfulness data.

*Notes:* E1 `application_finding`, `confidence_and_uncertainty`. E2 `general_et_finding`, `application_finding`, `abstention_or_more_information_needed`. E3 `general_et_finding` (Steps 1-6), `application_finding`. S1 (pages 1-7 of 19), S2 (2024-12-12 / 2025-01-08), S3 (2026-07-08). Claim labels C1-C8 in brief section 4.

### Slide 3: Market, action and readiness (E4–E7)
- **E4 Diffusion:** only access-level availability is shown. Peer position is unknown, and no adopter category is assigned. There is no urgency and no evidence that waiting is safe. E4 does not select an action.
- **E5 Adoption:** PROOF_OF_CONCEPT with six prerequisites and non-generative comparators. Live use is deferred. There is no automatic graduation.
- **E6 Readiness:** offline PoC is conditional, **not ready now** (no GPU compute, data boundary unverified). Live pilot: remediate first. Sustained operation: insufficient information.
- **E7 Landscape:** SLMs are available for self-hosting but unproven for regulated summarization. Supports an offline evaluation in Q1-Q2 2027. S3 evidence expires 2027-02-22.
- **Conflict resolved:** "approve" (E3, E5, E7) and "not ready" (E6) are sequenced. Approval in principle now; start only after the P0 artifacts exist.

*Notes:* E4 `organization_specific_finding`, `abstention_or_more_information_needed`. E5 `recommendation_management_implication`, `contrary_evidence_or_limitations`. E6 `organization_specific_finding`, `recommendation_management_implication` (P0-1 to P0-5). E7 `general_et_finding`, `value_opportunity_implication` (scenarios), `change_monitoring_triggers`. Brief section 6 conflict table.

### Slide 4: Trial gates, fallback and supporting workstreams
- **Start gates:**
  1. signed CCO charter and named owners
  2. approved budget and a costed compute path within the cap
  3. written privacy/compliance data-use permission and counsel's licence review
  4. CISO-approved isolated environment with no egress
  5. model-risk-approved protocol with baseline, comparators, seeded errors, thresholds set beforehand, and protected reviewer hours
- **Proposed checkpoints:** controls by 2027-01-31; landscape refresh by 2027-02-22; monthly spend and error reviews; PoC report by end of Q2 2027 / 2027-07-31; full reassessment by 2027-12-31.
- **Stop:**
  - any data egress or live use of outputs
  - spend projected above the cap
  - loss of owner or contractor
  - high-severity fabrication above the limit
- **Fallback:** manual reading continues. Delete outputs and decommission hardware. If the gates are never met, DEFER and keep monitoring.
- **Live-use gates** (a separate decision later): measured error and net-time results against the baseline, reviewer catch rate, traceability and audit trail, compliance memo, live owner, enforced decision boundary, fallback.
- **Supporting workstreams (separate from the decision):**
  - reading-time baseline
  - synthetic preparation
  - regulatory watch
  - model and benchmark refresh
  - contractor knowledge transfer
- The case names no distinct related technology workstream.

*Notes:* Brief sections 7-10. E5 `change_monitoring_triggers`, `risk_governance_implication`. E6 `change_monitoring_triggers`, `risk_governance_implication`. E3 `change_monitoring_triggers`. E7 `change_monitoring_triggers` (Priority 1-2, evidence refresh). All thresholds and dates are proposed. None is evidence-derived.
