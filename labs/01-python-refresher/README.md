# Lab 1 — Python refresher for a Java developer

**Time:** 6–10 focused hours. **Environment:** root `.venv` only. **Goal:** build a typed, tested JSON event processor using Python's strengths instead of translating Java syntax line by line.

## Build

Create `event_processor.py` and tests under this lab folder. Use a Pydantic model for an inbound synthetic event with `event_id`, `occurred_at`, `entity_id`, and a positive integer `amount_minor`. Do not use real card or customer data.

1. Implement a generator that reads JSON-lines from a file object and yields one validated event at a time.
2. Define explicit behavior for blank lines, malformed JSON, missing fields, and invalid amounts. Report the line number and reason; do not silently skip bad records.
3. Add a pure function that groups valid events by `entity_id` and returns event counts and totals. Keep money in integer minor units; do not use binary floating point for amounts.
4. Add an async `httpx` client function with a timeout and explicit error mapping. Test it using `httpx.MockTransport`; no network is needed for the core exercise.
5. Add pytest coverage for valid input, empty files, malformed lines, invalid schema, duplicate event IDs, and a file-like iterator that proves records are consumed lazily.
6. Run Ruff and mypy on the lab files. Fix the lab's own findings.

## Completion evidence

- `python -m pytest` passes using root `.venv`.
- The parser handles a large generated file without building a list of all raw lines.
- Invalid input produces an actionable, line-specific error.
- Write a short note explaining Python object mutability, a generator, and why async I/O is useful here.

## Stretch

- Add a bounded retry for a retryable HTTP status; assert that non-retryable errors are not retried.
- Add a `Protocol` for the event sink and a fake implementation.
- Benchmark streaming and eager parsing on the same generated input; record runtime and peak-memory method/results.
