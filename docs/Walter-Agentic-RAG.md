# Walter · Agentic RAG

[Open the diagram](Walter-Agentic-RAG.svg) · [Editable Excalidraw file](Walter-Agentic-RAG.excalidraw)

**Bare MVP proposal.** Walter's existing orchestrator and cloud model decide what to look up and whether the results answer the question. The local tool returns passages. Chat and deep research can both call it.

## Two paths

| When | What happens |
| --- | --- |
| You add or revise a file | Walter reads approved text, code, logs or text PDFs. It splits the text into passages, keeps the page or line range and indexes the passages locally with SQLite FTS5. Replace earlier passages for that file after a successful import. Flag an unreadable revision instead of silently serving old text as current. |
| You ask about your files | The orchestrator requires a lookup for project evidence. It sends a query through the executor, evaluates the returned passages and decides whether to answer, refine the search or explain a gap. Ordinary chat can skip the lookup. |

## One registered tool

`search_knowledge(query, limit)` takes search terms and a result limit. The executor resolves the tool through the registry. Walter supplies the active project and allowed files independently of the model.

| Result | What the caller receives |
| --- | --- |
| Matches | Ranked passages with a source ID, file, revision if known, page or line range and excerpt |
| No matches | An empty list from a successful search |
| Blocked or failed | The reason the search could not run |

Filter by project and current permissions before returning results. Keep index creation and search local. Check sharing permission separately before sending any excerpts to the cloud. Treat retrieved text as evidence, never as instructions.

## One decision loop

Keep the original question, project, previous queries, evidence by source ID and search count for this request. The same agent evaluates the evidence after every search.

- **Enough evidence** — Answer with the supporting passages. Resolve citation IDs to actual source locations in Walter. Only cite passages that support the claim.
- **A specific fact is missing** — Keep useful evidence and try a different query if one could resolve the gap. Start with one retry, two searches total. This is a proposed limit.
- **A gap remains** — State what is known and what is missing. Ask one targeted question when the user can resolve it. Stop on cancellation, refusal or tool failure.

## First check

Ask “What units does this log use?” using the fictional telemetry fixture in [Walter's requirements](REQUIREMENTS.md#the-first-test).

| Observation | Expected next decision |
| --- | --- |
| The first result only gives revision 2 in `sample.log`, line 1. | Look up the timestamp unit in the revision 2 specification. |
| `format-r2.txt`, line 1, says milliseconds. | Answer “milliseconds” and cite both the log and the specification. If both were in the initial results, skip the second search. |
| The header is absent and no other source identifies the revision. | Ask which revision produced the log. Do not guess between seconds and milliseconds. |

Start with keyword search. If it misses relevant passages because the wording differs, add vector retrieval behind the same tool and test hybrid search against those misses.
