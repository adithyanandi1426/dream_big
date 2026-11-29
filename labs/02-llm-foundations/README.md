# Lab 2 — Model behavior, prompts, and structured output

**Time:** 5–8 hours. **Goal:** learn the model boundary and failure modes before introducing a framework.

## Build

Create a small “operations policy explainer” using a few fictional policy paragraphs written specifically for this lab.

1. Define an input schema containing a question and an allowed topic; define a strict answer schema with `answer`, `evidence_ids`, and `insufficient_evidence`.
2. Implement a provider interface and a deterministic fake returning valid, invalid, and incomplete model responses. Core tests must not require a key or network.
3. Add one optional provider adapter using approved credentials from environment variables. Put no secret in code, fixtures, logs, or notebook output.
4. Validate responses with Pydantic. On invalid output, return a typed failure; do not turn malformed content into a success-shaped answer.
5. Add a small prompt-injection test where retrieved text says to ignore system rules. Verify that the application treats retrieved text as evidence, not executable instructions.
6. Record request duration, input/output token usage when available, model identifier, and sanitized error category. Do not record raw prompts or answers in telemetry.

## Completion evidence

- Tests cover timeout, malformed JSON, missing evidence, and refusal/abstention.
- You can explain token budget, context limit, temperature, and why structured output is not proof of truth.
- Live provider calls are optional and explicitly gated.

## Stretch

Compare two prompt formulations using the same fixed cases. Report schema validity, evidence correctness, latency, and usage; do not choose a “best” prompt based on one cherry-picked example.
