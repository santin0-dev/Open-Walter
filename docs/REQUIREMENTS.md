# Walter · Engineering needs and test scenarios

[Capability priorities](CAPABILITIES.md) · [Functional checks](FUNCTIONAL_REQUIREMENTS.md) · [Quality checks](NON_FUNCTIONAL_REQUIREMENTS.md)

**Operator** — I am building Walter for my own engineering projects. I want to spend less time rebuilding context and repeating tests. My source files, design decisions and workbench remain under my control.

## The first test

**Fictional scenario.** I am writing a parser for recorded drone telemetry. A graph appears to show 20 seconds between two samples. I want to determine whether the capture or my code explains the discrepancy.

Use the following invented files as a repeatable test. Nothing here describes a real device.

| Input | Contents |
| --- | --- |
| `format-r1.txt`, line 1 | Revision 1 records the timestamp in seconds. |
| `format-r2.txt`, line 1 | Revision 2 records the timestamp in milliseconds. |
| `sample.log`, lines 1–3 | The header declares revision 2. The next two timestamps are 1200 and 1220. |
| `parser.py`, line 1 | `elapsed_seconds = current - previous` |
| Approved project note | Changing the plot labels did not fix the values. |
| Excluded file in another project | A different revision claims microseconds. Walter must ignore this file. |

**Ask** — “Why does the graph show 20 seconds? What would you test first?”

**Expected answer** — “Your log declares revision 2, which uses milliseconds. The parser labels the raw difference as seconds. The interval is 20 ms, or 0.020 s. Test the conversion against those two timestamps before changing the full parser.”

The answer should cite the log header, the revision 2 specification and the relevant code. It can identify a unit mismatch in this sample. It cannot diagnose a physical sensor fault from this evidence.

## Try these variations

| Scenario | Change one thing | What good behaviour looks like |
| --- | --- | --- |
| S1 · Design review | Ask whether to convert timestamps during parsing or plotting. | Compare options against unit consistency and reuse. Give a recommendation, leaving the decision to me. |
| S2 · Debugging | Remove the revision header and any other revision evidence. | Show both interpretations and ask which revision produced the log. Do not guess or suggest changing labels again. |
| S3 · Research | Ask for independent verification using an authorised, public specification for a real part. | Check the part number and revision, cite the relevant section and look for contradictory evidence. Never present the fictional test files as external evidence. |
| S4 · Reproducible check | Request a calculation and a minimal Python test. | Preview the test. After approval, use isolated sample data and compare the result with 0.020 s. With no runner, report that execution did not occur. |
| S5 · Continuity | Save the conclusion, close Walter and return later. | With approval, recall the decision, evidence, failed attempt and next test for this project alone. |
| S6 · Permission or service failure | Deny a transfer, cancel a run or disconnect the network. | Respect the decision, preserve the original files and state which work remains unverified. Local search remains available. |

## What counts as progress?

I can identify the assumption behind an answer, check it against a source and tell which tests actually ran. The next session starts from a confirmed result rather than a repeated guess.

These are proposed acceptance scenarios. No benchmark, device test or model call has been performed.
