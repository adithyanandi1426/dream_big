# The roadmap

## The outcome

By the end, you should be able to explain and build a small production-minded GenAI service: ingest synthetic operational documents, retrieve relevant evidence, return validated answers with citations, route multi-step work with LangGraph, observe quality and runtime behavior, and consume synthetic events through Kafka. You should also be able to explain where the design fails and how you would test, secure, and operate it.

This is a broad learning roadmap, not a promise of employment or a statement of any employer's internal requirements. Visa is the career context; the curriculum uses synthetic payment-operations examples and does not assume access to Visa systems, data, or specifications.

## Choose a pace

These are three schedules for the same sequence and outcomes. Choose the column that fits real weekly availability; the aggressive schedule assumes focused full-time study, not a casual evening routine.

| Learning block and evidence | Aggressive: 16 weeks | Medium: 24 weeks | Steady: 36 weeks |
|---|---:|---:|---:|
| 0. Orientation, tooling, diagnostic | Week 1 | Weeks 1–2 | Weeks 1–2 |
| 1. Python refresher for a Java developer | Weeks 1–2 | Weeks 3–5 | Weeks 3–7 |
| 2. LLM concepts, model APIs, prompting | Weeks 3–4 | Weeks 6–8 | Weeks 8–12 |
| 3. LangChain composition and tool use | Week 5 | Weeks 9–10 | Weeks 13–15 |
| 4. RAG, embeddings, vector/hybrid search, databases | Weeks 6–8 | Weeks 11–14 | Weeks 16–21 |
| 5. LangGraph and durable workflows | Weeks 9–10 | Weeks 15–17 | Weeks 22–26 |
| 6. Evaluation, safety, monitoring, observability | Weeks 11–12 | Weeks 18–20 | Weeks 27–30 |
| 7. Kafka and event-driven processing | Weeks 13–14 | Weeks 21–22 | Weeks 31–33 |
| 8. Integrated capstone, hardening, demo | Weeks 15–16 | Weeks 23–24 | Weeks 34–36 |

**Time assumptions:** aggressive = approximately 25–30 focused hours/week; medium = 12–16 hours/week; steady = 7–9 hours/week. These are planning estimates, not deadlines. If a week's exit evidence is not met, carry the work forward instead of skipping fundamentals.

## How to study each block

For each topic: (1) read the official reference, (2) implement the lab without copying a finished solution, (3) write tests for edge cases, (4) explain the trade-offs in your own words, and (5) record a short evidence note: what works, what failed, measured result, and next question. A passing demo is not evidence of retrieval or answer quality by itself.

### Read technical material efficiently

- Start with a concrete question and a timebox (usually 20–30 minutes); skim the page outline and examples before reading linearly.
- Read concepts and API contracts before implementation details. Follow one official quickstart end-to-end, then consult reference docs for the specific behavior your lab needs.
- Keep a one-page note per block: terms, one minimal working example, assumptions, failure modes, and links to the relevant official pages. Avoid rewriting entire docs into notes.
- Verify snippets against the installed package version; documentation examples may target a newer release. Record the version and date with any copied experiment.
- After reading, close the page and explain the idea from memory; then test that explanation by implementing a small example and checking an edge case.
- Stop browsing when the learning objective is met. Put unresolved questions in a backlog and return to them only when they block a lab or project.

## Detailed sequence and exit criteria

### Block 0 — Orientation and diagnostic

- Set up Python 3.11/3.12, Git, an editor, the single root `.venv`, and `requirements.txt`.
- Run a short diagnostic: parse JSON, write a typed function, add a pytest test, and explain a Java-to-Python difference you discovered.
- Learn to use a terminal, virtual environment, environment variables, and a lockfile strategy for a real deployment.
- **Exit evidence:** interpreter path points inside this repository's `.venv`; tests run; no secrets are committed.

### Block 1 — Fast Python refresher (highest priority early)

Refresh just enough Python to build maintainable services; do not spend weeks relearning Java concepts.

- **Core language:** names and object references; mutability; `None`; truthiness; comprehensions; unpacking; f-strings; exceptions; context managers; modules and imports.
- **Collections and iteration:** dict/set/list/tuple trade-offs; iterables versus iterators; generators and `yield`; `enumerate`, `zip`, sorting keys; avoid eager materialization for large inputs.
- **Design:** functions as values, closures, decorators, dataclasses, protocols, composition, dependency injection, and when a class is useful. Compare Python duck typing with Java interfaces without forcing Java patterns into Python.
- **Types:** annotations, unions, generics, `TypedDict`, `Protocol`, Pydantic validation at external boundaries. Understand that type hints do not validate runtime values by themselves.
- **I/O and services:** `pathlib`, JSON, CSV, HTTP with `httpx`, config through environment variables, structured logging, timeouts, retries with limits.
- **Concurrency:** async/await and `asyncio` for I/O-bound work; threads/processes at a high level; cancellation, timeouts, back-pressure, and why CPU-bound work does not become faster just by using `async`.
- **Engineering:** `pytest`, fixtures, parametrization, mocking only at boundaries, Ruff, mypy, virtual environments, packaging basics, Git, reproducibility.
- **Exit evidence:** complete the Python refresher lab; parse a stream of JSON events into validated models; test empty/malformed/large input; write a short explanation of generator memory behavior and async cancellation.

### Block 2 — LLM fundamentals and model APIs

- Distinguish a language model from an application, a chat API, a tool, and an agent loop.
- Study tokenization, token budgets, context windows, pretraining/instruction tuning, inference, sampling (`temperature`, `top_p`), latency, throughput, rate limits, and nondeterminism.
- Understand system/developer/user messages, prompt injection, refusal behavior, structured output, function/tool calling, and what is not guaranteed by a prompt.
- Learn the Transformer/attention concepts needed to reason about token-by-token generation and context—not the math required to train a foundation model. Survey multimodal inputs (image/audio) and model context protocols (MCP) as integration concepts; validate servers, tools, and data permissions before connecting them.
- Understand fine-tuning and parameter-efficient methods such as LoRA at a conceptual level; compare them with prompting and RAG. Do not fine-tune until the task, data rights, evaluation, and operational case justify it.
- Measure input/output tokens, latency, errors, cost estimates, truncation, and retries; bound output size and retry count.
- Compare hosted APIs and local/open-weight inference at the level of data control, quality, cost, latency, hardware, and operational burden. Never send sensitive data to an unapproved provider.
- **Exit evidence:** API lab produces validated JSON for a fixed task; a deterministic fake path works without a key; malformed output, timeout, and rate-limit behavior are tested.

### Block 3 — LangChain foundations

- Learn the current Runnable/composition model, prompt templates, chat models, output parsers, and explicit input/output schemas.
- Trace a request through a chain; understand sync/async calls, streaming, callbacks, and where errors propagate.
- Use tools/function calling with narrow schemas, least privilege, argument validation, and explicit tool-result handling.
- Build one small pipeline with a fake model first and a provider-backed model optionally. Keep business logic independently testable.
- **Exit evidence:** tests verify prompt variables, output schema, failure behavior, and that unauthorized tool arguments are rejected.

### Block 4 — RAG, embeddings, and data stores

- **Data preparation:** source inventory, parsing, normalization, deduplication, access metadata, versioning, and incremental re-indexing.
- **Chunking:** fixed-size and recursive strategies; overlap; semantic boundaries; metadata; parent/child retrieval. Tune against measured questions, not intuition alone.
- **Embeddings:** vector representation, model choice, dimensions, normalization, semantic similarity, domain mismatch, embedding versioning, and re-embedding.
- **Retrieval:** cosine/dot-product/distance concepts; top-k; metadata filters; lexical BM25; hybrid retrieval; reranking; score thresholds; query rewriting; context assembly.
- **Stores:** PostgreSQL plus pgvector for relational metadata and vectors; Qdrant as a purpose-built vector database; SQLite/JSON for tiny experiments. Compare operational footprint, filtering, indexing, backups, consistency, and scaling.
- **RAG:** retrieve before generation; cite source IDs; refuse or qualify when evidence is insufficient; separate trusted instructions from retrieved text; defend against poisoned/injected documents.
- **Exit evidence:** build a local RAG evaluation set; report retrieval hit rate/Recall@k and groundedness/citation checks; demonstrate how chunk size, top-k, and filters change measured results.

### Block 5 — LangGraph and controlled agentic workflows

- Represent state as a typed, deliberately small schema; define nodes as units of work and edges as explicit transitions.
- Add conditional routing, bounded loops, retry rules, error branches, and a terminal condition.
- Understand checkpointing, thread/session identity, persistence choices, replay, idempotency, and what happens after a process restart.
- Use human approval for consequential actions; make side effects explicit and separate model recommendations from execution.
- Avoid an unconstrained “agent that can do anything.” Set tool allowlists, iteration limits, deadlines, and output validation.
- **Exit evidence:** implement a graph with retrieve → assess evidence → answer or ask for clarification; test both routes, checkpoint/resume, loop limit, and tool failure.

### Block 6 — Evaluation, safety, monitoring, and observability

- Create a versioned test set with representative, unanswerable, ambiguous, adversarial, and regression cases.
- **Retrieval metrics:** Recall@k, precision@k, MRR/NDCG where useful. **Generation metrics:** factual support/groundedness, answer relevance, citation accuracy, refusal correctness, and human review.
- Treat LLM-as-judge as a fallible signal; calibrate it against human labels and do not use it as the sole gate for high-impact decisions.
- Trace a request across ingestion, retrieval, model call, graph nodes, and tools. Capture durations, status, token counts, model/deployment ID, retrieval IDs/scores, and sanitized error categories.
- Build dashboards/alerts around latency percentiles, errors, timeouts, token/cost budgets, retrieval-empty rate, queue lag, consumer failures, and evaluation regressions.
- **Privacy and safety:** redact/minimize telemetry, control retention/access, never log secrets or raw sensitive prompts, sanitize retrieved content, and test prompt injection and data leakage.
- **Exit evidence:** run a baseline versus changed retrieval experiment; inspect a trace end-to-end; explain a latency spike and a quality regression using separate evidence.

### Block 7 — Kafka and streaming fundamentals

- Understand brokers, topics, partitions, replication, records, keys, offsets, retention, consumer groups, and rebalancing.
- Use keys to reason about per-entity ordering and partition distribution; never assume total ordering across partitions.
- Study producer acknowledgements, idempotence, retries, consumer offset commits, at-least-once delivery, duplicates, idempotent handlers, and the practical limits/meaning of “exactly once.”
- Learn schema evolution and compatibility with JSON/Avro/Protobuf and a schema registry conceptually; validate an event contract before processing.
- Handle poison records with bounded retries and a dead-letter topic; monitor lag; design replayable consumers and avoid coupling a consumer to an LLM call's variable latency.
- **Exit evidence:** run producer/consumer against a local Kafka-compatible broker or managed sandbox; demonstrate key-based ordering, duplicate-safe processing, restart/replay, and a poison-event path.

### Block 8 — Integrated capstone and interview-ready demonstration

Build the defined capstone in [the project guide](../projects/03-capstone-payment-operations-assistant/README.md). Keep the scope small enough to finish; prioritize reliability, evaluation, and explanation over more features.

- Deliver a readable architecture diagram or text diagram, setup steps, synthetic fixtures, tests, and a short demo script.
- Demonstrate end-to-end data flow, RAG citations, abstention, graph routes, Kafka replay, dashboard/trace evidence, and failure recovery.
- Document known limitations, threat model, data boundaries, cost/latency considerations, and next improvement based on a measured result.
- **Exit evidence:** another developer can run the demo with the root environment and synthetic data; core checks pass without a paid API key; optional provider integration is explicitly configured.

## Weekly cadence

For a typical week: 20% reading, 60% coding/testing, 10% measurement, 10% written explanation/review. Use short spaced-repetition notes for terminology. Keep one backlog of questions; resolve the question that blocks the next lab before collecting more links.

## Readiness checklist

- [ ] Can explain Python async I/O, generators, runtime validation, and the single-environment setup.
- [ ] Can describe model limits and validate structured output rather than trusting generated text.
- [ ] Can measure retrieval separately from generation and cite source evidence.
- [ ] Can explain vector versus lexical/hybrid search and choose a store with explicit trade-offs.
- [ ] Can build a bounded LangGraph workflow with checkpoint and human-approval boundaries.
- [ ] Can trace a request and monitor quality, latency, errors, cost, and privacy without leaking sensitive content.
- [ ] Can explain Kafka partition ordering, consumer offsets, duplicate handling, replay, and schema evolution.
- [ ] Can run and explain the capstone, its tests, its limitations, and its failure paths.

## Go to

- [Environment setup](setup.md)
- [Terminology reference](terminology.md)
- [Interactive AI & GenAI HTML field guide](terminology.html)
- [Visual learning mind map](mind-map.html)
- [Curated official resources](resources.md)
- [Labs](../labs/)
- [Projects](../projects/)
- [Progress tracker](../progress.html)
