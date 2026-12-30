# Walter · Personal engineering collaborator

**Planning draft · Personal use · Before C4 design**  
[Capability priorities](CAPABILITIES.md) · [Everyday behaviour](BEHAVIOUR_CHART.md) · [Test scenarios](REQUIREMENTS.md)

## Why build Walter?

When I return to a build after a few days, I want to know what I was trying to achieve, which evidence I trusted and what I already tried. I want a collaborator that challenges my design, helps me research a solution and knows when another guess would waste time.

Walter is for my own engineering projects, including drone prototypes, electronics and software. I make the engineering decisions. Walter can ask a focused question, propose a test and explain the evidence behind a recommendation.

## Decisions already made

- **Purpose.** Help me think and design now. Add supervised interaction with my development environment and hardware in later versions.
- **Inference.** Use a multimodal model through an API. My laptop handles the desktop application, local files, search and approved tools. It does not run the language model.
- **MVP inputs.** Typed questions, code, logs and documents with extractable text. Images, audio, video and the workbench camera are deferred.
- **Control.** Investigate within the access I grant. Get my approval before making changes. A request to investigate does not authorise editing a file or controlling a device.
- **Platform.** Keep the Python desktop direction, a single local SQLite database and an undecided UI framework. No hardware purchase is needed to exercise the MVP.

## Proposed first result

> “This recorded log disagrees with my parser. Which assumption is wrong, and what would prove it?”

Walter should find the applicable revision in my documents, compare it with the code and log, check the calculation and tell me what the evidence actually establishes. On the next visit, it should remember an approved finding and the remaining question.

The [worked test](REQUIREMENTS.md#the-first-test) can be completed with fictional files. The [functional checks](FUNCTIONAL_REQUIREMENTS.md) define observable outcomes. No implementation or test result is implied.

## Boundaries

The first version can advise, research and experiment in isolation. It has no live view of my desktop or workbench, no device access and no authority to edit a project. A simulation result cannot establish how real hardware behaved.

Classroom assistance, academic deadlines, student pilots, public release commitments and on-device model hosting are retired.

## Reading guide

| Question | Reference |
| --- | --- |
| What belongs in the first build? | [Capability priorities](CAPABILITIES.md) |
| How should Walter behave? | [Behaviour chart](BEHAVIOUR_CHART.md) and [scenarios](REQUIREMENTS.md) |
| What can I test? | [Functional requirements](FUNCTIONAL_REQUIREMENTS.md) and [quality requirements](NON_FUNCTIONAL_REQUIREMENTS.md) |
| What stays private and under my control? | [Security checklist](SECURITY_CHECKLIST.md) |
| Which technologies and measurements are candidates? | [Tech stack](TECH_STACK.md) and [resource management](RESOURCE_MANAGEMENT.md) |
| What does a term mean? | [Engineering glossary](ENGINEERING_GLOSSARY.md) |

The capability order is a recommendation. Provider, UI toolkit, research limits, sandbox implementation and the C4 design remain open.
