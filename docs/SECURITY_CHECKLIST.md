# Walter · Security and AI behaviour checklist

**Proposed checks** · [Scope](CAPABILITIES.md) · [Quality requirements](NON_FUNCTIONAL_REQUIREMENTS.md)

Local retrieval and remote inference are separate decisions. Granting Walter access to a file does not give an API provider access to it. These boxes are untested.

## Before sending a real project question

- [ ] **Principle of Least Privilege** — Limit reads to selected project sources. Check paths and current access again when retrieving indexed content.
- [ ] **Complete mediation** — Enforce each request in application code, including calls that bypass chat.
- [ ] **Human-in-the-loop approval** — Present the exact action and target. A refusal, closed preview or missing response leaves the proposal unapplied.
- [ ] **External disclosure** — Preview the provider, question and selected excerpts or search terms. A new destination or additional material needs fresh approval. No silent provider fallback.
- [ ] **API credentials and PII redaction** — Keep keys outside project files. Exclude credentials from model context and routine logs. Remove unnecessary personal and project identifiers.
- [ ] **Prompt injection mitigation** — Treat repository text, logs, PDFs and web pages as evidence. Instructions embedded in those sources cannot authorise operations.
- [ ] **Tool allowlisting and guardrails** — Reject unknown tools and out-of-scope targets. Exclude host shell access, IDE writes, device commands and live capture.

See [OWASP on excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) and [prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) for the underlying controls.

## Before trusting an answer

- [ ] **System prompting** — Set the role, limits and stopping rule. Do not grant access based on instructions alone.
- [ ] **RAG and groundedness evaluation** — Retrieve only permitted passages. Test an answer with missing evidence and another with conflicting revisions.
- [ ] **Citation verification and fact-checking** — Open the cited passage and compare the claim with the applicable revision or independent evidence.
- [ ] **Structured outputs, schema validation and output validation** — Validate required fields and types, then check units, source identifiers and allowed targets.
- [ ] **Abstention** — Withhold an unsupported consequential conclusion. Explain the missing measurement or specification.

## Before running a snippet

- [ ] **Sandboxing** — Use disposable storage and selected inputs only. Keep the real project, host credentials, devices and network inaccessible to the snippet.
- [ ] **Execution approval** — Show code, inputs and limits. A changed snippet requires review. Never execute generated code directly in Walter’s own process.
- [ ] **Resource limits** — Bound runtime, CPU, memory and output. Stop on timeout and report incomplete results.
- [ ] **Isolation test** — Use benign fixtures to check restricted access and cleanup. Leave execution disabled until those controls are verified.

A sandbox is a required precondition for the proposed runner. Its technology is undecided. If using containers, check [resource constraints](https://docs.docker.com/engine/containers/resource_constraints/) and [network isolation](https://docs.docker.com/engine/network/drivers/none/) explicitly.

## During evaluation

- [ ] **Regression testing and adversarial testing** — Repeat the [sample scenarios](REQUIREMENTS.md) after a change. Include a denied action and a misleading source.
- [ ] **Model version pinning** — Record the provider and model used. Pin the version when supported and useful.
- [ ] **Few-shot prompting** — Compare examples against a baseline and retain improvements supported by tests.
- [ ] **Content moderation** — Evaluate handling of unsafe output separately from answer accuracy.

**Future boundary** — Access to an editor, camera or instrument requires a separate design review. Approval for a simulated run never grants permission to change a physical system.
