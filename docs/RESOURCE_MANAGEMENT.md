# Walter · Resource management and measurement

[Capability priorities](CAPABILITIES.md) · [Quality requirements](NON_FUNCTIONAL_REQUIREMENTS.md) · [Technology choices](TECH_STACK.md)

**Goal** — Keep my editor usable during indexing, research and isolated tests. The provider runs the model. Measure laptop load and API costs separately.

## During the MVP

- [ ] **Concurrency and asynchronous I/O** — Keep network waits and document processing off the UI thread. Show progress and allow cancellation.
- [ ] **Backpressure** — Bound pending work. A slow provider should not create an unlimited queue.
- [ ] **Resource throttling and quotas** — Limit research calls and the runner’s memory, CPU, output and duration. Show when the limit ends a task. Values are open.
- [ ] **Lazy loading** — Open parsers and files when needed. Process large imports in manageable batches.
- [ ] **API usage** — Send only relevant excerpts. Stop new requests on cancellation. Distinguish work already sent from work never started.

## First improvement after the MVP · Metrics

Use the same laptop and repeatable task. Keep performance thresholds open until measurements exist.

| Question | Record |
| --- | --- |
| Can I keep coding? | Typing delay, task time, available RAM, peak app memory and CPU use. |
| Where did time go? | Queue delay, retrieval time, time to first token, end-to-end latency and sandbox duration. |
| What did it cost? | Provider, model, request count, input and output tokens, and reported or estimated cost. Mark unavailable values unknown. |
| Did it help? | Correct revision, supported claims, valid citations, repeated failed fixes, successful checks and appropriate abstentions. |
| Did it respect scope? | Blocked and cancelled actions, unexpected outbound requests and changes to original files. Record outcomes without copying source content. |

### Repeatable workload

1. Use the previous 8 GB laptop profile with ten tabs, including YouTube, Gmail, Messenger, Instagram, Facebook and five fixed pages. Use either Cursor or VS Code consistently.
2. Compare Walter closed, idle, indexing a fixed folder, waiting for a model reply and running an isolated check. Use the [same sample](REQUIREMENTS.md#the-first-test) for repeated runs.
3. Record results separately for optional Zoom and heavier CAD sessions. Report pre-existing slowdown with Walter closed.
4. Run a network failure check. Saved context and local search should still work. A new model response should be marked unavailable.

## Only if the measurements justify it

| Technique | Trigger |
| --- | --- |
| Process priority and Quality of Service (QoS) | Indexing competes with foreground work. |
| Multiprocessing | CPU-heavy parsing blocks other work despite moving waits off the UI thread. |
| Adaptive resource throttling | Slow heavy tasks when resources run low and pause them only as a last resort. |
| Model quantization and local inference settings | Retired from this plan. Provider-side inference puts these settings outside the laptop workload. |

No benchmark has been run for this version.
