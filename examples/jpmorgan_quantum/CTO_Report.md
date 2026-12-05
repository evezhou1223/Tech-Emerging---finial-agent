# Quantum Computing at JPMorgan Chase

Group 5 · CTO decision brief · Evidence cutoff December 2, 2026

## Decision requested

**Conditionally authorize a 90-day offline proof of concept for constrained portfolio optimization.** Use synthetic inputs in an approved environment. Keep investment decisions on the classical workflow. The evidence supports research access and the relevance of this use case. End-to-end advantage, bank-specific control approval, and production readiness remain unverified. CTO disposition is pending.

In parallel, the CISO should advance the cryptography inventory, dependency mapping, compatibility testing and migration planning. Post-quantum cryptography uses conventional infrastructure. NIST transition guidance is a planning input. Verify the bank’s applicable obligations through its governance process. [S7–S8]

## Three levels of readiness

| Level | Finding |
|---|---|
| Quantum computing generally | Working processors support experiments. Below-threshold quantum memory and certified randomness demonstrate specific capabilities. Useful performance depends on the workload. [S1–S2] |
| Constrained portfolio optimization | Hardware prototypes justify a matched test. One hardware study uses a randomized comparator. An independent preprint found strong classical performance on its own instance family. A bank-scale advantage remains open. [S4–S5, S9] |
| JPMorgan Chase | The OQC/AMD collaboration and earlier bank-affiliated studies establish a credible research context. Verify actual platform access, local controls and capacity. [S3, S9] |

## Seven specialist answers

| Question | Answer |
|---|---|
| **1. What could disrupt value creation or capture?** | A repeatable advantage on hard constraints could change analytics economics. A hybrid aid inside the classical process is the stronger current operating interpretation. Withhold severity and timing because the economic outcome lacks evidence. [S2–S5] |
| **2. Is it invention, innovation or commercialization?** | Working processors support invention and initial commercialization of research access. Portfolio construction has reached prototype evaluation. The packet lacks sustained enterprise-service measurements for the focal bank. [S2–S5, S9] |
| **3. Is it incremental, breakthrough or potentially Promethean?** | Below-threshold quantum memory is a bounded technical breakthrough. Evidence of functioning cross-tier barrier dissolution and durable dependence remains insufficient for a Potentially Promethean finding. [S1–S2, S4–S5] |
| **4. How far has it diffused?** | Research activity is visible. A matched peer production rate and Rogers category remain unestablished. Trialability and publications encourage research. Integration complexity and unmeasured compatibility and relative advantage limit conclusions about production. [S2–S5] |
| **5. What adoption posture is justified?** | Choose a conditional offline proof of concept. Continued classical optimization plus monitoring is the strongest alternative if the pilot lacks approved controls or shows no material advantage. [S3–S5] |
| **6. Can the bank absorb and sustain it?** | Public research capability supports exploration. Verify sandbox authorization, budget, accountable sponsorship, vendor controls, data segregation, reviewer capacity and pause authority. Live use would need separate validation and operating ownership. [S3, S9] |
| **7. Which developments should change the decision?** | Watch independently reproduced workload gains and delivered, accessible hardware. IBM targets Starling for 2029. Over 12–24 months, favorable evidence can open shadow-testing review, uneven evidence supports continued research, and stalled access or reproducibility favors monitoring. [S1, S3–S6] |

## Decision gates

1. **Before kickoff.** Applied Research and the portfolio quant sponsor agree on a capped budget, synthetic-only scope, scope-specific controls and stop authority. Preregister objective, constraints, test instances, baselines and minimum meaningful improvement. Technology Risk, Security and Model Risk confirm required reviews before work begins. Unmet gates hold kickoff.
2. **Benchmark.** Compare the hybrid method against tuned classical optimization, including mixed-integer quadratic programming where appropriate and a strong domain heuristic. Match constraints, objective and quality or runtime budgets. Record feasibility and quality across repeated runs. Count data preparation, encoding, queueing, classical computation, retries, verification and review in end-to-end time and cost. Stop on a control breach or budget ceiling.
3. **Day 90.** Model Risk reviews reproducibility. The CTO records a disposition. A material replicated gain at matched acceptance quality and compliant cost and controls can justify a separately approved shadow trial. A failed gate or immaterial gain returns the work to classical processing and monitoring.
4. **Quarterly.** Applied Research reviews reproduced benchmark results. Technology Risk and Vendor Risk confirm delivered requirements and access. Reconfirm roadmap and access assumptions at kickoff and by March 2, 2027 for continued reliance.

## Evidence and disagreement

The hardware experiment using a randomized comparator and the independent classical benchmark measured different configurations. The first supports feasibility. The second raises the bar for comparison. The local case needs an end-to-end test against a strong classical baseline. Vendor plans and announced platform access can inform the test but do not establish actual availability or contracting approval.

The uploaded Lab 3 Disruption analysis provisionally fills the Creation slot. The readiness slot applies Zonghan Yang’s individual candidate pending a team-approved version. The [source register](records/evidence.json) contains original links, dates, claim scope and limits. The [specialist inventory](records/specialists.json) preserves versions and status.
