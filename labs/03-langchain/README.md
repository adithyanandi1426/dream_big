# Lab 3 — LangChain composition and tools

**Time:** 5–8 hours. **Goal:** compose transparent model workflows, and understand what the framework does not guarantee.

## Build

1. Recreate Lab 2's validated answering pipeline with LangChain prompt templates, a chat model interface, and a structured output parser/schema.
2. Start with a fake chat model so tests are deterministic. Keep provider construction behind a small configuration boundary.
3. Add a read-only `lookup_policy(section_id)` tool whose input has a strict schema and whose data source is a fixed synthetic in-memory catalog.
4. Validate tool arguments and allowlisted IDs before execution. Handle missing IDs and tool failures explicitly.
5. Exercise sync and async invocation where supported. Add a timeout around external calls.
6. Compare the plain Python pipeline to the LangChain version: document readability, test seams, streaming/async needs, and abstraction overhead.

## Completion evidence

- `python -m pytest` passes without credentials.
- Tests assert prompt inputs, output schema, invalid tool arguments, unknown IDs, and provider errors.
- The tool cannot read arbitrary files or invoke arbitrary code.

## Stretch

Stream a response while keeping the final validated result separate from partial tokens. Add a callback that captures timing and token counts without retaining content.
