# Lab 5 — LangGraph stateful workflow

**Time:** 6–10 hours. **Goal:** model control flow explicitly instead of building an unbounded autonomous agent.

## Build

Create a workflow for a synthetic policy question:

```text
START -> validate_question -> retrieve_evidence -> assess_evidence
       -> answer_with_citations (sufficient) -> END
       -> request_clarification (ambiguous) -> END
       -> abstain (insufficient) -> END
```

1. Define typed state with only request ID, question, permitted filter, retrieved source IDs, route, and validated answer.
2. Implement each node as a small function with explicit inputs and outputs. Keep external model/provider clients outside node logic or inject them.
3. Add conditional routing for sufficient, ambiguous, and insufficient evidence.
4. Add a checkpoint using a local development configuration and demonstrate resume using a stable thread identifier.
5. Add a hard maximum step count and explicit node failure behavior.
6. Add a human approval interrupt before any simulated write/action. In this lab the action must be a harmless fake; do not connect it to real payment systems.
7. Test routes, invalid state, model failure, checkpoint/resume, and the maximum-step guard.

## Completion evidence

- All three routes terminate as expected, and all loops are bounded.
- A resumed thread does not repeat an external side effect.
- The workflow can be explained from its graph without relying on prompt text alone.

## Stretch

Add a timeout/cancellation path and a replay test after simulated process failure. Explain which state is safe to persist and which fields should be redacted.
