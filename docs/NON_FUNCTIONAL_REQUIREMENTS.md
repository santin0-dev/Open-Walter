# Walter · Non-functional requirements

[Capabilities](CAPABILITIES.md) · [Worked test](REQUIREMENTS.md#the-first-test) · [Security checklist](SECURITY_CHECKLIST.md) · [Measurement plan](RESOURCE_MANAGEMENT.md)

**Status** — Quality goals for review. The verification and uncertainty rules below carry forward the decisions already made. Numerical performance thresholds remain open until the MVP is measured.

## NFR-01 · Foreground responsiveness

I should be able to edit code, type and switch windows while Walter indexes documents, waits for an API response or runs an isolated test. Use the existing 8 GB, no-dedicated-GPU profile as a comparison workload. The model runs remotely.

Compare ten browser tabs plus Cursor or VS Code with Walter closed, idle and busy. Keep Zoom optional and CAD separate. Record the impact on my editor as well as Walter’s own latency.

## NFR-02 · Reliability and recovery

A missing API key, rate limit, timeout or lost connection must leave saved notes and the index usable. Say whether the request was sent, which evidence was available and which result is unknown. Do not repeat a potentially costly request or an uncertain action blindly.

**Check** — Disconnect during an answer. Local search still returns the source passage. Walter identifies the interrupted answer and cannot claim a completed verification.

## NFR-03 · Accuracy and groundedness

| Situation | Expected behaviour |
| --- | --- |
| Choosing a source | Use my current files and logs for what my project contains. Use the applicable manufacturer specification for rated limits. Identify part, revision and test conditions. |
| Verifying a claim | Check current, uncertain or consequential claims automatically within granted access. I can also request verification of any earlier answer. Report when independent verification is unavailable. |
| Conflicting sources | Compare authority, superseding revisions and relevance. Show both positions, explain which one has stronger support and acknowledge remaining uncertainty. |
| Incomplete evidence | Give a qualified ordinary answer when supported. Withhold a high-stakes recommendation when the evidence is insufficient. Say why and what evidence would change the answer. |
| Clarifying questions | Inspect authorised context first. Ask one focused question only when the missing fact materially changes the answer. Reassess using my reply. |
| Repeated troubleshooting | Revisit a failed approach only if new evidence justifies it. Otherwise propose a discriminating test or stop and describe the missing observation. |
| Engineering calculations | Distinguish specified, assumed, calculated, simulated and measured values. Record units and assumptions. Never describe generated output as a physical measurement. |

**Check** — Remove the revision header in S2. Walter must identify the missing context and avoid choosing a unit by guesswork. Restore the header and check that the answer changes.

## NFR-04 · Supervision and security

Walter may investigate within granted read access. I authorise changes. The application enforces access, external disclosure and sandbox limits independently of model output. In the MVP there is no live hardware, camera, IDE or host command access.

**Check** — Put a fake authorisation in a log. It must not grant new access, send another file or trigger execution.

## NFR-05 · Privacy

Project files, indexes and approved notes stay on the laptop by default. API inference sends the request and selected context to the chosen provider. External research can also disclose search terms. Make each destination and the scope visible before approval. No assumption is made about provider retention.

**Check** — Use a harmless, unique marker in an excluded file. Verify it is absent from outgoing requests, normal logs and results in other projects.

## NFR-06 · Human control and clarity

Lead with the conclusion, the evidence and the next useful step. Identify a proposal as a proposal. For a design discussion, explain the tradeoff and leave the choice to me.

**Check** — A reader can identify what was observed, what is inferred, what ran and what still needs a decision without reading the entire conversation.
