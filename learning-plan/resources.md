# Curated learning resources

Official documentation and primary project references are preferred because GenAI framework APIs change quickly. Start with the curriculum and labs; use these links to answer specific questions, not to collect tutorials indefinitely.

## Python and developer tooling

- [Python tutorial](https://docs.python.org/3/tutorial/) — language fundamentals.
- [Python `venv`](https://docs.python.org/3/library/venv.html) — isolated environments.
- [Python `asyncio`](https://docs.python.org/3/library/asyncio.html) — async I/O and event loops.
- [pytest documentation](https://docs.pytest.org/en/stable/) — testing.
- [Ruff documentation](https://docs.astral.sh/ruff/) — linting and formatting.
- [mypy documentation](https://mypy.readthedocs.io/en/stable/) — static type checking.
- [Pydantic documentation](https://docs.pydantic.dev/latest/) — runtime data validation.

## Models, LLM engineering, and security

- [OpenAI API documentation](https://developers.openai.com/api/docs/) — API concepts and provider-specific capabilities; use only with approved credentials.
- [Hugging Face course](https://huggingface.co/learn) — open models, tokenizers, datasets, and ecosystem fundamentals.
- [Hugging Face Transformers documentation](https://huggingface.co/docs/transformers/index) — model and pipeline APIs.
- [Model Context Protocol documentation](https://modelcontextprotocol.io/introduction) — MCP concepts and integration/security boundaries.
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) — application risk taxonomy.
- [OWASP GenAI Security Project](https://genai.owasp.org/) — GenAI security resources.

## LangChain, LangGraph, retrieval, and data

- [LangChain Python documentation](https://docs.langchain.com/oss/python/langchain/overview) — current model, tool, and agent concepts.
- [LangGraph documentation](https://docs.langchain.com/oss/python/langgraph/overview) — stateful graph workflows, persistence, and human review.
- [PostgreSQL documentation](https://www.postgresql.org/docs/current/) — relational database fundamentals.
- [pgvector](https://github.com/pgvector/pgvector) — vector similarity search for PostgreSQL, operators, and indexes.
- [Qdrant documentation](https://qdrant.tech/documentation/) — vector database concepts and client usage.
- [Sentence Transformers documentation](https://sbert.net/) — embedding and reranking models.
- [Hugging Face semantic search guide](https://huggingface.co/learn/llm-course/chapter5/6) — embedding retrieval concepts.

## Evaluation and observability

- [OpenTelemetry Python](https://opentelemetry.io/docs/languages/python/) — traces, metrics, and instrumentation.
- [Prometheus documentation](https://prometheus.io/docs/introduction/overview/) — metrics and monitoring concepts.
- [Grafana documentation](https://grafana.com/docs/grafana/latest/) — dashboards and alerting concepts.
- [LangSmith documentation](https://docs.smith.langchain.com/) — optional LangChain tracing/evaluation platform; review data handling before sending traces.
- [RAGAS documentation](https://docs.ragas.io/) — RAG evaluation concepts and metrics; scores require validation against your own judgments.

## Kafka and event streaming

- [Apache Kafka documentation](https://kafka.apache.org/documentation/) — concepts, design, and configuration.
- [Kafka design documentation](https://kafka.apache.org/documentation/#design) — log, replication, delivery, and semantics.
- [Confluent Kafka Python client](https://docs.confluent.io/kafka-clients/python/current/overview.html) — `confluent-kafka` client reference.
- [Schema Registry documentation](https://docs.confluent.io/platform/current/schema-registry/index.html) — schema and compatibility concepts.

## Suggested reading order

1. Python tutorial sections on data structures, modules, errors, classes, iterators, and virtual environments.
2. LLM API docs for messages, structured output, tool calls, rate limits, and usage.
3. LangChain introduction, then LangGraph overview.
4. pgvector and Qdrant concepts before choosing a storage design.
5. OpenTelemetry Python traces and Prometheus metric concepts.
6. Kafka concepts/design before client-specific examples.

Use the [terminology guide](terminology.md) while reading. Verify provider/model support, pricing, deployment regions, and data retention directly with the approved provider before using live APIs.
