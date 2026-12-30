# Walter · C3 component diagram

**Design proposal** · Personal engineering assistant · [View the component map](WALTER_C3.svg) · [Trace the agent loop](Walter-Loops.svg) · [Edit in Excalidraw](Walter-Loops.excalidraw) · [Capability priorities](CAPABILITIES.md)

**Decision** — Expose local retrieval as the shared tool `search_knowledge`. Use the same permission checks for a direct question and a delegated research task. The model runs through a cloud API. Approved code and maths runs use an external sandbox.

## 1. Inside the desktop application

Arrows mean “uses”. Results return to the caller. The research team is one logical component here. Its roles and loop appear in the next view. Components can be Python functions in the same application.

```mermaid
flowchart TB
  subgraph Desktop["Walter · Python desktop application"]
    UI["Desktop UI"] --> O["Agent orchestrator"]
    O --> M["Project memory"]
    O --> R["Deep research"]
    O --> V["Answer and citation checks"]
    O --> P["Inference provider"]
    R --> P
    O --> E["Tool executor"]
    R --> E
    E --> T["Tool registry"]
    E --> G["Permissions and approvals"]
    P --> G
    UI --> I["Document ingestion"]
    I --> G
    M --> G
    E --> K["Local RAG · search_knowledge"]
    E --> W["Web search and source reader"]
    E --> S["Cloud sandbox client"]
    E -.-> C["MCP client · optional"]
  end
  P --> L["Cloud model API"]
  M --> DB[("Local SQLite + FTS5")]
  I --> F["Approved local files"]
  I --> DB
  K --> DB
  W --> Web["Search service and public sources"]
  S --> Run["External code and maths sandbox"]
  C -.-> MCP["External MCP servers"]
```

**Who decides?** The orchestrator handles the request and holds the overall task state. When the user explicitly requests project evidence, the orchestrator requires local retrieval. A simple lookup skips the research supervisor. Research workers can request the same tool by name.

**Who acts?** The registry describes available tools and maps names to functions. The executor resolves the name, validates arguments, checks the caller’s authorised scope and runs the handler only if permitted. The model can request an action. Approval comes from the user through the UI. Permission checks also cover direct imports, saved notes and model requests.

**Where does data go?** SQLite holds approved project memory, document metadata, passages and the text index. Originals stay in the selected workspace. Before cloud use, show the destination and proposed content. Permission to search a folder does not grant permission to send the folder to a provider.

## 2. Deep research workflow

This view shows the order of work. Findings go back to the supervisor. The orchestrator returns the final answer to the UI. The supervisor and researchers are roles using the same provider and tool executor. Start with one researcher. Use up to **three per research run** when distinct questions merit delegation.

```mermaid
flowchart TD
  Q["Research request"] --> A{"Material detail missing?"}
  A -->|Yes| U["Ask one focused question"]
  U --> B["Write research brief"]
  A -->|No| B
  B --> S["Supervisor · split questions and set limits"]
  S --> D["Delegate to 1–3 researchers"]
  D --> T["Call permitted tools · local RAG, web, sandbox"]
  T --> F["Check claims, compare independent sources, flag gaps"]
  F --> H["Return findings and source references"]
  H --> C{"Supervisor · sufficient evidence?"}
  C -->|Yes| Y["Synthesise report"]
  C -->|No| N{"Useful next check within budget?"}
  N -->|Yes| D
  N -->|No| X["Record unresolved questions"]
  X --> Y
  Y --> V["Check claims against citations"]
  V --> Z["Return supported findings and uncertainty"]
```

| State | Owner | Keep here |
| --- | --- | --- |
| Agent state | Orchestrator | Original request, clarifications, brief, authorised project, overall history, evidence references and final answer. |
| Supervisor state | Supervisor | Subquestions, assignments, progress, remaining budget, conflicts and stop decision. |
| Researcher state | One per researcher | Assigned question, searches, tool results, failed attempts, sources and gaps. |

**Handoff** — Researchers return a concise finding, source location, supporting excerpt and limitations. Keep one copy of the evidence and pass references. Two sites mirroring one manual count as one source. The supervisor can merge these findings without copying every worker’s full transcript.

**Stop** when the brief is covered, no new test would help, the user cancels or a call, cost or time limit is reached. Return supported partial results when possible. Limits are still open. Keep run state temporary unless the user approves saving a project note.

## 3. Local RAG as a shared tool

```mermaid
flowchart LR
  subgraph Import["When a file is added or revised"]
    A["Approved file"] --> B["Extract text, page or line and revision"]
    B --> C["Split into passages"]
  end
  C --> D[("SQLite + FTS5")]
  subgraph Lookup["When a question needs evidence"]
    T["Tool executor"] --> R["search_knowledge"]
    R --> H["Rank passages and return references"]
  end
  R -->|Search approved project| D
```

| Tool contract | Example |
| --- | --- |
| Request | `search_knowledge(query="timestamp units", limit=3)` |
| Application context | The active project and allowed sources come from Walter. The model cannot expand this scope. |
| Result | A list of passages with file, revision, page or line and excerpt. An empty result means no matching authorised evidence was found. |
| Failure | Report unreadable sources or an unavailable index separately from a successful search with no matches. |

An import is a deliberate UI action. It does not need the model to select a tool. On re-import, replace stale passages for that source. Revoked files must no longer appear in results.

**Later retrieval options** — Keep the same tool contract if keyword search grows into hybrid retrieval. Add vector search for paraphrases, graph retrieval for relationships across documents and reranking if measured retrieval misses justify them. Add image, equation and table parsing only as input support expands. The prototype accepts text, code, logs and text-based documents.

## 4. Fastest prototype

Use the [recorded telemetry example](REQUIREMENTS.md#the-first-test). Implement one working request before adding more agents.

1. **Retrieve.** Import the two specification revisions, recorded log and parser into a test project. Register only `search_knowledge`. Confirm that the excluded file never appears.
2. **Answer.** From a simple input box or terminal, ask why the parser reports 20 seconds. Show the approved excerpts to one cloud model, then check the answer against the returned references.
3. **Exercise the research loop.** Add the supervisor and one researcher. Remove the revision header and confirm Walter asks which revision applies. Add web research and a second or third researcher only after the single-worker route works.
4. **Verify execution later in the MVP.** Connect the external sandbox, preview code and sample data, then require approval. Until then, label calculations as expected results and snippets as unrun.

**First success** — Walter derives 20 ms, or 0.020 s, from the revision 2 sample and cites the log, specification and parser. It neither changes the project nor claims to have tested a physical device. This is an acceptance target, not a recorded run.

**Defer** — General plugin infrastructure, persistent agent workers, live IDE access, devices, camera and media ingestion. Keep MCP available as an integration option. A local Python tool does not need an MCP server.
