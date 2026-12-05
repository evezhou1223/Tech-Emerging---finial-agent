# Group 5 Quantum Computing Mixture of Experts

MASY1-GC 1800 · December 2, 2026  
Zijin Su, Wenjie Zhang, Yurui Zhou, Zonghan Yang

Start with [CTO_Report.md](CTO_Report.md) and the [four-slide CTO briefing](https://chatgpt.com/space/page_2044d62c14f08191a6c3852ad03748e3). The photo’s governing question and professional charge specify quantum computing and JPMorgan Chase. The seven expert assessments are in run/outputs. The panel binds them to the case and prompts using SHA-256 hashes. The evidence register identifies each dated original source and its limits.

## Run the agent

For one ChatGPT session, submit run/combined_prompt.txt. It contains the shared intake, seven pinned specialist prompts, original response schema, and synthesis policy. The model returns seven labeled assessments and one synthesis in a shared context.

For independent invocations, install the requirements and build packets from the extracted package folder:

    python -m pip install -r requirements.txt
    python orchestrate.py prepare cases/jpmorgan_quantum.json new_run

Submit new_run/packets/E1.txt through E7.txt in separate chats. Save the JSON responses under new_run/outputs as E1.json through E7.json. Preserve the first failed attempt elsewhere in the run directory before retrying once on the same packet. Then collect:

    python orchestrate.py collect new_run

Review new_run/panel.json for omissions or invalid responses and submit new_run/synthesis_prompt.txt for management synthesis. The collector verifies packet and case integrity and checks response structure and stated identity. The operator is responsible for saving each response from its correct chat and checking cited evidence. Use a new run directory for changed intake. No API key is required.

## Provenance and validation

The seven original specialist instruction and metadata files are pinned. The frozen core is byte-identical to the supplied scaffold. The Lab 3 Disruption scope provisionally fills the Creation slot. The readiness slot uses Zonghan Yang’s individual candidate because a team-approved Lab 8 version was unavailable. Lab 5 and Lab 9 endorsement status is unverified in their supplied records. The Lab 2 chart practice agent falls outside the seven analytical slots. Its scope-check lesson informed the briefing review.

The bundled E1–E7 answers were produced in one ChatGPT Work session by applying each specialist’s instructions to the same case with shared model context. They are fresh specialist-mode assessments. No separate-chat or API execution is claimed. Structural checks cover the frozen core, pinned instructions, identical intake, all seven JSON outputs, and missing or invalid output handling. The CTO report retains pending human disposition. No bank experiment or approval is reported.
