# Walter · Capability priorities

**Goal** — Help me make and verify an engineering decision, then pick up where I left off.

[Charter](PROJECT_CHARTER.md) · [Plain-language behaviour](BEHAVIOUR_CHART.md) · [MVP test](REQUIREMENTS.md#the-first-test)

**Confirmed boundaries** — Personal use, API-only inference, local document retrieval and text-based inputs first. Direct control of development tools, physical devices and the camera comes later. The build order below is a proposal, not a list of implemented features.

## MVP · Build in this order

| Order | Capability | Smallest useful behaviour |
| --- | --- | --- |
| 1 | Engineering discussion and design review | Use a multimodal model through one API. Discuss a design in text, challenge an assumption and explain a tradeoff. |
| 2 | Workspace awareness and local RAG | Search selected text files, code, logs and text PDFs. Cite a file and line or page. Stay inside the chosen project. |
| 3 | Project memory and design decisions | Reopen an approved note with the project goal, constraints, decision, reason and next test. |
| 4 | Debugging and troubleshooting | Compare the failure with code and previous attempts. Suggest a test that separates likely causes. Stop when a measurement is missing. |
| 5 | Agentic research | Follow a specific question from a local source to an authorised web search, check a second source and report disagreements with links. |
| 6 | Maths sandbox and engineering verification | Recompute a formula with explicit units and assumptions. Show inputs, expected result and calculated result. |
| 7 | Code sandbox | Run an approved, self-contained Python example against sample data. Report its actual output without touching the real project. |

**Throughout the MVP** — Keep answers concise and grounded. Check permissions before accessing material, sending it out or running a snippet. Keep the desktop responsive. The maths and code checks can share one isolated runner. If isolation is unavailable, Walter can propose the test but must mark it unrun.

[Acceptance checks](FUNCTIONAL_REQUIREMENTS.md) — FR-01 through FR-04 cover the question, retrieval and sharing. FR-05 and FR-06 cover continuity and debugging. FR-07 through FR-09 cover research and isolated tests. FR-10 covers cancellation throughout.

**First useful milestone** — Stop after steps 1–4 and try a real debugging question. Steps 5–7 complete the proposed MVP by adding independent research and reproducible checks.

## Immediately after the MVP

| Capability | Why now |
| --- | --- |
| Metrics and evaluation | Measure answer quality, repeated failed suggestions, API cost, latency and laptop responsiveness before optimising. Preserve the [test baseline](RESOURCE_MANAGEMENT.md). |

## Next · Expand from real projects

| Capability | What it would add |
| --- | --- |
| Deeper agentic research | Explore multiple leads, compare alternative solutions and produce a cited engineering report. |
| Engineering knowledge base | Reuse verified formulas, component references and design notes across projects with explicit permission. |
| Experiment tracking | Compare configurations, predictions, actual measurements and outcomes across trials. |
| Data analysis and visualisation | Plot imported sensor logs, compare runs and investigate anomalies. |
| Component inventory and bill of materials (BOM) | Track part numbers, quantities, compatibility, cost and available components. |
| Reusable skills and workflow automation | Turn a procedure that worked into a repeatable, reviewable sequence of steps. |
| Continuous learning | Save confirmed corrections, evaluate repeated failures and propose improvements. Keep new rules and any training under owner control. |
| Image, audio and video files | Analyse a deliberately attached screenshot, recording or clip using a compatible API. No live capture is needed. |
| Additional providers and resource controls | Compare providers, track quotas and adjust background work if measurements justify it. |

## Later · Supervised interaction

| Capability | Boundary for a future version |
| --- | --- |
| Computer Use Agent (CUA) · [Freefall reference](https://github.com/walidboulanouar/freefall) | Start with on-demand observation of one selected window. Ask before sharing screen content or making changes. Prefer Windows UI Automation for supported background actions, allow immediate cancellation and verify each result from a fresh observation before retrying. |
| Live workspace awareness and IDE integration | Read active editor state and propose patches. Require approval for edits, builds or commands on the host. |
| Electrical sandbox | Simulate a circuit using explicit component models. Label simulated values separately from measurements. |
| Hardware awareness | Distinguish laptop resource information from connected boards, sensors and instruments. Identify devices only with permission. |
| Instrument integration and hardware control | Start with supervised readings. Treat sending commands, flashing firmware or controlling equipment as separate actions requiring review. |
| Workbench camera and live vision | Add an intentional live view once the camera is usable. Walter must say when it cannot see a detail. |

**Design distinction** — Searching a selected repository is different from controlling an editor. Running a calculation on sample data is different from measuring a device. Saving a confirmed finding is different from training a model.

## OpenJarvis ideas worth keeping

[Persistent memory](https://github.com/open-jarvis/OpenJarvis/blob/5e15339ef6ff509e560296f92c62a61881e71bf5/src/openjarvis/memory/service.py), [reusable skills](https://github.com/open-jarvis/OpenJarvis/blob/5e15339ef6ff509e560296f92c62a61881e71bf5/docs/user-guide/skills.md) and [learning from traces](https://github.com/open-jarvis/OpenJarvis/blob/5e15339ef6ff509e560296f92c62a61881e71bf5/docs/architecture/learning.md) are design references. OpenJarvis’s [hardware detection](https://github.com/open-jarvis/OpenJarvis/blob/5e15339ef6ff509e560296f92c62a61881e71bf5/rust/crates/openjarvis-core/src/hardware.rs) concerns the host computer. Support for bench instruments would be Walter’s own extension.
