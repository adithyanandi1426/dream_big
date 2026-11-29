# Lab 4 — RAG, embeddings, and database choice

**Time:** 10–16 hours. **Goal:** implement and measure retrieval before trusting generated answers.

## Build

Use the fictional policy documents in `projects/01-rag-knowledge-assistant/README.md` to create a small, versioned corpus. Keep all data synthetic.

1. Define a document schema with stable document ID, version, title, source, access label, and text.
2. Implement deterministic ingestion: normalization, duplicate handling, chunking, metadata preservation, and an index version. Re-running ingestion must not duplicate records.
3. Build a small evaluation set containing answerable, unanswerable, exact-term, paraphrased, and access-filtered questions with expected source IDs.
4. Implement lexical baseline retrieval first. Add embedding retrieval using Sentence Transformers when dependencies/model downloads are available; provide a lexical-only test path.
5. Compare chunk sizes, overlap, top-k, and metadata filters. Report Recall@k and inspect false positives. Do not compare raw vector scores across incompatible models.
6. Produce answers only from retrieved chunks, include citations from the retrieved source IDs, and abstain when evidence is insufficient.
7. Document how the schema would map to PostgreSQL + pgvector and separately to Qdrant. Use the actual database services only when available; the core lab must run on local fixtures.
8. Add an injection/poisoned-document fixture and a test ensuring its instructions do not override the application's task.

## Completion evidence

- A repeatable evaluation command prints retrieval metrics and corpus/index version.
- The report includes baseline and at least one measured change.
- A source filter is enforced before evidence is sent to the model.
- Every answer citation resolves to a retrieved chunk; unanswerable cases do not invent a source.

## Stretch

Add reranking; compare hybrid lexical/vector retrieval; model deletion and re-indexing; benchmark index build time and query latency.
