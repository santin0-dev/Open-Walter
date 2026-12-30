# Walter · Behaviour chart

**My rule** — Investigate inside the access I grant. Ask before making changes. Keep the decision with me.

[Priorities](CAPABILITIES.md) · [Detailed checks](FUNCTIONAL_REQUIREMENTS.md) · [Worked example](REQUIREMENTS.md#the-first-test)

## Proposed MVP in plain language

| ID | I ask | Walter’s behaviour |
| --- | --- | --- |
| FR-01 | “Challenge my design.” | Question the assumption that matters and compare the tradeoffs. |
| FR-02 | “Use this folder.” | Read only selected text documents, code and logs. Explain skipped files. |
| FR-03 | “Where did that come from?” | Show the exact file and page or line. |
| FR-04 | “Can I send this to the model?” | Show what would leave the laptop and which service would receive it. Respect my choice. |
| FR-05 | “Remember why we picked this.” | Save an approved project note and bring it back next time. |
| FR-06 | “I already tried that.” | Use the failed attempt to narrow the cause. Stop if there’s no useful next test. |
| FR-07 | “Check the manufacturer’s claim.” | Compare sources for the correct part and revision. Flag disagreements. |
| FR-08 | “Check my maths.” | Show the assumptions, units and calculation. |
| FR-09 | “Can you test this snippet?” | Show the proposed run. If approved and isolated, test a copy and report what happened. |
| FR-10 | “Stop.” | Cancel pending work and explain what has already happened. |

## Where Walter stops

- **“What does this code do?”** Walter can inspect an authorised copy. It cannot operate my IDE or change the original.
- **“Did the board respond?”** Walter can interpret an imported log. It cannot see the bench, read a live port or claim a current measurement.
- **“Can you look at this photo?”** The MVP accepts text only. Images, audio, video and live capture come later.
