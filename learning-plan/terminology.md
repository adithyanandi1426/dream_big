# GenAI, data, and streaming terminology

A working glossary with the engineering meaning, why it matters, and the common mistake to avoid.

For a visual, searchable guide with examples, engineering use cases, and STAR interview practice, open the [AI & GenAI HTML field guide](terminology.html). To see the recommended sequence and what to learn next, open the [visual learning mind map](mind-map.html).

## Python and service foundations

| Term | Technical meaning and why it matters | Common trap |
|---|---|---|
| Virtual environment (`venv`) | Isolated Python interpreter/package directory for a project. This course has exactly one: root `.venv`. | Activating an unrelated interpreter or creating one inside every lab. |
| Type hint | Static-analysis metadata for expected Python values; useful for contracts and editor feedback. | Assuming annotations validate incoming JSON at runtime. Use Pydantic or explicit validation at boundaries. |
| Iterable / iterator / generator | An iterable can provide an iterator; an iterator yields values; a generator produces values lazily. Useful for large event streams. | Converting a large stream to a list and exhausting memory. |
| `async` / `await` | Cooperative concurrency for I/O-bound work. The event loop schedules tasks while they await I/O. | Calling blocking I/O inside async code or expecting CPU-bound tasks to speed up. |
| Idempotency | Repeating an operation with the same identity does not cause an additional unintended effect. | Assuming retries are safe without a stable idempotency key and deduplication policy. |
| Boundary validation | Parse and validate untrusted data when it enters a system. | Trusting a model, broker, file, or HTTP client because it is “internal.” |

## LLM and prompt concepts

| Term | Technical meaning and why it matters | Common trap |
|---|---|---|
| Token | Model-specific unit of text/code processed by the model; not identical to a word or character. Drives context and usage budgets. | Estimating limits by word count. |
| Context window | Maximum input-plus-output context supported by a model invocation (exact accounting is model-specific). | Assuming a long document can be passed intact or that more context is always better. |
| Inference | Running a trained model to produce an output from an input. Runtime settings affect latency, behavior, and cost. | Treating a plausible completion as verified fact. |
| Temperature / `top_p` | Sampling controls affecting output distribution and diversity. Provider semantics can differ. | Using high randomness for deterministic extraction or claiming low temperature guarantees correctness. |
| System/developer/user message | Distinct message roles in a chat request; role support and precedence are provider-specific. | Treating role instructions as a security boundary against prompt injection. |
| Structured output | Constraining/validating a response to a schema (often JSON or tool arguments). | Assuming valid JSON is truthful, complete, or safe to execute. |
| Tool/function calling | Model proposes a typed tool invocation; application validates and decides whether to execute it. | Believing the model itself safely executed the tool or authorizing arbitrary arguments. |
| Hallucination | Fluent content unsupported by reliable evidence or correct reasoning. | Trying to eliminate it solely by adding “be accurate” to a prompt. |
| Prompt injection | Untrusted input attempts to override instructions or cause unsafe tool use/data disclosure. | Assuming retrieved documents or user text are trusted instructions. |
| Transformer / attention | Neural-network architecture and mechanism used by many modern language models to process token relationships. | Believing an architectural overview alone explains a specific model's behavior or guarantees. |
| Multimodal model | Model that can accept or generate more than one modality, such as text, image, audio, or video, subject to model-specific limits. | Assuming every model supports every modality or that image/audio input has no privacy implications. |
| Guardrail | A collection of validation, permissions, policy checks, constraints, and review steps around a model workflow. | Treating a prompt-only rule as a complete control. |
| Fine-tuning / LoRA | Fine-tuning adapts model weights; LoRA is a parameter-efficient adaptation technique that trains a smaller set of parameters. | Using fine-tuning to inject frequently changing knowledge that should be retrieved, or skipping evaluation/data-rights review. |
| Model Context Protocol (MCP) | Protocol for connecting AI applications with external tools and data sources through MCP servers. | Treating a connected server as automatically trusted; review permissions, tool scope, input validation, and data exposure. |
| Model temperature nondeterminism | Outputs can vary across calls due to sampling, provider updates, serving, and other factors. | Expecting exact string snapshots to be stable across model versions. |

## Embeddings, retrieval, and RAG

| Term | Technical meaning and why it matters | Common trap |
|---|---|---|
| Embedding | Numeric vector representing text under a specific embedding model. Similarity can support semantic retrieval. | Treating vectors as universal meanings or comparing vectors from incompatible models. |
| Vector dimension | Number of components in an embedding. Store schema and index must match the model output. | Changing embedding model without versioning/re-embedding indexed content. |
| Similarity metric | Vector comparison such as cosine similarity or dot product; index configuration and normalization affect interpretation. | Comparing raw scores across different metrics/models as if the scores had the same meaning. |
| Chunk | Indexed text segment with source metadata. Chunk boundaries influence both recall and context quality. | Choosing arbitrary chunk length without an evaluation set. |
| Overlap | Repeated text shared by adjacent chunks to preserve boundary context. | Excessive overlap that duplicates content, increases cost, and biases results. |
| Metadata filter | Constraint such as document type, date, tenant, or access label applied to retrieval. | Applying access checks only in the prompt rather than enforcing them in retrieval. |
| Top-k | Number of candidates returned by retrieval. | Assuming increasing k always improves answer quality; excess context can dilute evidence. |
| Reranker | Model/component that re-scores retrieved candidates for relevance after initial retrieval. | Using it to compensate for missing, stale, or unauthorized source data. |
| BM25 / lexical search | Keyword-based ranking based on term frequencies and document statistics. | Assuming vector search replaces exact identifiers, codes, and rare terms. |
| Hybrid retrieval | Combines lexical and vector signals, sometimes with a fusion strategy. | Combining raw scores without calibration/fusion rationale. |
| RAG | Retrieve relevant source evidence and use it as model context to produce a grounded response. | Assuming RAG guarantees truth, fresh data, or correct citations. |
| Citation / provenance | Link between an answer claim and its source chunk/document/version. | Emitting citations that were not actually present in retrieved context. |
| Recall@k | Fraction of relevant evidence found among the top `k` retrieved items. | Using answer fluency as a proxy for retrieval recall. |
| Groundedness | Degree to which answer claims are supported by provided/retrieved evidence. | Relying only on an LLM judge without calibration or human checks. |
| pgvector | PostgreSQL extension for storing/indexing vectors alongside relational data. | Ignoring index choice, filters, query plans, and operational database tuning. |
| Qdrant | Vector database with vector search and payload filtering capabilities. | Assuming a vector database removes the need to model access controls and metadata. |

## Frameworks and workflows

| Term | Technical meaning and why it matters | Common trap |
|---|---|---|
| LangChain Runnable | Composable interface for model/prompt/parser and other runnable components, including sync/async/streaming patterns. | Hiding basic control flow in abstractions you cannot trace or test. |
| Output parser | Converts model output to a structured application value, often with validation. | Treating parsing success as semantic correctness. |
| LangGraph state | Explicit data passed through a graph workflow; should be typed and minimal. | Putting secrets, huge documents, or unbounded conversation history into persistent state. |
| Node / edge | A node performs a step; edges define the next step, optionally with conditional routing. | Building unbounded loops without iteration or time limits. |
| Checkpoint | Persisted graph state enabling continuation/recovery for a thread/workflow. | Assuming checkpointing automatically makes external side effects exactly-once. |
| Human-in-the-loop | Human reviews/approves a proposed action or workflow continuation. | Using approval as a substitute for validating inputs and enforcing permissions. |
| Agent | A model-directed loop that can select tools/actions, typically within defined constraints. | Giving an agent broad, irreversible tools and unlimited iterations. |

## Evaluation and operations

| Term | Technical meaning and why it matters | Common trap |
|---|---|---|
| Offline evaluation set | Versioned examples with expected evidence/labels used to compare changes reproducibly. | Tuning against only the demo examples. |
| Regression test | Check that known behavior remains acceptable after a code, prompt, model, or index change. | Ignoring model/index version as part of the test context. |
| Trace | Correlated record of spans showing a request's path through components. | Logging full prompts/results with secrets or sensitive content. |
| Span | Timed/annotated operation within a trace, such as retrieval or model invocation. | Recording high-cardinality or sensitive attributes without need. |
| Metrics | Aggregated numeric measures over time: latency, errors, token use, cost, queue lag, quality. | Relying on logs alone or using unbounded labels like raw user IDs. |
| Observability | Ability to infer internal behavior from traces, metrics, and appropriately controlled logs. | Collecting more data without answering operational questions or privacy review. |
| SLI / SLO | Service indicator (measured behavior) and objective (target) over a defined window. | Promising a target before measuring baseline and dependencies. |
| p95 latency | Value below which 95% of observed request durations fall in a given window. | Looking only at average latency and hiding slow-tail requests. |
| Drift | Change over time in input, retrieval, model, or output distributions/quality. | Assuming a once-passing evaluation stays representative forever. |
| Redaction / minimization | Remove or avoid collecting sensitive values beyond operational need. | Assuming private logs are safe to store indefinitely. |

## Kafka and streaming

| Term | Technical meaning and why it matters | Common trap |
|---|---|---|
| Topic | Named stream of records divided into partitions. | Treating a topic as one globally ordered queue. |
| Partition | Ordered log segment; ordering is maintained within a partition. | Expecting global order across partitions. |
| Record key | Routing/identity value often used to select a partition. | Choosing a key that causes skew or does not preserve the needed entity ordering. |
| Offset | Position of a record within one partition. Consumers track progress with offsets. | Committing progress before durable processing and losing records on failure. |
| Consumer group | Consumers cooperate to process a topic's partitions; a partition is assigned to one group member at a time. | Expecting more useful parallelism than the partition count supports. |
| Rebalance | Reassignment of partitions when group membership/assignment changes. | Ignoring duplicate processing, pauses, and state handling during rebalances. |
| At-least-once | Records may be delivered again; consumer processing must tolerate duplicates. | Assuming one delivery because a producer sent once. |
| Idempotent producer | Kafka producer mode that reduces duplicates from producer retries under its guarantees. | Confusing producer idempotence with exactly-once behavior across arbitrary databases/services. |
| Exactly-once semantics | Kafka transaction/processing guarantees within supported Kafka boundaries and configuration. | Claiming end-to-end exactly-once across external side effects without a coordinated design. |
| Consumer lag | Difference between a partition's latest position and a consumer's committed/processed position. | Monitoring process health but not whether it is keeping up. |
| Dead-letter topic (DLT) | Separate destination for records that cannot be processed after defined handling. | Sending poison events to DLT without retaining reason, source identity, or replay process. |
| Schema evolution | Controlled change to event structure while producers/consumers coexist across versions. | Renaming/removing fields without compatibility rules and rollout planning. |
| Back-pressure | Limiting incoming work or downstream requests when a consumer cannot keep up. | Buffering indefinitely or allowing LLM latency to exhaust memory/threads. |
