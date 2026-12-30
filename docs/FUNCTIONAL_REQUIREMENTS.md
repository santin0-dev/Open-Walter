# Walter · Functional requirements

**Proposal for the personal engineering MVP** · [Behaviour chart](BEHAVIOUR_CHART.md) · [Scenarios](REQUIREMENTS.md)

The IDs below apply to this edition only. The previous student draft used different scope and numbering. Checks describe intended behaviour, not completed tests.

## Understand the project

| ID | Behaviour | Acceptance check |
| --- | --- | --- |
| FR-01 | Accept a typed engineering question and use the configured model API to explain, challenge or compare a design. | In S1, identify a tradeoff, recommend one option and make the key assumption visible. If the API is unavailable, identify that limitation. |
| FR-02 | Import selected text documents, text PDFs, source code and logs into a local project index. Allow sources to be revoked. | Re-indexing a revised file replaces obsolete passages. Revoked sources and cached copies disappear from retrieval. Image-only PDFs, pictures, audio and video are identified as unsupported. |
| FR-03 | Retrieve relevant passages from the current project and attribute factual claims to their sources. | In the first test, cite the revision header, corresponding specification and parser line. An excluded file must never appear in results. |
| FR-04 | Distinguish permission to read locally from permission to share with a remote service. | Preview the destination and outgoing material for approval. In S6, a declined transfer sends no content and local search remains usable. |

## Investigate and verify

| ID | Behaviour | Acceptance check |
| --- | --- | --- |
| FR-05 | Save, retrieve, correct and forget approved project notes containing constraints, decisions, test outcomes and unresolved issues. | In S5, reopen the right project and recall the failed label change. Opening another project reveals none of these notes. Forgetting a note leaves original files intact. |
| FR-06 | Track troubleshooting attempts, narrow likely causes and distinguish hypotheses from verified findings. | In S2, show the ambiguity and ask for the missing revision. Stop if the user cannot supply it and no other evidence resolves it. |
| FR-07 | Research a focused question by following relevant sources, checking applicability and seeking counterevidence. | In S3, identify the applicable primary source and any conflicting result. Link inspected sources. If verification is blocked or inconclusive, report the gap. |
| FR-08 | Evaluate an engineering calculation using explicit inputs, units and assumptions. | In S4, show that 1220 − 1200 = 20 ms = 0.020 s under revision 2. Label an expected answer separately from an executed calculation. |
| FR-09 | Run an approved self-contained Python or maths test on isolated sample data. | In S4, show the code and data first. Report actual output, errors or timeout. If isolation or approval is missing, do not run it. No host project writes, device access or live IDE commands. |
| FR-10 | Support cancellation and report partial results without inventing success. | In S6, stop further calls, cancel running work where supported and identify any request already sent or run whose result is unknown. |

## Scope of approval

Adding a folder authorises indexing the chosen material when the import scope is shown. It does not grant permission to share that folder externally. A change to saved project memory or a sandbox run needs approval for that action. Live device control, project edits and host commands remain outside this version even with a general request to help.

The [security checklist](SECURITY_CHECKLIST.md) gives the proposed enforcement checks. The exact approval UI remains a design choice.
