# Python, GenAI & Kafka Learning Academy

A practical, portfolio-oriented learning path for an experienced Java developer moving quickly into Python, large language models, retrieval-augmented generation (RAG), LangChain, LangGraph, data stores, observability, and Kafka.

The plan uses one Python virtual environment at the repository root. Labs and projects live in separate folders, but all Python work uses that same environment.

## Start here

1. Read [the complete roadmap](learning-plan/README.md) and choose a pace.
2. Follow [the setup guide](learning-plan/setup.md) to create the single `.venv`.
3. Use [the progress tracker](progress.html) as an independent checklist. It stores progress in this browser only; it does not depend on Python or any server.
4. Follow the [visual learning mind map](learning-plan/mind-map.html) to see what to learn next and how the topics connect.
5. Browse the [AI & GenAI HTML field guide](learning-plan/terminology.html) for technical terms, examples, engineering use cases, and STAR interview practice.
6. Start with [Python refresher labs](labs/01-python-refresher/README.md), then follow the roadmap in order.

## Learning map

| Area | What you will be able to do |
|---|---|
| Python for Java developers | Write clear, typed Python; use iterators, async I/O, packaging, testing, and error handling idiomatically. |
| LLM foundations and APIs | Explain tokenization, context limits, inference, sampling, structured output, tool calling, and model trade-offs. |
| LangChain | Build explicit, testable model and retrieval pipelines with current Runnable-based APIs. |
| RAG and data stores | Build and evaluate ingestion, chunking, embeddings, vector and hybrid search, metadata filtering, and citations. |
| LangGraph | Model stateful agent workflows as graphs with routing, checkpoints, retries, human approval, and bounded execution. |
| Quality and observability | Measure retrieval and answer quality; trace latency, token usage, errors, and cost; apply safety controls. |
| Kafka and streaming | Design topics, keys, partitions, consumer groups, delivery semantics, schemas, and reliable event-driven services. |
| Capstone | Deliver a documented, tested, observable synthetic-data application that combines streaming events with grounded question answering. |

## Repository map

```text
dream_big/
├── .gitignore
├── requirements.txt
├── progress.html
├── learning-plan/
│   ├── README.md
│   ├── mind-map.html
│   ├── setup.md
│   ├── terminology.md
│   ├── terminology.html
│   └── resources.md
├── labs/
│   ├── 01-python-refresher/
│   ├── 02-llm-foundations/
│   ├── 03-langchain/
│   ├── 04-rag-and-data-stores/
│   ├── 05-langgraph/
│   ├── 06-evaluation-and-observability/
│   └── 07-kafka/
└── projects/
    ├── 01-rag-knowledge-assistant/
    ├── 02-kafka-event-pipeline/
    ├── 03-capstone-payment-operations-assistant/
    └── 04-startup-work-farm-to-home-marketplace/
```

Each lab and project guide defines its own objective, build sequence, completion checks, and extension work. The root `requirements.txt` is the only Python dependency manifest; do not create or activate nested environments.

## Working agreement

- Use Python 3.11 or 3.12 and the root `.venv` for every Python exercise.
- Use synthetic data only. Never put real payment-card, customer, employer, credential, or confidential data in prompts, logs, notebooks, traces, or repositories.
- Treat model output as untrusted input. Validate structured output and tool arguments; keep secrets in environment variables.
- Read the resource links before relying on framework-specific examples; APIs change quickly.
- Prefer small experiments with tests and measured outcomes over copy-pasting a large tutorial.

## Environment

The starter dependency set is for learning and local experiments. Follow [setup.md](learning-plan/setup.md) for Windows PowerShell, Command Prompt, macOS, and Linux. Provider API keys are optional; the local labs explain how to use deterministic fakes when credentials are not configured.
