# Capstone — Observable operations assistant with Kafka

**Purpose:** integrate the course in a constrained, explainable portfolio demonstration.

## Scenario and safety boundary

An analyst asks a question about fictional operations guidance while a Kafka stream supplies synthetic operational events that can update a local, non-sensitive status summary. The assistant retrieves approved synthetic documents and cites them. It does not authorize transactions, make fraud decisions, contact customers, alter real systems, or represent Visa policy.

Use fabricated entities and values only. Do not upload workplace information or real payment/customer data to model providers, local dashboards, repositories, traces, or notebooks.

## Target architecture

```text
Synthetic event generator
    -> Kafka topic (versioned events, stable key)
    -> validated, idempotent consumer
    -> local operational summary store

Synthetic documents
    -> ingestion / chunking / embeddings
    -> vector or hybrid retrieval
Analyst question
    -> validated API -> bounded LangGraph
    -> retrieval -> evidence assessment
    -> cited answer OR abstention / clarification

API, graph, retrieval, consumer
    -> traces + safe metrics + structured redacted logs
    -> evaluation report + local dashboard
```

## Build milestones

### 1. Contracts and vertical slice

- Define versioned event, document, question, answer, and API error schemas.
- Run a key-free vertical slice: question -> lexical retrieval -> cited response/abstention.
- Add tests before adding model calls.

### 2. Retrieval quality

- Add ingestion, chunking, metadata filtering, embeddings, and optional hybrid retrieval.
- Create 20–40 evaluation questions: exact terms, paraphrase, ambiguity, no-answer, access-filter, stale version, and injection cases.
- Measure Recall@k, citation correctness, abstention correctness, and latency. Tune one variable at a time.

### 3. LangGraph workflow

- Add explicit validation, retrieval, evidence assessment, answer, clarification, and abstention nodes.
- Bound loops and deadlines; checkpoint only the minimal non-sensitive state.
- Add a human approval interrupt before any simulated state-changing action.

### 4. Kafka integration

- Generate synthetic versioned events; consume with a stable key and explicit consumer group.
- Make processing idempotent; add replay, bounded retries, and dead-letter handling.
- Expose lag and processing errors. Keep LLM generation out of the synchronous consumer path; if needed, enqueue a bounded downstream task.

### 5. Observability and hardening

- Trace API, graph, retrieval, and Kafka processing stages.
- Export latency, errors, token usage, retrieval-empty rate, and lag without raw prompt/document values.
- Test timeouts, malformed input, provider failure, poisoned document, duplicate event, restart, and stale index.
- Write a short threat model, data-retention note, cost/latency budget, and known-limitations list.

## Definition of done

- One-command/key-free local demonstration for synthetic data, using the root `.venv`.
- Tests for core contracts, retrieval, routing, idempotency, and failure handling.
- A short demo script shows a cited answer, an abstention, a graph route, Kafka replay, and a trace/metric.
- Evaluation results identify model, prompt, index, corpus, and retrieval configuration versions.
- Documentation says what the prototype does not do, how to run it safely, and what would be required before production.

## Demo sequence (5–7 minutes)

1. Show the architecture and synthetic-data boundary.
2. Ask one answerable and one unanswerable question; inspect citations and abstention.
3. Show a metadata filter and a rejected injection attempt.
4. Publish duplicate and malformed synthetic Kafka events; show idempotency and dead-letter handling.
5. Inspect a trace and metrics; explain one measured limitation and next improvement.

## Suggested project structure

```text
src/
  api/
  ingestion/
  retrieval/
  workflow/
  streaming/
  observability/
tests/
data/synthetic/
docs/
README.md
```

These are suggested source folders for the capstone implementation, not separate Python environments or package manifests.
