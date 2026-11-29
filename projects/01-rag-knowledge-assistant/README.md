# Project 1 — Synthetic operations knowledge assistant

**Purpose:** deliver the first end-to-end RAG application without an agent framework or Kafka dependency.

## User story

A support analyst asks a question about a small collection of fictional operational policies and receives a concise, evidence-backed answer—or a clear abstention when the corpus does not support one.

## Scope and constraints

- Create 12–20 short, fictional policy documents. Include overlapping topics, version dates, and a few documents that should not be visible under a restricted access label.
- Use no real Visa, customer, merchant, cardholder, or payment data. This is a learning simulation, not an official Visa policy assistant.
- Provide lexical retrieval as a deterministic baseline and optional local embeddings. Document the PostgreSQL + pgvector and Qdrant data models; choose one only if a local service is available.
- Keep provider APIs optional. A fake model must support tests and a key-free demo.

## Implementation sequence

1. Define document, chunk, question, retrieval result, and answer schemas.
2. Add deterministic ingestion with stable IDs, version metadata, chunking, deduplication, and an explicit re-index workflow.
3. Implement lexical baseline, then optional dense/hybrid retrieval.
4. Add metadata/access filtering before context construction.
5. Produce concise answers with source IDs and abstain on low evidence.
6. Build a versioned evaluation set and report Recall@k, citation accuracy, abstention correctness, and sample latency.
7. Add unit tests for injection text, stale versions, missing evidence, and filter isolation.

## Definition of done

- A new developer can run the key-free demo using root `.venv`.
- Tests cover ingestion idempotency, filters, citations, abstention, and malformed inputs.
- The evaluation report names corpus and configuration versions and shows at least one measured comparison.
- README or demo notes explain limitations, data boundaries, and store trade-offs.

## Suggested layout inside this project

```text
src/
tests/
data/synthetic/
README.md
```

Use the root `.venv`; this project must not have a `venv` directory or independent requirements file.
