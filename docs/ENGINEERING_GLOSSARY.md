# Walter · Engineering glossary

310 entries across 16 topics. Each entry gives a short definition and explains why it matters or how it works.

**For the next design session**, start with [system design](#system-design), [C4 and architectural patterns](#c4-and-architectural-patterns) and [Walter components and tools](#walter-components-and-tools). For each component you draw, ask which behaviour needs it and what would change if you replaced it.

**Scope** — This is a study reference. Earlier options such as local model hosting remain here as background. It includes your decisions, alternatives we considered and ideas from OpenJarvis. The examples describe possible designs and do not add requirements or imply that features are implemented.

## Contents

| Planning, architecture and storage | Search, behaviour and implementation |
| --- | --- |
| [Project planning](#project-planning) (14) | [RAG and search](#rag-and-search) (17) |
| [Requirements engineering](#requirements-engineering) (16) | [Agent designs and workflows](#agent-designs-and-workflows) (29) |
| [System design](#system-design) (18) | [Security and privacy](#security-and-privacy) (21) |
| [C4 and architectural patterns](#c4-and-architectural-patterns) (13) | [Accuracy and failure handling](#accuracy-and-failure-handling) (22) |
| [Desktop and web applications](#desktop-and-web-applications) (18) | [Laptop architecture and performance](#laptop-architecture-and-performance) (31) |
| [Walter components and tools](#walter-components-and-tools) (21) | [Quality and evaluation](#quality-and-evaluation) (23) |
| [Models and inference](#models-and-inference) (19) | [Prompting and model improvement](#prompting-and-model-improvement) (15) |
| [Storage and document processing](#storage-and-document-processing) (15) | [Python stack and developer tools](#python-stack-and-developer-tools) (18) |

**Project documents** · [Capabilities](CAPABILITIES.md) · [Charter](PROJECT_CHARTER.md) · [Engineering needs](REQUIREMENTS.md) · [Behaviours](BEHAVIOUR_CHART.md) · [Functional requirements](FUNCTIONAL_REQUIREMENTS.md) · [Non-functional requirements](NON_FUNCTIONAL_REQUIREMENTS.md) · [Security](SECURITY_CHECKLIST.md) · [Resources](RESOURCE_MANAGEMENT.md) · [Tech stack](TECH_STACK.md)

## Project planning

| Concept | Explanation |
| --- | --- |
| **Walter and Open E.V.** | Open E.V. was the working name of the assistant before you renamed it Walter. Walter is now a personal engineering collaborator for design, research and debugging. |
| **Open source** | An open-source licence grants people rights to use, inspect, modify and redistribute software under stated terms. Public distribution is outside Walter’s current personal scope. |
| **[OpenJarvis](https://github.com/open-jarvis/OpenJarvis)** | OpenJarvis is the local AI assistant project we studied for design ideas. Its tools, model choices and agent modes are reference points for Walter. |
| **Software engineering** | Software engineering covers designing, implementing, testing and maintaining a program. Walter’s permissions, database and desktop interface are examples. |
| **AI engineering** | AI engineering combines models with instructions, tools, data and evaluation to build a working product. Getting Walter to answer from the applicable specification is one such problem. |
| **Machine learning engineering** | ML engineering covers preparing data, training or adapting models and operating them efficiently. Comparing quantized models on a laptop is an example that requires no new training. |
| **Project charter** | A charter defines the problem, audience, goals and boundaries of a project. Walter’s charter explains why the assistant is worth building before deciding how to build it. |
| **Minimum viable product (MVP)** | An MVP is the smallest usable version that can test whether the product solves a real problem. Walter’s example is finding and verifying a unit mismatch in a recorded log. |
| **Prototype and first release** | A prototype tests an idea or technical assumption. A first usable version of Walter should complete a real engineering task end to end. |
| **Scope creep** | Scope creep happens when extra commitments accumulate without a deliberate change to the plan. A useful idea can stay on the backlog until you choose to include it. |
| **Local-first design** | A local-first application keeps core work and data on the user’s device. Walter keeps its files and search index local while its model calls require an API. |
| **Personal context** | Personal context is relevant information the owner has chosen to make available. It might include a project folder, the current board revision or earlier debugging attempts. |
| **Practical automation** | Automation turns an instruction into a concrete action, such as running a repeatable check. Walter’s design gives the owner control over changes. |
| **Affordability** | Affordability considers the cost of hardware, subscriptions and usage. A local model avoids per-request cloud fees but still uses memory, storage and electricity. |

[Back to contents](#contents)

## Requirements engineering

| Concept | Explanation |
| --- | --- |
| **Requirements engineering** | This is the process of discovering, documenting and checking what a system needs to do. It also records constraints such as Walter’s API-only inference decision. |
| **Requirements elicitation** | Elicitation uncovers needs by asking people about real experiences. Asking an engineer to describe their last troubleshooting loop can reveal where the assistant should stop. |
| **Stakeholder** | A stakeholder is someone who uses, builds or is affected by a system. Walter’s primary stakeholder is the person building and using it. |
| **Pain point** | A pain point is a recurring difficulty worth solving. Repeatedly pasting the same source files into a chat is one example. |
| **User scenario** | A scenario tells a short story about someone trying to achieve a goal. “I reopen my drone project and ask which assumptions failed” gives us a workflow to trace. |
| **Functional requirement (FR)** | A functional requirement describes something the system does. Finding the passage where a manual defines a timestamp is an example. |
| **Non-functional requirement (NFR)** | A non-functional requirement describes a quality or constraint on that behaviour. I should still be able to type smoothly while Walter generates the answer. |
| **Behaviour chart** | Our behaviour chart translates a formal requirement into something a user can observe. It also separates your requested behaviour from implementation suggestions. |
| **Acceptance criteria** | These are the conditions used to decide whether a requirement is satisfied. For a refused sandbox run, the snippet should remain unexecuted. |
| **Acceptance test** | An acceptance test puts the criteria into a repeatable example. Supply two conflicting specifications and check whether Walter identifies the applicable revision. |
| **End-to-end testing** | An end-to-end test follows a task across the real components involved. One example runs from choosing a log to checking the parser’s output against a calculation. |
| **Pilot testing** | A pilot lets a small group of intended users try the product. It can uncover usability problems before a wider release. |
| **Requirements traceability** | Traceability connects a need to its design decisions and tests. You could follow the approval rule from FR-09 to the proposed runner and then to a test where the user declines. |
| **Hardware baseline** | A baseline identifies the equipment on which you expect a test to run. The 8 GB laptop profile now tests local responsiveness during remote inference. |
| **Concurrent workload** | A concurrent workload describes what else the laptop is doing during a test. Walter’s baseline uses ten tabs and either Cursor or VS Code, with optional Zoom and a separate CAD stress test. |
| **Performance threshold** | A threshold turns a measurement into a pass or fail decision. Walter’s acceptable slowdown is still open pending measurements from the MVP. |

[Back to contents](#contents)

## System design

| Concept | Explanation |
| --- | --- |
| **Software architecture** | Architecture describes the major parts of a system, their responsibilities and the important decisions connecting them. It explains why a change in the model provider should have little effect on the UI. |
| **Systems thinking** | Systems thinking asks how a change in one part affects the whole. Longer chat history can raise memory use and make the editor less responsive. |
| **Requirements-driven design** | Start from an agreed user need and work out which technical responsibilities it creates. The need for verifiable answers creates a reason to keep file and page references. |
| **Responsibility-driven design** | Group work by who owns each decision. The registry knows which tools exist, while the executor handles a particular request to run one. |
| **Abstraction** | An abstraction exposes the useful operation while hiding implementation details. The orchestrator can request a search without knowing how SQLite ranks the results. |
| **Dependency diagram and sequence diagram** | A dependency diagram shows which parts rely on one another. A sequence diagram follows one interaction through time, such as requesting and approving a file change. |
| **System boundary** | The boundary identifies which parts belong to the system being designed. The remote model provider sits outside Walter’s application boundary. |
| **Dependency** | A dependency is something a component needs to perform its work. A retrieval component that queries SQLite depends on that database. |
| **Mandatory and optional dependencies** | A mandatory dependency is required for a specified workflow, while an optional one enables extra behaviour. Walter needs a model API to generate an answer but can search indexed files without one. |
| **Component** | A component groups related responsibilities behind an interface. One Python process can contain many components. |
| **Interface** | An interface defines what a caller can request and what it can expect back. A search interface might take a query and return passages with source locations. |
| **Separation of concerns** | This principle separates work that changes for different reasons. PDF extraction can evolve independently of the rules used to rank search results. |
| **Single Responsibility Principle (SRP)** | A module should have one main reason to change. A new document format should affect ingestion without requiring edits to conversation memory. |
| **Loose coupling** | Loosely coupled components rely on small, stable interfaces. Switching inference providers then affects fewer parts of the application. |
| **Pipeline** | A pipeline describes data moving through a sequence of operations. Extracting, splitting and indexing a document is one example. |
| **Deterministic programming** | A deterministic operation follows defined rules and produces the same result for the same inputs and state. Clicking “Import PDF” already specifies the action, so Walter can start it without asking a model what to do. |
| **Iterative design** | Iterative design improves the system in small steps as evidence accumulates. Trace one behaviour through the diagram before adding the next. |
| **Socratic questioning** | A Socratic partner asks focused questions that help you test your own reasoning. “Which components would change if I replaced SQLite?” is a useful design exercise. |

[Back to contents](#contents)

## C4 and architectural patterns

| Concept | Explanation |
| --- | --- |
| **[C4 model](https://c4model.com/diagrams)** | C4 describes a system at four levels of detail. It lets you zoom from the outside world into a particular piece of code. |
| **C1 · System context** | Show Walter as one system, plus its users and external dependencies. Label each arrow with the purpose of the interaction. |
| **C2 · Container diagram** | Show the applications and data stores that make up the system. A desktop app and a local SQLite database are examples of containers. |
| **C3 · Component diagram** | Zoom into one container and show which components depend on one another. Use a separate request walkthrough when you want to explain the exact order of events. |
| **C4 · Code diagram** | Zoom into a component to show implementation details such as classes, functions and interfaces. A tool definition and its handler belong at this level when the detail is useful. |
| **Architectural pattern** | A pattern is a reusable approach to a recurring design problem. Walter can combine a modular monolith with an ingestion pipeline. |
| **Layered architecture** | Layers organise responsibilities such as presentation, application logic and persistence. The UI can ask for a project without writing SQL itself. |
| **Modular monolith** | A modular monolith ships the application as one unit while keeping internal modules distinct. Walter could use this structure while calling a model API. |
| **Microservices** | Microservices split a system into independently deployed services. They allow independent releases but introduce communication and operational work. |
| **Event-driven architecture** | Components publish events when something happens and other components respond. A completed import could notify the UI that the notes are ready. |
| **Hexagonal architecture** | The application core defines the operations it needs through interfaces called ports. Adapters connect those ports to technologies such as SQLite or a cloud SDK. |
| **Pipes and filters** | Each filter transforms input and passes the result to another stage. A document extractor can feed a chunker that feeds an indexer. |
| **Adapter pattern** | An adapter translates one interface into another. Two cloud provider adapters can accept the same Walter request while creating different provider-specific messages. |

[Back to contents](#contents)

## Desktop and web applications

| Concept | Explanation |
| --- | --- |
| **Frontend and backend** | The frontend handles the interaction the user sees. The backend handles work such as searching documents, checking permissions and requesting inference. |
| **Native desktop application** | A desktop application runs as an installed program and can integrate with the operating system. Walter’s chosen direction is a Python desktop app with the UI framework still undecided. |
| **Local web application** | A local server can run Python on the laptop while a browser displays the interface. The address localhost refers to that same machine. |
| **In-browser inference** | The browser itself runs the model using technologies such as WebGPU or WebAssembly. Closing or suspending the page can interrupt work tied to it. |
| **WebGPU and WebAssembly (Wasm)** | WebGPU gives compatible browser programs access to GPU computation. WebAssembly runs compiled code in a browser and can support CPU-based inference. |
| **WebView and WebView2** | A WebView embeds web content inside a desktop window. WebView2 uses Microsoft Edge’s rendering technology and can start several supporting processes. |
| **pywebview** | This Python library displays an HTML, CSS and JavaScript interface in a desktop window. Its JavaScript–Python bridge can connect that interface to Python functions. |
| **Tauri and Electron** | Both frameworks package web interfaces as desktop applications. Tauri typically uses a system WebView, while Electron bundles Chromium and Node.js. |
| **React and TypeScript** | React builds interfaces from components, while TypeScript adds static types to JavaScript. We encountered both in OpenJarvis’s desktop frontend. |
| **FastAPI** | FastAPI is a Python framework for building HTTP APIs. An app can use it to serve a local browser interface, but a desktop UI can also call Python directly. |
| **Tkinter** | Tkinter is Python’s standard interface to the Tk graphical toolkit. It was one candidate for a lightweight desktop interface. |
| **PySide6 and Qt Widgets** | PySide6 provides Python bindings for Qt, including desktop controls, windows and system tray integration. Qt Widgets was an early candidate for Walter. |
| **Flet and Flutter** | Flet lets developers describe Flutter-based interfaces in Python. We considered its function-based declarative approach as an alternative UI style. |
| **Object-oriented programming (OOP)** | OOP groups state and behaviour into objects. A tool class might hold its settings and implement an execute method. |
| **Imperative and declarative UI** | An imperative UI explicitly updates controls when something changes. A declarative UI describes how the screen should look for the current state, and either style can use objects. |
| **Web frontend languages** | HTML describes the page structure, CSS controls its presentation and JavaScript handles interactions. These were relevant to the browser and WebView options studied for Walter. |
| **System tray and global shortcuts** | A tray icon provides access while the main window is hidden. A global shortcut can summon Walter while another app has focus. |
| **Application packaging** | Packaging prepares the program and required dependencies for installation. A desktop installer may still need a separate local runtime and downloaded model weights. |

[Back to contents](#contents)

## Walter components and tools

| Concept | Explanation |
| --- | --- |
| **Desktop user interface (UI)** | The UI accepts questions, displays replies and presents changes for approval. The rest of Walter should be able to work even if you replace the interface. |
| **Agent orchestrator** | The orchestrator coordinates a task by deciding which operation comes next. It could retrieve notes, request an answer and return the result to the UI. |
| **Memory manager** | The memory manager handles saved context, such as authorised conversation history. It can select useful earlier messages when the owner asks a follow-up. |
| **Retrieval system** | The retrieval system finds passages relevant to a question. It returns evidence and source references for the orchestrator to use. |
| **Document ingestion** | Ingestion turns a new or updated file into searchable material. Importing a specification and searching it are different operations. |
| **Inference provider abstraction** | This interface lets Walter request model output without tying the orchestrator to one vendor. Provider adapters handle differences between local and cloud models. |
| **Answer validation** | This checks whether an answer meets the rules for the task. For a quotation, Walter can compare the proposed wording with the cited passage. |
| **Tool** | A tool is a callable operation that gives an agent a specific capability. Reading a file, listing a directory and calculating a number are separate examples. |
| **Tool registry (ToolRegistry)** | The registry maps tool names to their descriptions and implementations. It lets the orchestrator discover capabilities without hard-coding each one. |
| **Tool specification (ToolSpec)** | A specification describes what a tool does, the arguments it accepts and relevant restrictions. A read-file tool might require a path and accept an optional line limit. |
| **[BaseTool and handlers](https://github.com/open-jarvis/OpenJarvis/blob/d5ec4b29e72056fb3f965e0697651de50f9911b4/src/openjarvis/tools/_stubs.py#L140-L159)** | OpenJarvis uses a common tool interface with a specification and an execution method. Walter could start with ordinary Python functions as handlers for registered operations. |
| **Registration and discovery** | Registration adds a tool to a catalogue, while discovery makes the available definitions visible to the caller. Neither step grants permission to run the tool. |
| **Tool resolution** | Resolution selects which registered tools are available for a particular agent or task. A study session could expose document search while leaving code execution unavailable. |
| **Tool calling** | A model can request a named operation with structured arguments. The application decides whether that request is allowed to run. |
| **Tool executor (ToolExecutor)** | The executor looks up a tool, checks its arguments and applies permissions before invoking its handler. It returns a result or a clear failure to the orchestrator. |
| **[Python decorators](https://github.com/open-jarvis/OpenJarvis/blob/d5ec4b29e72056fb3f965e0697651de50f9911b4/src/openjarvis/tools/file_read.py#L16-L48)** | A decorator applies a function to a class or function when it is defined. OpenJarvis uses registration decorators so that importing a tool module can register its tools. |
| **File tools and attachment handling** | File tools open authorised material for a task. An attachment handler can pass an image to a vision model or keep a permitted copy for later. |
| **Cross-cutting concerns** | These responsibilities affect several parts of an application. Permissions, logging and resource management need consistent handling wherever relevant work occurs. |
| **Application programming interface (API)** | An API defines how software requests operations from another piece of software. Walter can use an API to send approved context to a remote model service. |
| **API key** | An API key is a credential used to identify or authorise a client. An API key should stay out of source code, model prompts and routine logs. |
| **Software development kit (SDK)** | An SDK provides code and utilities for working with a platform. A Python SDK can construct model requests and parse replies on Walter’s behalf. |

[Back to contents](#contents)

## Models and inference

| Concept | Explanation |
| --- | --- |
| **Large language model (LLM)** | An LLM learns patterns from training data and generates sequences of tokens. A fluent answer alone gives no guarantee that the claims are correct. |
| **Inference** | Inference is the act of using a trained model to produce an output. Answering a question normally leaves the model’s learned weights unchanged. |
| **Local inference** | The laptop runs the model and performs the computation. This was an earlier option and is outside Walter’s current scope. |
| **Cloud inference** | A remote provider runs the model on its own infrastructure. This can reduce local compute demand while introducing data-transfer, connectivity and pricing considerations. |
| **Hybrid inference and routing** | A hybrid system can choose local or cloud models for different tasks. Walter’s current plan uses remote model inference only. |
| **Ollama** | Ollama is a local runtime considered in Walter’s earlier design. The running service loads model weights, while a Python client sends it requests. |
| **Provider adapters and LiteLLM** | Adapters translate a common request into a provider’s API format. LiteLLM is an optional library for handling several providers, including services discussed for Gemini and NVIDIA models. |
| **Prompt and context** | The prompt is the input given to the model. Walter can assemble it from instructions, the question, relevant chat history and retrieved passages. |
| **Token** | A token is a unit of model input or output that may be a word, word fragment or punctuation mark. The number of tokens depends on the model’s tokenizer. |
| **Context window** | The context window limits how many tokens a model can handle in one request, including room for its response. Selecting relevant passages helps Walter use that space efficiently. |
| **Attention** | Attention lets a model weigh relevant information from other token positions while processing a sequence. A word in the question can draw on an earlier definition from the supplied notes. |
| **Prefill and decoding** | Prefill processes the input before the model begins producing the answer. Decoding generates the output token by token. |
| **Key–value cache (KV cache)** | The cache stores intermediate attention data so the model can reuse past computations during generation. Longer conversations can make this cache a significant part of memory use. |
| **Streaming** | Streaming delivers partial output as it becomes available. It can shorten the wait for visible text even when the full answer takes the same time. |
| **Multimodal inference** | A multimodal model handles more than one kind of input, such as text and images. Walter starts with text, code, logs and text documents, deferring images, audio and video. |
| **Vision-language model (VLM)** | A VLM can interpret a picture alongside a written question. It could examine a handwritten equation without first building a searchable image library. |
| **Optical character recognition (OCR)** | OCR converts text visible in an image into machine-readable characters. It can extract text from scanned manual pages that a PDF text reader cannot read. |
| **Image annotation** | Annotation adds marks such as circles or highlights over an image. The StepCheck-inspired idea is to point to the first incorrect line and explain the correction. |
| **Speech recognition and text-to-speech** | Speech recognition converts spoken input into text. Text-to-speech turns a reply or morning briefing into audio. |

[Back to contents](#contents)

## Storage and document processing

| Concept | Explanation |
| --- | --- |
| **Persistence** | Persistent information survives an application restart. Walter can reopen saved context without asking the user to paste it again. |
| **SQLite** | SQLite stores relational data in a local database file that the application can open directly. Walter’s design uses one database with separate tables for different kinds of information. |
| **Tables and database schema** | Tables organise related records in rows and columns. A schema defines their structure, such as how messages refer to conversations. |
| **Transactions and atomicity** | A transaction groups database changes into a unit that can succeed or roll back together. Replacing an outdated index atomically prevents a half-updated set of passages. |
| **Concurrent writes** | SQLite allows one writer at a time per database. Separate databases can isolate independent writes, but they also complicate backups and coordination. |
| **Local file system and attachment store** | Selected source files can stay where they are. A future attachment store could hold approved media files with references in SQLite. |
| **Binary data and Base64** | Images are typically stored as bytes. Base64 converts bytes into text for APIs that require it, without encrypting the image. |
| **Metadata and provenance** | Metadata describes a record, while provenance identifies its origin and history. Saving a passage’s file, page and position lets the user check a citation. |
| **File type detection and extraction** | The importer identifies a file’s format and chooses a reader. A text PDF needs different handling from a Markdown file or a scanned page. |
| **Chunking** | Chunking divides long documents into smaller passages that can be retrieved independently. Walter can send the model one relevant section instead of an entire manual. |
| **Chunk size and overlap** | Chunk size controls how much text each passage contains. Overlap repeats some text across adjacent passages so a concept is less likely to be cut in half. |
| **Indexing** | An index organises data so searches can find matching records efficiently. Walter can build it when the user adds a folder and reuse it across questions. |
| **Re-indexing** | Re-indexing updates the searchable representation when a source changes. Replacing stale passages helps prevent an obsolete pin description from surviving a revision. |
| **Deduplication** | Deduplication identifies repeated content or records. A research report can cite a manual once even when two sites mirror it. |
| **Memory compression** | A system can summarise older context to reduce how much it carries into later requests. Summaries can omit details, so exact quotations still need the original text. |

[Back to contents](#contents)

## RAG and search

| Concept | Explanation |
| --- | --- |
| **[Retrieval-Augmented Generation (RAG)](https://arxiv.org/abs/2005.11401)** | RAG retrieves relevant material and supplies it to a generative model. Walter can answer from approved engineering notes without training on them. |
| **Indexing pipeline** | This pipeline prepares documents before questions arrive. A typical sequence extracts text, splits it into passages, records sources and builds the index. |
| **Retrieval pipeline** | This pipeline starts when the user asks a question. It searches the authorised collection and selects useful evidence for the answer. |
| **Full-text search and [FTS5](https://www.sqlite.org/fts5.html)** | Full-text search finds passages using the words in them. FTS5 provides this capability inside SQLite and is a starting point for Walter’s offline search. |
| **BM25** | BM25 ranks documents by how well their terms match a query while accounting for term rarity and document length. It is useful for finding a specific term such as “timestamp”. |
| **Embedding and embedding model** | An embedding is a numerical vector representing features of an item. An embedding model can place related passages near one another even when their wording differs. |
| **Semantic search** | Semantic search looks for related meaning, often by comparing embeddings. A search for “reducing model error” might retrieve a passage on minimising a loss function. |
| **Vector database and vector index** | A vector database stores and searches embeddings, while a vector index helps locate similar vectors efficiently. Supporting image input alone does not require either one. |
| **FAISS** | FAISS is a library for similarity search over dense vectors. A developer can pair it with a separate store for passage text and citations. |
| **sqlite-vec** | This SQLite extension adds vector search to an existing SQLite setup. It was discussed as an option if keyword search proves insufficient. |
| **[ColBERTv2 and late interaction](https://arxiv.org/abs/2112.01488)** | ColBERTv2 represents passages with multiple token vectors and compares them with query vectors during scoring. This preserves fine-grained matches that a single document vector can miss. |
| **Hybrid search** | Hybrid search combines retrieval methods such as keyword and semantic search. It can capture both exact part numbers and differently worded explanations. |
| **Reciprocal Rank Fusion (RRF)** | RRF combines ranked result lists by awarding more credit to items placed near the top of each list. This avoids directly comparing unrelated raw scores. |
| **Multimodal retrieval** | Multimodal retrieval searches across content types such as text and images. Finding an old diagram from a description is a different task from explaining a diagram attached now. |
| **Context injection** | The application inserts selected source passages into the model’s input. Keeping source identifiers attached helps it produce answers you can verify. |
| **Source attribution and direct quotation** | Attribution identifies whose words or ideas the answer presents. Walter can summarise the project notes, but quoting a manual verbatim requires evidence of the exact wording. |
| **Web search service** | A search service returns candidate external sources for a query. Walter can use it for an authorised verification request when local material is insufficient. |

[Back to contents](#contents)

## Agent designs and workflows

| Concept | Explanation |
| --- | --- |
| **Workspace awareness** | Walter uses the files and project state you deliberately share to interpret a question. Reading a saved log does not establish what is currently open in your editor. |
| **Hardware awareness** | Host information describes the computer, while instrument information describes equipment on the bench. The second requires separately authorised access to actual devices. |
| **Engineering knowledge base** | A knowledge base holds reusable information such as formulas and component references. The associated revision and operating conditions determine whether a fact applies to the next project. |
| **Design decision record** | A decision record captures a choice, its rationale, alternatives and constraints. It can explain why a project normalises timestamps during parsing. |
| **Experiment tracking** | An experiment record pairs a setup and inputs with a prediction and an actual outcome. Keeping failed trials shows which hypotheses remain plausible. |
| **Bill of materials (BOM)** | A BOM lists parts and quantities required for a build. An inventory lists what is already available, so comparing them reveals missing parts. |
| **Engineering verification** | Verification checks whether an output satisfies a stated requirement under specified conditions. A test with a recorded log can verify a calculation without establishing the physical state of a sensor. |
| **Dimensional analysis** | A unit check can expose a calculation that combines incompatible physical quantities. Milliseconds and seconds share a dimension, so a separate scale check is still needed. |
| **Circuit simulation** | A simulator predicts electrical behaviour using component models and assumptions. Measurements from a real circuit can later test how well the model fits. |
| **Instrument integration** | An interface can let software request measurements from a connected device. Reading a value and commanding a device to change state require different permissions. |
| **AI agent** | An agent uses a model, tools and task state to work towards a goal. A multi-step agent can inspect a result before choosing the next action. |
| **On-demand agent** | An on-demand agent starts when the user asks for help. This fits Walter’s intended desktop experience. |
| **Simple chat** | A simple chat mode produces a direct reply to a request. It is appropriate when the answer needs no external information or tools. |
| **Orchestrator agent** | This mode coordinates several operations to complete a task. It might search notes, compare passages and then ask the model for a summary. |
| **[ReAct](https://arxiv.org/abs/2210.03629) and native_react** | ReAct interleaves decisions, tool actions and observations. For debugging, a trace can show which tool ran, its result and a short rationale for the next step. |
| **Deep research** | A research agent follows leads across multiple sources and checks how their claims relate. A useful result includes citations, search limits and evidence against the proposed conclusion. |
| **CodeAct and native_openhands** | A coding agent can use executable code as an action and inspect the result. Running generated code requires separate controls from reading a source file. |
| **On-demand briefing** | A briefing combines information from permitted sources on request. It might recap the last experiment, unresolved questions and the next test. |
| **Scheduled agent and morning_digest** | A scheduler starts a task at a chosen time. A morning briefing requested by the user can reuse the same logic without running on a timer. |
| **Persistent agent and operative** | A persistent agent retains state so it can resume a long-running task across sessions. Saving its progress does not require the model to run continuously. |
| **Monitoring agent and monitor_operative** | A monitoring agent checks a folder, topic or feed for relevant changes. It needs a way to remember which items it has already processed. |
| **Planning and task decomposition** | Planning breaks a goal into smaller actions with dependencies. A literature review might gather papers, check claims and then organise the evidence. |
| **Messaging bridges and connectors** | A connector links an assistant to another service such as email or a calendar. A messaging bridge lets a user interact through channels such as Discord or WhatsApp. |
| **Fast path and command dispatch** | A recognised command can go straight to a known function without running a model. A request to open an app still passes through the applicable permission checks. |
| **Research gap analysis** | A research gap is an unanswered or insufficiently explored question. A useful search actively looks for work that might disprove the gap and reports how far it looked. |
| **Literature review** | A literature review brings related studies together and evaluates their findings, methods and limitations. Two papers can appear to disagree because they studied different populations. |
| **Research design review** | A review checks whether the conceptual framework, methodology, sampling method and sample size support the proposed claims. For example, a convenience sample may limit how widely the findings apply. |
| **Sampling method and sample size** | A sampling method describes how participants were selected, while sample size counts them. Increasing the sample size cannot by itself repair bias in who was selected. |
| **Root cause analysis** | Root cause analysis investigates why a failure occurred before choosing a fix. Comparing the Python interpreter with the dependency installation location can reveal why reinstalling did not help. |

[Back to contents](#contents)

## Security and privacy

| Concept | Explanation |
| --- | --- |
| **Security** | Security protects the application, its data and the user’s device against unauthorised activity. One example is preventing a tool from opening a folder outside its assigned scope. |
| **Privacy** | Privacy concerns what information is collected, used, shared and kept. A technically secure system can still collect more private information than the user intended. |
| **Defence in depth** | Several independent safeguards limit the damage if one control fails. A misleading model response still has to pass argument validation, permission checks and any required approval. |
| **Principle of Least Privilege (PoLP)** | Give each operation only the access needed for its task. Reading a datasheet should require no permission to edit it. |
| **Authorisation and access scope** | Authorisation determines which resources and actions a user or tool may access. For Walter, a selected project folder defines a narrower scope than the whole desktop. |
| **[Human-in-the-Loop (HITL)](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)** | A person makes a decision at a point where the system must wait. Walter may investigate within its authorised scope and must ask before making a change. |
| **Read-only access and side effects** | A read-only operation leaves relevant state unchanged. Opening a message can have a side effect if the service automatically marks it as read. |
| **Tool allowlisting** | An allowlist specifies which tools can be called. Even a listed tool must be checked against the current user’s permissions and requested target. |
| **Complete mediation** | The application checks authorisation for every access to a protected resource. A folder that was available yesterday may have been revoked today. |
| **Approval scope** | An approval applies to the action and target the owner reviewed. Changing a proposed test input after review would change what was approved. |
| **Idempotency** | An idempotent operation has the same intended effect when repeated as when performed once. Reimporting an unchanged file should leave one current set of passages. |
| **[Prompt injection mitigation](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)** | Prompt injection occurs when untrusted text tries to influence an assistant’s instructions or actions. A direction embedded in a PDF can be quoted as data but cannot grant permission to edit a file. |
| **Guardrails** | Guardrails are controls that constrain model inputs, outputs or actions. Walter’s Python code can refuse an unauthorised operation even when the model requests it. |
| **Sandboxing** | A sandbox restricts what a running program can access or change. An isolated code runner can be configured with limited file, network and resource access. |
| **Docker, Podman and mount allowlists** | Docker and Podman can run software in isolated containers with configurable access. A mount allowlist limits which host paths appear inside the container, and a C4 container is a separate architectural concept. |
| **Personally identifiable information (PII) redaction** | Redaction removes or masks identifying details before data is logged or shared. A diagnostic record could keep the error type while removing a person’s name and email address. |
| **Data retention and revocation** | Retention determines how long the system keeps information. Revoking access to a folder also raises the question of how to handle indexed copies and cached passages. |
| **Content moderation** | Moderation checks text or media against a defined content policy. It addresses harmful content, while factual verification addresses whether claims are supported. |
| **Structured outputs** | A structured output follows a specified format such as a JSON object containing a date and source. This makes it easier for an application to use model output consistently. |
| **JSON Schema and schema validation** | JSON Schema describes required fields, types and permitted values. A validator can reject a missing source field even if the answer reads fluently. |
| **Output validation** | Output validation checks the meaning and suitability of a proposed result before the system uses it. A numeric value may have the correct type and still use the wrong units. |

[Back to contents](#contents)

## Accuracy and failure handling

| Concept | Explanation |
| --- | --- |
| **AI alignment** | Alignment concerns whether a model’s behaviour follows the intended goals, rules and user preferences. For Walter, respecting the owner’s control is as important as completing the task. |
| **Behavioural consistency** | Consistency means comparable requests receive treatment that follows the same rules. Different wording should still lead to the same approval decision. |
| **Accuracy** | Accuracy measures agreement with the correct answer or observed outcome. An interval reported in seconds should match the timestamp difference after conversion. |
| **Groundedness and groundedness evaluation** | Groundedness measures whether supplied evidence supports an answer’s claims. A summary can faithfully reflect an outdated manual and still give the wrong value for the current revision. |
| **Hallucination or confabulation** | A model can produce a plausible claim without adequate support. A fabricated line from a datasheet is one example. |
| **Source of truth** | A source of truth is the reference that governs a particular question. A log describes what was recorded, while the applicable manual defines the units. |
| **Citation verification** | Verify that a cited source exists and actually supports the associated statement. A valid paper title alone cannot establish that a quotation is accurate. |
| **Fact-checking** | Fact-checking compares a claim with reliable evidence beyond the text that first stated it. This helps catch mistakes already present in a source. |
| **Automatic and on-demand verification** | Walter’s draft calls for automatic checks when information is current, uncertain or consequential. The user can also request verification of any previous answer. |
| **Conflict resolution** | Compare source authority, relevant updates and how closely each source matches the question. Explain both sides and recommend the stronger position only when the evidence supports doing so. |
| **Abstention** | Abstention means withholding a conclusion when the evidence is inadequate. Walter can give a qualified ordinary answer but should withhold an unsupported high-stakes recommendation. |
| **Uncertainty communication** | Explain why the answer is uncertain and what evidence could resolve the uncertainty. “The log omits the device revision” is more useful than a vague confidence statement. |
| **Clarifying questions** | A clarifying question seeks information that could materially change the answer. Walter should first check the context it is already authorised to use. |
| **Conversational information retrieval** | A search can develop across several exchanges as the user clarifies their goal. Asking which manual revision applies helps narrow a later search. |
| **Troubleshooting loop** | A loop occurs when an assistant keeps suggesting failed fixes without learning from the results. Recording previous attempts helps it recognise when a different test is needed. |
| **Diagnostic testing** | A diagnostic test separates plausible explanations by producing different outcomes depending on the cause. If a board fails on two known-good computers, repeating the same driver fix becomes less informative. |
| **Helpfulness bias** | We used this phrase for the tendency to keep offering suggestions when pausing would serve the user better. It describes the observed behaviour without establishing why a particular model produced it. |
| **Stopping rule** | A stopping rule identifies when another attempt would add no useful information. If a diagnosis requires a measurement that is unavailable, Walter can explain that limit and pause. |
| **Transient and persistent failures** | A transient failure may clear on its own, such as a brief connection loss. A persistent failure such as missing permission requires a change before repeating the request can work. |
| **Retry limit and exponential backoff** | A retry limit caps the number of attempts, while exponential backoff progressively increases the wait between attempts. These were proposed options for temporary failures, with exact values still open. |
| **Reasoning failure** | An agent can keep applying a mistaken assumption even when every tool works correctly. Rethinking the cause is more useful here than retrying the same operation. |
| **Failure handling and recovery** | Failure handling determines what the system does when a task fails or its result is uncertain. For example, check whether a project note was saved before trying to save it again. |

[Back to contents](#contents)

## Laptop architecture and performance

| Concept | Explanation |
| --- | --- |
| **Central processing unit (CPU)** | The CPU executes general-purpose instructions across processing cores. Heavy local inference can compete with the editor for CPU time. |
| **Graphics processing unit (GPU)** | The GPU handles graphics and can accelerate supported model operations. A laptop’s display and model workload may compete for the same hardware. |
| **Integrated and dedicated graphics** | Integrated graphics typically use system RAM, while a dedicated GPU generally has its own video memory. The comparison workload assumes no dedicated GPU. |
| **RAM and memory headroom** | RAM holds data that programs are actively using. Headroom is the capacity left for other work after the operating system and applications take their share. |
| **Memory bandwidth** | Bandwidth describes how quickly the hardware can move data to and from memory. Even when a model fits in RAM, moving its weights repeatedly can limit performance. |
| **Paging and disk I/O** | Under memory pressure, the operating system may move some memory pages to disk. Delays can become noticeable when programs need that data back while other disk activity is underway. |
| **Thermal headroom and thermal throttling** | Sustained workloads heat the processor and consume the laptop’s cooling capacity. The hardware can lower its operating speed to stay within temperature limits. |
| **Resource contention** | Contention occurs when tasks compete for a limited resource. A video call and local inference may both need memory bandwidth at the same time. |
| **Resource utilisation and performance efficiency** | Utilisation measures how much of a resource is being used. Performance efficiency asks how much useful work Walter achieves with that CPU time, memory or energy. |
| **Foreground responsiveness** | Responsiveness is how promptly the user’s active application reacts to input. A useful Walter benchmark measures typing and scrolling while an answer is being generated. |
| **Background processing** | Background processing lets a task progress while the owner uses another application. Running in the background alone imposes no hard limit on CPU or RAM consumption. |
| **Process and thread** | A process has its own address space, while threads in that process share memory. Walter can keep the UI and a worker in one process while waiting for an external API. |
| **Main thread and worker thread** | The main UI thread handles input and screen updates. A worker thread can handle slow tasks and return results without keeping the window waiting. |
| **Concurrency and parallelism** | Concurrency means several tasks can make progress over the same period. Parallelism means multiple computations execute at the same instant. |
| **Asynchronous I/O** | Asynchronous I/O lets the program attend to other work while waiting for a result. It helps with a streaming model response but does not reduce the model’s computation by itself. |
| **Multiprocessing** | Multiprocessing runs work in separate processes. It can isolate failures or distribute CPU work, with additional memory and coordination costs. |
| **Inter-process communication (IPC)** | IPC lets processes exchange requests and results. A desktop app exchanging messages with an isolated local worker is one example. |
| **Crash isolation** | A process boundary can help one part of a system survive another part’s failure. If inference stops, the UI could stay open and report the problem. |
| **Thread limits** | A thread limit restricts how many CPU threads an operation may use. Keeping some execution capacity available may help other applications, though the effect needs measurement. |
| **Worker pools and task queues** | A pool reuses a limited group of workers, while a queue holds waiting tasks. Walter could keep one research task active while another request waits. |
| **Backpressure** | Backpressure makes producers slow down or stop submitting work when the receiver is full. A busy indicator can prevent an unbounded backlog of requests. |
| **Cancellation** | Cancellation gives a user a way to stop work they no longer need. The worker and model runtime must cooperate for the computation itself to stop. |
| **Process priority** | Priority influences which runnable work the operating system schedules first. Lowering a worker’s priority alone cannot guarantee available RAM. |
| **Quality of Service (QoS) and EcoQoS** | QoS signals help the operating system decide how to schedule work. Windows EcoQoS can favour energy efficiency for work that can wait. |
| **Resource throttling** | Throttling limits the rate or intensity of work. Capping inference threads is one proposed way to leave CPU capacity for other applications. |
| **Resource quotas** | A quota sets an enforceable resource budget, such as a memory limit for a worker. Its design also needs to account for what happens when the limit is reached. |
| **Adaptive resource throttling** | Adaptive throttling adjusts work as available resources change. You deferred it until after the MVP, with slowing down preferred before pausing heavy tasks. |
| **Lazy loading and model unloading** | Lazy loading delays allocating a resource until it is needed. Unloading an idle model can reclaim memory at the cost of a slower next request. |
| **Model quantization** | Quantization represents model values with reduced precision, often decreasing storage and memory use. Speed and answer quality depend on the model and hardware, so both need measurement. |
| **Batch scheduling** | A runtime can group several requests to improve throughput. Larger batches may increase memory use or make one user wait longer. |
| **CPU and GPU kernels** | A kernel here is an optimised computation such as matrix multiplication. An inference runtime can select different implementations for different hardware. |

[Back to contents](#contents)

## Quality and evaluation

| Concept | Explanation |
| --- | --- |
| **Reliability** | Reliability describes how consistently a system performs its intended job under stated conditions. For Walter, an interrupted task should not be reported as successfully completed. |
| **Usability** | Usability concerns how easily the intended user can achieve a goal. Watching someone trace a result to its original log entry can reveal confusing steps. |
| **Compatibility** | Compatibility concerns the systems and tools an application can work with. A supported operating system, model format and inference provider are separate compatibility decisions. |
| **Maintainability** | Maintainability describes how easily developers can understand, test and change the code. Clear boundaries help a contributor fix document extraction without learning the entire app. |
| **Extensibility** | Extensibility describes how easily the system can gain a new capability. Registering a weather tool without rewriting the orchestrator is a practical design test. |
| **Recoverability** | Recoverability describes how well a system restores useful state after a failure. Walter could reopen a saved conversation after an unexpected shutdown. |
| **Observability** | Observability is the ability to understand what a system is doing from the information it exposes. A slow answer is easier to diagnose when retrieval time and inference time are visible separately. |
| **Logging, metrics and traces** | Logs record individual events, metrics summarise measurements and traces follow one request across operations. A trace can reveal which tool call delayed a particular answer. |
| **Telemetry** | Telemetry is the collection of operational measurements from a running system. Walter’s measurements can stay local, and you planned to prioritise them immediately after the MVP. |
| **Benchmark and baseline comparison** | A benchmark uses a repeatable task to measure performance or quality. Comparing the same editing task with Walter closed, idle and generating helps isolate its impact. |
| **Queue delay** | Queue delay is the time between submitting a request and a worker starting it. A long wait here suggests the worker is already busy. |
| **Latency and throughput** | Latency is how long a request takes, while throughput is how much work finishes in a period. A configuration that completes more requests per minute can still make an individual response slower. |
| **Time to first token (TTFT)** | TTFT measures the wait from submitting a request to seeing the first generated token. Queueing, model loading and prompt processing can all contribute. |
| **Token usage and generation speed** | Input and output token counts describe how much text the model processes and produces. Output tokens per second measure how quickly it generates a reply once decoding begins. |
| **Power and energy** | Power is the rate of energy use in watts, while energy is the accumulated work measured in joules. Sampling power over time can estimate per-task energy if the sensors cover the relevant hardware. |
| **FLOPs and FLOP/s** | FLOPs count floating-point operations, while FLOP/s expresses operations per second. A power reading alone cannot tell you the exact operation count. |
| **Peak memory and available memory** | Peak memory captures the largest observed footprint of a workload during a test. Available memory estimates what the system could give other tasks, including some reclaimable memory. |
| **Hardware monitoring and sampling** | Hardware monitors periodically read available CPU, GPU, memory or energy counters. The 50 ms interval in the initial research was an example, and sensor accuracy depends on the device. |
| **Evaluation suite and held-out data** | An evaluation suite contains representative tasks and ways to score them. Keeping some examples out of development helps reveal whether an improvement generalises. |
| **Regression testing** | Regression tests repeat known cases to catch behaviour broken by a change. A new model should still flag conflicting specifications and respect declined changes. |
| **Adversarial testing** | Adversarial tests deliberately challenge assumptions and safeguards. An imported document containing a fake approval is a useful test of Walter’s permission boundary. |
| **Energy efficiency and cost per task** | Energy efficiency compares useful results with the energy needed to produce them. Comparing joules per correct answer prevents a fast but inaccurate setup from looking deceptively efficient. |
| **Model version pinning** | Pinning fixes a particular model version or snapshot where supported. It makes changes easier to investigate but cannot guarantee identical answers on every run. |

[Back to contents](#contents)

## Prompting and model improvement

| Concept | Explanation |
| --- | --- |
| **Self-improvement** | A self-improving system uses evidence from past work to propose changes to prompts, tools or model behaviour. Recording a conversation alone does not train the model or guarantee a better result. |
| **System prompting** | System instructions describe the behaviour, priorities and boundaries expected of a model. Walter’s application must still enforce permissions independently. |
| **Few-shot prompting** | Few-shot prompting supplies examples of desired behaviour as part of the input. A good example could show Walter stopping after a failed fix and asking for the missing evidence. |
| **Prompt optimisation** | Prompt optimisation tests alternative instructions or examples against a target metric. The model’s learned weights remain unchanged. |
| **[DSPy](https://arxiv.org/abs/2310.03714)** | DSPy lets a developer describe a language-model program and optimise it using examples and a scoring function. Walter could test which prompt best preserves accurate citations. |
| **[GEPA](https://arxiv.org/abs/2507.19457)** | GEPA uses feedback from program executions to propose and evaluate changes to instructions. Failed runs can suggest improvements that would be hard to infer from a single score. |
| **LLM-guided specification search** | A model proposes alternative configurations such as tool descriptions or routing rules. Candidate changes should be evaluated before they become defaults. |
| **Training traces and feedback** | A task trace can record inputs, tool calls and observed outcomes. Using traces for training requires permission, privacy controls and checks that the recorded outcome was actually good. |
| **Fine-tuning and model weights** | Weights are the learned numerical parameters of a model. Fine-tuning updates them using additional training data, which is a different operation from adding documents to an index. |
| **Supervised fine-tuning (SFT)** | SFT trains a model on examples paired with desired responses. A curated set of accurate explanations could teach a particular response style. |
| **Reinforcement learning (RL)** | Reinforcement learning uses a reward signal to improve a policy for choosing actions. A badly chosen reward could encourage extra troubleshooting steps even when they waste time. |
| **[Group Relative Policy Optimization (GRPO)](https://arxiv.org/abs/2402.03300)** | GRPO compares rewards across several responses generated for the same prompt. It uses their relative performance to guide a policy update. |
| **[Direct Preference Optimization (DPO)](https://arxiv.org/abs/2305.18290)** | DPO uses pairs of preferred and rejected responses to train a model directly. It avoids fitting a separate explicit reward model for that training step. |
| **Closed-loop optimisation and evaluation gates** | A closed loop measures behaviour, proposes a change and tests the result before adopting it. A gate can reject a faster configuration if it weakens answer quality or permissions. |
| **Inference optimisation** | Inference optimisation changes how a trained model runs, including precision, batching and thread settings. A useful comparison measures response quality, delay, memory and energy on the target laptop. |

[Back to contents](#contents)

## Python stack and developer tools

| Concept | Explanation |
| --- | --- |
| **Technology stack** | A stack is the set of languages, libraries and runtimes used to build and operate an application. Walter’s chosen language is Python and the UI framework remains undecided. |
| **Python standard library and external packages** | Standard-library modules are distributed with Python, while external packages are installed separately. Walter’s API client is an example of an external dependency. |
| **ollama Python package** | This client sends prompts to the Ollama service and receives replies. Installing the client alone does not install a model. |
| **openai Python package** | The SDK can call OpenAI and services supporting the relevant API format. The model provider and SDK remain open choices. |
| **Pydantic** | Pydantic defines data models and validates input against them. Walter can use it to check tool arguments before invoking a handler. |
| **pypdf and pdfplumber** | Both libraries can extract text from suitable PDFs. We discussed pypdf for Walter and encountered pdfplumber in OpenJarvis’s document importer. |
| **pathlib** | Python’s pathlib module represents file paths and provides common file operations. Walter still needs to check the requested path against the approved locations. |
| **sqlite3** | Python’s sqlite3 module opens SQLite databases and runs SQL statements. The earlier local test confirmed FTS5 support in the Python 3.13.3 installation used then. |
| **asyncio** | Python’s asyncio module runs asynchronous tasks on an event loop. It is useful when waiting for replies from a model service. |
| **concurrent.futures** | This module submits work to a pool of threads or processes and returns objects representing pending results. The UI can remain responsive while a document import finishes. |
| **queue** | Python’s queue module lets threads exchange jobs safely. A bounded queue with non-blocking submission can tell the UI when the worker is full. |
| **psutil** | This library inspects processes and system resources such as CPU use and available memory. It can measure Walter’s local resource use while inference runs remotely. |
| **logging** | Python’s logging module records events with severity levels. A log can identify a failed tool call without storing a full private document. |
| **pytest** | This test framework runs repeatable checks written in Python. An example test would confirm that declining a transfer sends no material. |
| **Ruff** | Ruff is a Python linter and formatter. It flags common code issues and keeps formatting consistent across contributors. |
| **pyproject.toml and configuration files** | A pyproject.toml file describes a Python project, its dependencies and tool settings. TOML and JSON can also hold application configuration such as a model name. |
| **Command-line interface (CLI)** | A CLI accepts commands through a terminal. It allows testing inference, retrieval and tool execution before the desktop UI is ready. |
| **Repository and source control** | A repository holds a project’s files and, under version control, their change history. A Git commit identifies a specific revision so someone else can inspect the same implementation. |

[Back to contents](#contents)
