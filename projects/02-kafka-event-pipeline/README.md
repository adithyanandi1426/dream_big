# Project 2 — Replayable Kafka event pipeline

**Purpose:** demonstrate reliable event processing independently of a model API.

## Scenario

Generate synthetic operations events, validate their versioned schema, enrich them with a deterministic rule, and publish results to a second topic. This is not a real-time payment authorization, fraud decision, or connection to a Visa system.

## Implementation sequence

1. Define event schema, stable `event_id`, entity key, schema version, and event timestamp.
2. Build a producer and consumer group using `confluent-kafka`; use a local broker or approved sandbox.
3. Preserve per-entity ordering with an intentional key and document partition-count implications.
4. Implement idempotent output keyed by event ID; decide and explain offset commit ordering.
5. Add bounded retries and a dead-letter topic with reason codes for poison events.
6. Demonstrate consumer restart, replay, duplicate delivery, and schema-invalid input.
7. Export processing latency, error counts, throughput, and consumer lag.
8. Document how a downstream GenAI service should consume events asynchronously rather than blocking the Kafka consumer on unpredictable model latency.

## Definition of done

- Synthetic load generator and clear run instructions.
- Tests for parsing, validation, key selection, duplicate handling, and dead-letter routing.
- Demonstration of restart/replay without a duplicate durable result.
- Short design note covering ordering, partitions, retention, schema changes, and delivery semantics.
- Every Python command uses the root `.venv`.
