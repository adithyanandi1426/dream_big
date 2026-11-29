# Lab 6 — Evaluation and observability

**Time:** 8–12 hours. **Goal:** separate system quality from runtime health and collect only useful, safe telemetry.

## Build

1. Version the RAG question/evidence set from Lab 4 and capture the model, embedding, prompt, corpus, and retrieval configuration alongside each run.
2. Calculate Recall@k for retrieval. Add exact citation correctness and simple groundedness checks; manually review a sample.
3. Add a regression comparison for two chunk/retrieval configurations. Record the cases that changed and inspect them, not just the aggregate score.
4. Instrument synthetic request stages with OpenTelemetry spans: validation, retrieval, model call, and response validation. Add request correlation and duration.
5. Export safe counters/histograms with Prometheus client: request count, error category, latency, token totals, and retrieval-empty count.
6. Use bounded-cardinality labels. Never label metrics with raw user IDs, question text, source text, or secrets.
7. Add tests asserting that raw prompts, API keys, and synthetic identity fields do not appear in captured logs/attributes.
8. Write an operations note with alert candidates: p95 latency, error rate, timeout rate, token/cost budget, retrieval-empty rate, and—when Kafka is used—consumer lag.

## Completion evidence

- One trace shows stages and timings without storing prompt/answer content.
- The evaluation report is reproducible and includes version identifiers.
- You can explain a quality regression separately from a latency regression.

## Stretch

Inject retrieval slowdown and a provider timeout. Demonstrate which metric/trace identifies each failure and how the system returns a bounded, explicit error.
