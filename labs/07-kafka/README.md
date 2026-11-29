# Lab 7 — Kafka event processing

**Time:** 8–12 hours. **Goal:** build a replayable, duplicate-safe event consumer and understand its guarantees.

## Build

Use `confluent-kafka` from the root `.venv` and a local Kafka-compatible broker or an approved sandbox. A broker is a separate service, not another Python environment.

1. Define a versioned JSON event schema for synthetic merchant operations; use a stable entity key.
2. Create a producer with explicit acknowledgements, bounded retries, delivery callback/error handling, and key selection.
3. Create a consumer group that validates the schema and records per-partition progress.
4. Implement an idempotent handler using `event_id` as a deduplication key. Explain how durable state and offset commit ordering affect duplicates and loss.
5. Send invalid events through a bounded retry policy to a dead-letter topic with a reason code and source identity; never log secrets or unnecessary content.
6. Stop and restart the consumer. Demonstrate reprocessing and safe duplicate handling.
7. Observe consumer lag, processing latency, error counts, and rebalance behavior.
8. Add a deliberate slow downstream call and show bounded concurrency/back-pressure. Do not call an LLM synchronously for every event without considering throughput, quotas, and lag.

## Completion evidence

- Records for the same key preserve order within their partition.
- Duplicate delivery does not duplicate the handler's durable effect.
- A restart/replay and poison-event path are demonstrated.
- You can explain partition count, consumer count, offset strategy, at-least-once processing, and the limitations of exactly-once claims.

## Stretch

Add schema compatibility checks, a compacted topic use case, or a batching strategy. Report throughput and p95 processing latency under a controlled synthetic load.
