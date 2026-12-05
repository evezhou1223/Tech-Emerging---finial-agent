# Quantum Computing at JPMorgan Chase: Status and Availability for Adoption

Group 5 · Component C technology report · Prepared for the CTO, JPMorgan Chase Bank, N.A.  
System version group5-moe-v1.0 (manifest `20100b96061a`) · Run date 2026-12-05 · Independent mode · Evidence reviewed to 2026-12-02 (S1–S9); vendor explainers captured 2026-08-22 (S10–S12)

*Formatted from the system's `synthesis_output.md`. Wording was shortened and arranged; no finding was changed and no human override was made.*

## Executive summary

**Can the bank adopt quantum computing, and is it ready?** Not for production or investment-decision use. Quantum computing is research-stage for business optimization, and no source shows a quantum or hybrid method beating the best classical solvers on a business workload at matched quality, runtime and cost.

**Recommended action (advisory): experiment.** The CTO may authorize a capped 90-day offline proof of concept of hybrid quantum-classical constrained portfolio optimization, using synthetic inputs only, with no trading and classical production retained. **It cannot start yet:** approval, budget, platform access, data boundary, owner and an evaluation protocol are unconfirmed and are hard gates. The value is information: a bank-specific, matched-comparator answer, where a null result is still useful. Post-quantum cryptography is a separate security workstream. **Decision pending the CTO.**

## Case context (system input)

| Field | Input |
|---|---|
| Technology | Gate-based quantum computing and hybrid quantum-classical workflows |
| Application | Offline constrained portfolio construction benchmark on synthetic inputs; no execution or influence on live decisions |
| Organization / sector | JPMorgan Chase Bank, N.A.; large regulated financial institution |
| Adoption posture | Proposed controlled research while retaining classical production |
| Capabilities / constraints | Public research relationships and prior demonstrations; local budget, data approvals, platform access, capacity and approval status unknown |
| Risk context | Model error, reproducibility, vendor exposure, confidential data, operational risk; synthetic inputs only, no trading |
| Management question | Can the bank adopt quantum computing and for what purpose; is it ready; should the CTO authorize a bounded offline evaluation; also what quantum computing is, what it can do for business, and its main applications |
| Time horizon | Cutoff 2026-12-05; proposed 90-day evaluation; signals over 12–24 months |

Context source: instructor-provided final-project context (Team Assignment, quantum computing for the JPMorgan Chase CTO).

## What quantum computing is, what it can do for business, and its applications

- **What it is [vendor claims].** Computers that use quantum physics for computational abilities classical machines lack; their states are exponentially hard to simulate classically (40 two-state locations ≈ 2^40 numbers, over 130 GB). Qubits are built several ways (trapped-ion, superconducting, topological), some near absolute zero, and hardware is reachable by cloud. Classical computers remain best for most tasks; practical use is hybrid. [S10–S12]
- **What it can do today (delivered).** Below-threshold error-corrected memory on Google's Willow (peer-reviewed, 2024) and certified randomness on a 56-qubit trapped-ion machine (peer-reviewed, 2025). Both are task-specific; neither is a business workload. [S1, S2]
- **Applications vendors describe [vendor claims].** Simulation in chemistry, materials and pharmaceuticals; finding structure in data; factoring (with implications for RSA/ECC), search and linear systems; Google is exploring fertilization, batteries and drug discovery. For a bank, the relevant research uses are optimization and simulation; cryptographic risk sits in the PQC program. [S10–S12]
- **Targets, not results.** IBM targets 200 logical qubits by 2029 and 2,000 by 2033, and expected first quantum advantages by late 2026; whether that happened is unresolved at the cutoff. A USD 1.3 trillion market estimate is unsourced and was not used. [S6, S10]

## Three levels of readiness

| Level | Finding |
|---|---|
| Quantum computing generally | Real but task-specific progress (peer-reviewed); fault-tolerant scale is a roadmap target; access and experimentation stage, not production. [S1, S2, S6, S10] |
| Constrained portfolio optimization | Research-prototype invention; usefulness against the best classical baseline not established. An independent benchmark found classical MIP and a bespoke heuristic beat the examined quantum approaches at fixed runtime; a hardware study used randomized baselines on subproblems far smaller than its 250-asset universe. [S4, S5] |
| JPMorgan Chase | Group-level research capability (2021 bank-affiliated study; OQC/AMD collaboration announced 2026-06-03, platform expected operational within 12 months, status unconfirmed). Conditional and not ready now for this entity: approval, budget, data approvals, platform access and owner unknown. [S3, S9] |

## Seven specialist findings

| Specialist | Finding |
|---|---|
| **1. Technology Creation (E1)** | No current disruption mechanism for portfolio optimization; at most a sustaining solver component. Long-run mechanism only as a conditional hypothesis. Abstains on severity and timing; no matrix cell. |
| **2. Innovation Classification (E2)** | Generally: science gate met; invention met for components; innovation only task-specific. Application: research-prototype invention, innovation unestablished. Bank: incremental significance. |
| **3. Promethean Significance (E3)** | Qualified breakthrough in constrained scientific tasks; Potentially Promethean a hypothesis only. Application significance undetermined, leaning against advantage. |
| **4. Diffusion (E4)** | Access and experimentation stage; no production use at any financial institution in the evidence. Peer prevalence unknown, not zero; no evidence-based competitive urgency. Abstains on adopter category. |
| **5. Adoption (E5)** | PROOF_OF_CONCEPT: 90-day offline synthetic benchmark, gated on written sign-offs. Comparators: tuned MIP, a bespoke heuristic and the bank's production optimizer. Day-90 options: close, continue offline, or validate again offline; no live use. |
| **6. Organizational Readiness (E6)** | CONDITIONAL BOUNDED OFFLINE EXPERIMENT, not ready now. Most constraining gap: no evidenced local approval, funding or platform access. Six P0 conditions. Missing evidence, not evidenced weakness. |
| **7. Technology Landscape (E7)** | Research-stage, not production-ready (high confidence). Supports a conditional 90-day offline evaluation. Evidence most consistent with an "uneven progress" scenario (inference, not a probability). Abstains on ROI and timing. |

All seven specialists returned valid outputs. **Disagreement preserved:** E6 requires a signed charter before even synthetic preparation; E5 allows internal design and baseline work before approval. The system adopted the charter-first reading. E2 and E3 differ only in wording on the general "breakthrough" label.

## Value and risk

- **Value:** learning value only; existing research relationships may lower the cost of learning but do not shorten hardware maturity. ROI cannot be estimated.
- **Risk:** model error, irreproducibility, vendor exposure, leakage of confidential data or problem formulations to an external provider, and over-reading vendor claims. Regulatory permissibility of third-party quantum cloud use is referred to counsel.

## Gates, checkpoints, stop and fallback (all proposed)

1. **Before any external quantum run:** signed charter with stop authority and a ban on live use; confirmed platform access and terms; InfoSec, Vendor Risk and Technology Risk approvals; written synthetic-only data boundary with pre-submission check; budget ceiling set by the CTO; protocol pre-registered and reviewed by Model Risk (matched instances, runtime and full cost; comparators MIP, heuristic and production optimizer; reproducibility logging); named owner and backup.
2. **Mid-point (about day 45):** Applied Research and Model Risk; continue or pause.
3. **Day 90:** Model Risk and the portfolio quant sponsor; close, continue offline research, or a second offline validation. No live use.
4. **Monitoring:** quarterly roadmap and benchmark refresh from 2027-03-05; verify IBM's late-2026 expectation by 2027-03; check the OQC platform against its expected date (about 2027-06-03) without moving the date forward; 12-month review 2027-12-05; 24-month reassessment 2028-12-05.
5. **Stop immediately** if real or confidential data appears, a production or trading connection is found, an unapproved provider is used, the budget is reached, results cannot be reproduced, or anyone attempts live use. **Fallback:** end the workstream and delete external artifacts; classical production is unaffected; inconclusive results do not scale.

**Later use would require** a reproduced, Model-Risk-validated, cost-normalized advantage over the best classical methods at bank-relevant sizes, attributable to the quantum step and independently corroborated, plus delivered hardware, approved data and vendor terms, and a separate governance decision.

## Confidence and what would change the conclusion

High confidence that the technology is not ready for production portfolio construction. Low confidence on timing of any advantage. The conclusion would change with independent, reproduced evidence of advantage on a matched benchmark (S4-style), delivery of vendor roadmap milestones, confirmed platform access for the bank entity, or a local benchmark result.

## Sources

S1 Google Quantum AI et al., below-threshold error correction (2024-12-09). S2 Liu et al., certified randomness (2025-03-26). S3 OQC, JPMorganChase and AMD collaboration (2026-06-03). S4 Stopfer & Wagner, quantum portfolio optimization benchmark (2025-09-22). S5 Gomez Cadavid et al., large-scale portfolio optimization on trapped ions (2026-02-27). S6 IBM quantum roadmap (updated 2026-03). S7 NIST FIPS 203–205 announcement (2024-08-13). S8 NIST IR 8547 (2026-10-27). S9 Yalovetzky et al., NISQ-HHL (2021-10-29). S10 IBM Think, What is quantum computing (updated 2026-04-02). S11 Microsoft Learn, What is quantum computing (undated; partial capture). S12 Google Quantum AI, What is quantum computing (undated). Full links, claims and limits: `evidence_register.json`.
