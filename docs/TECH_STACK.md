# Walter · Technology choices

[Priorities](CAPABILITIES.md) · [Security](SECURITY_CHECKLIST.md) · [Performance](RESOURCE_MANAGEMENT.md)

**Chosen direction** — Python desktop application, API-only language model inference, local retrieval and one SQLite database. The UI framework remains undecided. This is a shortlist, not an installation manifest.

## Where the work happens

| Location | Work |
| --- | --- |
| Laptop | Read selected documents, extract text, index and retrieve passages, manage approved project notes and display results. |
| Model API | Generate and reason over approved requests. Choose a multimodal model, enabling only text-based input in the first version. |
| Search service or external websites | Find and inspect public engineering sources with permission. A model response by itself does not demonstrate that a web search happened. |
| Isolated runner | Execute an approved sample or calculation without access to the live development environment. The runtime and isolation method are open. |

A network connection and provider access are necessary for model answers. Local file search and saved notes should remain available during outages. No model download, local inference engine or dedicated GPU is required.

## Proposed Python tools

| Task | Candidate | Purpose |
| --- | --- | --- |
| Model access | One provider SDK or HTTP client | Start with one endpoint. Keep the option to change providers. Confirm supported inputs, pricing and retention before choosing. |
| Validation | `pydantic` | Check tool arguments and structured model output. |
| Document access | `pathlib`, `pypdf` | Read authorised paths and extract text with PDF page numbers. Skip unsupported scans explicitly. |
| Retrieval and storage | `sqlite3`, SQLite FTS5 | Store projects, approved notes, document metadata and searchable passages in separate tables. Start with keyword retrieval. |
| Network and background work | `asyncio`, `concurrent.futures`, `queue` as needed | Keep slow requests and indexing off the UI thread. Avoid adding multiple scheduling mechanisms without a use case. |
| Code and maths | Isolated Python with `math` or `decimal` | Check small examples and conversions. A Python library alone provides no isolation. |
| Diagnostics and tests | `logging`, `pytest`, `ruff` | Record operational failures, test decisions and check code quality. |
| Post-MVP measurement | `psutil` and provider usage reports | Compare local resource use, request time and reported token counts. |

## Keep open for design

- Which provider and model meet the cost, data handling and future media needs?
- Which search service supports traceable sources within budget?
- Which runner can isolate an approved test on this laptop? Keep execution off until verified.
- Which Python UI framework fits the desired look and programming style?

Defer vector search until keyword retrieval misses real queries. If files with media are introduced later, keep approved attachments on disk and their references in SQLite. No camera or device libraries are needed for the MVP.
