# Final MoE Agent and GitHub

**Group 5 · Component B — Final MoE Agent and GitHub Codebase (Team)**  
MASY1-GC 1800 Emerging Technologies

| Team member | GitHub |
|---|---|
| Zijin Su | [@zs3243-tech](https://github.com/zs3243-tech) |
| Wenjie Zhang | [@wz3088-cmyk](https://github.com/wz3088-cmyk) |
| Yurui Zhou | [@evezhou1223](https://github.com/evezhou1223) (repository owner) |
| Zonghan Yang | [@HansonY02](https://github.com/HansonY02) |

## System purpose

An application-level Mixture-of-Experts (MoE) decision-support tool for emerging-technology decisions. A manager or analyst describes one technology, one intended application and one organization. Seven bounded specialist agents each answer one analytical question about that case, and a synthesis step turns their answers into one bounded, evidence-labelled management recommendation (adopt, experiment, monitor, defer, reject or request more evidence) that a human then accepts, modifies or rejects.

It is not a model-internal MoE neural network. Its value comes from bounded expertise, one common intake, explicit evidence, hash-checked orchestration, visible conflict and abstention, and human authority.

## Frozen version

| Item | Value |
|---|---|
| System version | **group5-moe-v1.0** |
| System manifest | `SYSTEM_MANIFEST_SHA256.txt`: SHA-256 of every file that defines behaviour (orchestrator, synthesis policy, frozen core, tools, seven specialists, specialist inventory). Manifest digest `20100b96061a`. |
| Frozen core check | `python tools/check_frozen_core.py` → `FROZEN CORE INTACT` |
| Branch | `main` |

Later commits may add run outputs and documentation only; the test `test_system_manifest_matches` fails if any behaviour-defining file changes, so every report produced with `group5-moe-v1.0` is traceable to the same system. Each run directory also records the SHA-256 of every packet and of the case in `dispatch.json`. Cite the version, the commit hash of `main` at run time, and the run date in every output report.

## Architecture

```
            cases/<case>.json  (common intake, validated against core/input_schema.json)
                          │
              orchestrate.py prepare
     ┌────────────────────┴──────────────────────────────────────┐
     │ 1. check frozen core + specialist pins (SHA-256)          │
     │ 2. reject unfilled REPLACE fields                         │
     │ 3. build one packet per slot = common instructions        │
     │    + pinned specialist instructions + same case + schema  │
     │ 4. write dispatch.json (case + packet hashes)             │
     └────────────────────┬──────────────────────────────────────┘
       ┌───────┬───────┬──┴────┬───────┬───────┬───────┐
       E1      E2      E3      E4      E5      E6      E7      ← each answered independently
   Creation Innov.  Prometh. Diffus. Adoption Readin. Landscape    (separate chats, or one
       └───────┴───────┴───┬───┴───────┴───────┴───────┘         combined_prompt.txt session)
                 outputs/E#.json (JSON per core/output_schema.json)
                           │
               orchestrate.py collect
     ┌─────────────────────┴─────────────────────────────────────┐
     │ re-verify case + packet hashes; schema-validate each      │
     │ answer; check stated identity = pinned metadata;          │
     │ mark each slot valid / invalid / unavailable (panel.json) │
     └─────────────────────┬─────────────────────────────────────┘
          synthesis_prompt.txt  (synthesis.md policy + intake + panel)
                           │
                management brief + 4-slide CTO outline
                           │
              ▶ HUMAN REVIEW POINT: decision owner accepts / modifies /
                rejects / requests more evidence (the system never approves)
```

| Stage | Component | Behaviour |
|---|---|---|
| Intake | `core/input_schema.json`, `cases/case_template.json` | Eleven required context fields; unfilled `REPLACE` values block dispatch. |
| Routing / sequencing | `orchestrate.py prepare` | All seven slots receive the identical case; order E1→E7; no slot sees another slot's answer before synthesis. |
| Shared context | `core/common_instructions.md` | Three-level discipline: ET generally → ET for the application → ET for the application in this organization. Context may not rewrite general evidence. |
| Structured outputs | `core/output_schema.json`, `tools/validate_response.py` | 13 required fields, including evidence objects, contrary evidence, confidence, monitoring triggers and abstention. |
| Validation and logging | `orchestrate.py collect`, `dispatch.json`, `panel.json` | Hash checks, schema validation, identity check, per-slot status and reason. |
| Conflict and abstention | `synthesis.md` | Same-scope disagreements named with what would resolve them; unavailable, invalid or abstaining slots reported, never averaged away; missing decision-critical evidence blocks the affected action. |
| Synthesis | `synthesis.md` | Exactly one primary action; claims labelled observed result / reported action / vendor target / assumption / inference / unresolved. |
| Human authority | `synthesis.md` | Output ends with *pending human disposition*; it never approves deployment, spending or policy. |
| Fallback | `orchestrate.py`, `synthesis.md` | Invalid or missing slot is recorded; retry once on the same packet (first attempt preserved); if still missing, synthesis proceeds with the gap reported and affected actions blocked. |

## The seven specialists

| Slot | Bounded question | Folder | Version | Source package | Approval status (as recorded) |
|---|---|---|---|---|---|
| E1 | Technology Creation: how the technology could create or alter value creation or value capture | `agents/creation_agent` | 0.1.1-team | Lab 3 team package (MASY1800 scaffold v1.0) | Team-approved (confirmed 2026-12-05); renamed from "Disruption Agent" on 2026-12-05, rules unchanged |
| E2 | Invention, innovation or commercialization; incremental vs breakthrough | `agents/innovation_classification_agent` | 1.1-team-synthesis | Team_Lab4_Innovation_Classification | Team-approved (2026-10-07) |
| E3 | Promethean significance | `agents/team_promethean_agent` | 1.0-team-candidate | Team_Case5_Promethean_Classification | Team-approved (confirmed 2026-12-05); version label kept as originally pinned |
| E4 | Diffusion | `agents/diffusion_agent` | 1.0-team-approved | Team_Diffusion_Agent_Lab6_FINAL | Team-approved |
| E5 | Adoption action / posture | `agents/team_adoption_agent` | 1.0-final-2026-11-04 | Team_Lab7_SubAgent5_Adoption_Final | Team-approved final package (confirmed 2026-12-05) |
| E6 | Organizational adoption / readiness: can this organization absorb, govern and sustain the application, and what must change first | `agents/organizational_adoption_agent` | 1.0.0 | Team_SubAgent6_Organizational_Adoption_v1.0.0 (Team Lab 8) | Team-approved; unanimous approval confirmed 2026-11-11 |
| E7 | Technology landscape and change monitoring | `agents/team_landscape_agent` | team-1.1 | Team_Lab9_Landscape | Team-approved (confirmed 2026-12-05) |

Each folder holds `specialist_instructions.md` and `agent_metadata.json`, pinned by SHA-256 in `records/specialists.json`. The Agent Records `records/E1_source_record.md` … `E7_source_record.md` document bounded responsibility, candidate comparison, individual contribution lineage, tests and revisions.

## Repository layout

```
orchestrate.py              integration layer: prepare / collect
synthesis.md                synthesis, conflict and human-authority policy
core/                       FROZEN common instructions + input/output contracts
tools/                      FROZEN helpers: build_prompt, validate_response, check_frozen_core, new_agent
FROZEN_CORE_SHA256.txt      frozen-core hashes
SYSTEM_MANIFEST_SHA256.txt  system version group5-moe-v1.0
agents/                     seven pinned specialists
records/                    specialist inventory + seven Agent Records
cases/                      blank intake template + sample case
runs/quantum_computing/     complete sample run (inputs, outputs, synthesis, CTO report)
runs/component_c/           Component C runs of the same frozen version (one folder per technology)
templates/                  evidence-register and CTO-report templates
tests/                      automated tests
test_evidence/              saved specialist test cases, prompts and responses (context contrast)
.github/workflows/tests.yml CI: frozen-core check + tests on every push
```

## Requirements

Python 3.10+ and `jsonschema` (`requirements.txt`). No API key, network access or paid service is needed to run the orchestrator; specialist answers come from a chat model the operator uses.

```bash
python -m pip install -r requirements.txt
python tools/check_frozen_core.py               # FROZEN CORE INTACT
```

## Run the agent on a case

```bash
cp cases/case_template.json cases/my_case.json  # fill every REPLACE field
python orchestrate.py prepare cases/my_case.json runs/my_case
```

This writes `runs/my_case/packets/E1.txt` … `E7.txt`, `dispatch.json` and `combined_prompt.txt`.

1. **Independent mode (recommended):** submit each `packets/E#.txt` in a separate chat. Save each JSON answer as `runs/my_case/outputs/E#.json`. Keep the first failed attempt elsewhere in the run directory before retrying once on the same packet.
   **Single-session mode:** submit `combined_prompt.txt` once; it returns seven labelled assessments plus the synthesis. Slots then share model context; say so in the report.
2. Optional single check: `python tools/validate_response.py runs/my_case/outputs/E1.json`
3. `python orchestrate.py collect runs/my_case` → `panel.json` and `synthesis_prompt.txt`.
4. Submit `synthesis_prompt.txt` and save the answer as `runs/my_case/synthesis_output.md`.
5. Human review: the decision owner records accept / modify / reject / request more evidence. Format the management report from `templates/CTO_Report_template.md`, citing sources from the evidence register (`templates/evidence_register_template.json`). Mark any substantive human correction as such.

A changed intake needs a new run directory; `prepare` refuses to overwrite a run with a different case.

**Reproducing a demonstration:** re-running `prepare` on the same case file with the same system version produces byte-identical packets (check against the run's `dispatch.json`). Model answers are not deterministic; the saved `outputs/`, `panel.json` and synthesis output are the frozen evidence for a run.

## Sample run: quantum computing

`runs/quantum_computing/` is a complete run of the frozen system on `cases/quantum_computing_specialty_chemicals.json`: a hypothetical specialty chemicals manufacturer deciding whether to fund a capped exploratory evaluation of quantum computing for catalyst simulation. Evidence is limited to three vendor explainer pages (IBM, Microsoft, Google; captured 2026-08-22) listed in `evidence_register.json`.

| File | Content |
|---|---|
| `intake.json`, `packets/`, `dispatch.json` | Case and the seven hashed specialist packets |
| `outputs/E1.json` … `E7.json` | Seven specialist answers (all valid) |
| `panel.json`, `synthesis_prompt.txt` | Collector result and synthesis input |
| `synthesis_output.md` | Management synthesis and four-slide outline |
| `CTO_Report.md` | Formatted management report |
| `RUN_INFO.md` | Model, mode, date and version used |

Result: all seven slots valid; primary action **experiment as a capped, staged, offline proof of concept**, which cannot start until mandate, accepted lead, data boundary, evaluation protocol and a competence check are evidenced; monitor-only is the strongest alternative and the fallback. This run used independent mode: each specialist and the synthesis ran in a separate fresh Claude Opus 5.5 session that saw only its own packet (see `RUN_INFO.md`). An earlier single-session attempt is kept in `superseded_single_session/`.

## Component C runs

Component C reports are produced by this same frozen version (`group5-moe-v1.0`, manifest digest `20100b96061a`), in independent mode, one run directory per technology under `runs/component_c/`. Each has the same files as the sample run above.

| Technology | Case | Run | Result |
|---|---|---|---|
| Quantum computing | `cases/quantum_computing_jpmorgan.json` (instructor context: JPMorgan Chase CTO; includes the class questions what quantum computing is, what it does for business, and its applications) | `runs/component_c/quantum_jpmorgan/` | All seven valid. **Experiment**: a 90-day offline proof of concept on synthetic inputs (portfolio optimization benchmark), gated on charter, platform access, InfoSec / vendor / technology-risk approvals, budget ceiling and model-risk protocol; not ready for production. Post-quantum cryptography treated as a separate track. |

### System test: small language models

`runs/tests/slm_claims_summaries/` is a system test (not a Component C report) on `cases/tests/slm_claims_summaries_test.json`: a hypothetical regional insurer considering an on-premises small language model to draft claim-file summaries, with evidence limited to three vendor pages (IBM, Microsoft Phi-4, Google Gemma 4). Independent mode, all seven valid; result: a capped offline proof of concept whose start is blocked until five commencement controls are evidenced, with live use blocked. `RUN_INFO.md` lists expected versus actual behaviour.

The JPMorgan context is used only in this case file and run; the specialists, core and orchestrator stay case-neutral.

## Tests

```bash
python -m unittest discover -s tests -v
```

| Test | Establishes |
|---|---|
| `test_frozen_core_intact` | Frozen core is byte-identical to the scaffold |
| `test_specialist_pins_match` | All seven specialist prompts and metadata match their pins |
| `test_system_manifest_matches` | Behaviour-defining files match version group5-moe-v1.0 |
| `test_template_is_rejected_until_filled` | Unfilled intake is refused before dispatch |
| `test_prepare_and_collect_generic_case` | Seven packets built; missing outputs → *unavailable*; malformed output → *invalid*, not fatal |
| `test_changed_intake_needs_new_run_dir` | A run cannot silently switch cases |
| `test_context_changes_only_case_section` | Context contrast: same technology, two organizations; specialist instructions identical, only case context differs |
| `test_saved_specialist_responses_validate` | Saved specialist test responses meet the output contract |
| `test_quantum_run_reproduces` | The saved sample run's packets rebuild byte-for-byte and its seven outputs collect as valid |
| `test_component_c_quantum_jpmorgan_reproduces` | Same check for the Component C quantum run |
| `test_slm_system_test_reproduces` | Same check for the SLM system test run |
| `test_all_seven_valid_end_to_end` | Full seven-slot panel collects as valid; an answer claiming the wrong specialist identity is rejected |

### Saved specialist test evidence (context contrast)

`test_evidence/E6_organizational_adoption/` holds the Team Lab 8 tests of the Organizational Adoption specialist: one primary case and four controlled contrasts that hold the technology, application and evidence fixed and change one organizational fact at a time (approved offline owner; owner withdrawn; ownership unspecified; effectiveness evidence withheld). The saved responses keep the general and application findings identical while the readiness verdict moves between *remediate*, *ready within the offline scope* and *insufficient information*. Its packets are reproduced byte-for-byte by `tools/build_prompt.py`. The candidate comparison, readiness framework, intake fields, test record and approval record are in `records/E6_team_records/`.

`test_evidence/E1_technology_creation/` holds the Lab 3 test run of the Technology Creation specialist (run before the 2026-12-05 rename, so the saved responses carry the original name "Team Emerging Technology Disruption Agent", v0.1.0-team): the same generative-AI translation application evaluated for two hypothetical organizations (Case A, a translation-services firm whose core service is exposed; Case B, a manufacturer using translation as an internal support function). It contains both intake files, the first-run and final prompt packets, and both JSON responses (each passes `tools/validate_response.py`). The responses show context sensitivity: Case A keeps a value-capture erosion question open and asks for client-demand evidence; Case B treats the application mainly as sustaining an internal capability and withholds disruption categories.

These tests check the orchestration contract with synthetic placeholder answers. They do not judge the quality of model answers; that is shown by saved runs and reviewed by humans.

## Known limitations and unresolved issues

- **Approval provenance.** All seven specialists are team-approved; the team reconfirmed unanimous approval on 2026-12-05. E3 and E7 approval is recorded from that confirmation rather than from signed records in their original packages, and E3 keeps its original version label `1.0-team-candidate`. E1 was renamed from "Disruption" to "Creation" on 2026-12-05; its analytical rules and specialty description still use disruption-mechanism criteria.
- **Manual model step.** The orchestrator does not call a model. The operator must paste each packet into the correct chat and save the answer under the correct slot; the identity check catches mislabelled files only when the model states the pinned identity.
- **Strict identity check.** `collect` requires each answer's `agent` object to equal the pinned metadata exactly. E2's metadata has 12 fields, including long contribution statements, so an E2 answer that abbreviates any of them is marked *invalid*. Retry once on the same packet and ask the model to copy the AGENT METADATA block verbatim; the team chose to keep the strict check.
- **Shared-context mode.** `combined_prompt.txt` is convenient but lets slots influence each other; independent mode is the reference workflow.
- **Evidence is not verified by code.** Schema validation checks structure, not truth. Cited sources must be checked by a human against dated originals.
- **Non-deterministic answers.** Re-running the same packets can give different answers; reproducibility is of inputs and process, with saved outputs as the record.
- **No autonomous authority.** Any recommendation is decision support; deployment, spending and policy decisions stay with the human owner.

## Provenance and contribution

The frozen core is byte-identical to the supplied MASY1800 scaffold. The seven specialist instructions and metadata are unchanged from the team packages listed above; contribution lineage for each specialist is recorded in its Agent Record. `synthesis.md` had two topic-specific sentences generalized so the same system can be applied to every case. Material AI assistance: Claude was used to restore, reorganize, test and document this repository.
