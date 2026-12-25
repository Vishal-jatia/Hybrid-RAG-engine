# Knowledge Brain

**A local-first, hybrid Retrieval-Augmented Generation (RAG) engine for building reliable, grounded question-answering systems over technical knowledge sources.**

Knowledge Brain is an engineering-focused implementation of a modern RAG pipeline. It explores how document ingestion, hybrid retrieval, rank fusion, reranking, and grounded generation can work together to produce accurate, traceable answers from a knowledge base.

The project is being built incrementally, with an emphasis on production-oriented software engineering practices, reproducibility, observability, and measurable retrieval quality.

> **Project status:** Foundation and tooling setup. Core RAG capabilities are under development.

---

## Why Knowledge Brain?

Basic RAG implementations often rely on a simple pipeline:

1. Split documents into chunks.
2. Generate embeddings.
3. Retrieve the nearest chunks.
4. Pass them to an LLM for answer generation.

While this provides a useful starting point, production-quality retrieval systems face more complex challenges:

- Semantic search can miss exact technical terminology, identifiers, and keywords.
- Relevant information may be distributed across multiple documents.
- Retrieved results may be semantically similar but not sufficiently relevant.
- Poor context selection can lead to unsupported or hallucinated answers.
- Retrieval quality needs to be evaluated independently of generation quality.
- Pipeline failures and latency need to be observable and debuggable.

Knowledge Brain aims to address these challenges by implementing a modular RAG architecture with hybrid retrieval, rank fusion, reranking, evaluation, and observability.

## Target Architecture

The intended high-level pipeline is:

```mermaid
flowchart TD
    A["Knowledge Sources"] --> B["Document Ingestion"]
    B --> C["Document Processing & Chunking"]
    C --> D["Embedding Generation"]
    C --> E["Sparse Indexing"]
    D --> F["Dense Vector Index"]
    E --> G["Sparse Index"]
    F --> H["Hybrid Retrieval"]
    G --> H
    H --> I["Reciprocal Rank Fusion"]
    I --> J["Cross-Encoder Reranking"]
    J --> K["Context Assembly"]
    K --> L["LLM Generation"]
    L --> M["Grounded Answer with Citations"]
```

### Core capabilities

The following capabilities define the project roadmap. They are planned features, not all currently implemented.

| Capability | Description |
|---|---|
| Document ingestion | Ingest and process technical documentation and knowledge sources. |
| Intelligent chunking | Create context-preserving chunks with traceable document metadata. |
| Dense retrieval | Retrieve semantically relevant information using vector embeddings. |
| Sparse retrieval | Support lexical retrieval for exact terms and technical identifiers. |
| Hybrid search | Combine dense and sparse retrieval results. |
| Rank fusion | Use Reciprocal Rank Fusion (RRF) to combine rankings. |
| Reranking | Improve relevance using a cross-encoder reranker. |
| Grounded generation | Generate answers using retrieved context. |
| Source attribution | Provide traceable citations to supporting documents and chunks. |
| Evaluation | Measure retrieval and answer quality using quantitative metrics. |
| Observability | Inspect pipeline execution, latency, and retrieval behaviour. |

---

## Technology Stack

The stack is selected to support a local-first development workflow while maintaining a modular architecture that can evolve towards production deployment.

| Layer | Technology | Responsibility |
|---|---|---|
| Language | Python 3.14 | Core implementation |
| Package management | uv | Dependency management and reproducible environments |
| API | FastAPI | Application and query interfaces |
| Vector database | Qdrant | Dense and sparse retrieval |
| Embeddings | Qwen3-Embedding | Semantic representations |
| Reranking | BGE Reranker v2 M3 | Cross-encoder relevance scoring |
| LLM inference | Ollama + Qwen | Local language model inference |
| Testing | Pytest | Automated testing |
| Linting and formatting | Ruff | Code quality and consistent formatting |
| Type checking | Pyright | Static type analysis |
| CI | GitHub Actions | Automated quality gates |
| Evaluation | Ragas and custom retrieval metrics | Retrieval and generation evaluation |
| Observability | OpenTelemetry and Phoenix | Pipeline tracing and observability |

*Note: Model choices and infrastructure components are planned architectural targets. Their compatibility, performance, and resource requirements will be validated during implementation.*

---

## Engineering Principles

Knowledge Brain is intended to be more than a demonstration of RAG concepts. Its implementation follows a set of engineering principles.

### 1. Modular architecture

Separate ingestion, retrieval, ranking, generation, evaluation, and API responsibilities.

Components should have explicit interfaces and be independently testable.

### 2. Local-first development

Prefer local models and open-source infrastructure to minimize inference costs and external dependencies.

External services should be introduced only when they provide a clear engineering benefit.

### 3. Reproducibility

Use dependency locking, explicit configuration, automated checks, and deterministic tests wherever practical.

### 4. Evaluation-driven development

Do not assume that a retrieval or ranking strategy is better because it sounds theoretically superior.

Validate changes using measurable metrics such as:

- Recall@K
- Mean Reciprocal Rank (MRR)
- Normalized Discounted Cumulative Gain (nDCG)
- Answer relevance and faithfulness

### 5. Observability

Make pipeline behaviour inspectable. Retrieval decisions, intermediate results, latency, and failures should be traceable.

### 6. Testability

Prefer small, independently testable components with clear contracts over tightly coupled implementations.

---

## Project Structure

The project uses a `src/` layout to separate the installable Python package from repository-level configuration, documentation, and tests.

```text
knowledge-brain/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── docs/
│   ├── Hybrid-search RAG PR-by-PR execution checklist.docx
│   └── adr/
│       └── 0001-project-foundation.md
│
├── src/
│   └── knowledge_brain/
│       └── __init__.py
│
├── tests/
│   └── test_package.py
│
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

The structure will evolve as individual capabilities are implemented.

---

## Getting Started

### Prerequisites

- Python 3.14
- [uv](https://docs.astral.sh/uv/)
- Git

### Installation

Clone the repository:

```bash
git clone <repository-url>
cd knowledge-brain
```

Install the project and development dependencies:

```bash
uv sync --locked --dev
```

This creates the project environment and installs dependencies according to the committed lockfile.

### Development Commands

Run the project's quality checks:

**Linting**

```bash
uv run ruff check .
```

**Formatting validation**

```bash
uv run ruff format --check .
```

**Type checking**

```bash
uv run pyright
```

**Tests**

```bash
uv run pytest
```

---

## Continuous Integration

GitHub Actions runs automated quality checks on pushes to `main` and pull requests targeting `main`.

The CI pipeline currently validates:

1. Ruff linting.
2. Ruff formatting.
3. Pyright type checking.
4. Pytest.

The `main` branch is protected through repository rules requiring pull requests and successful CI status checks before merging.

---

## Development Roadmap

Implementation is organized into incremental milestones and pull requests.

The roadmap prioritizes understanding the underlying concepts while building a working, testable system.

| Phase | Focus |
|---|---|
| PR01 | Project foundation, tooling, and CI |
| PR02 | Application configuration and runtime foundations |
| Subsequent milestones | Document ingestion, chunking, indexing, hybrid retrieval, rank fusion, reranking, generation, evaluation, and observability |

Refer to the [Hybrid-search RAG PR-by-PR execution checklist](docs/Hybrid-search%20RAG%20PR-by-PR%20execution%20checklist.docx) for the detailed implementation plan.

Architecture decisions are documented in [`docs/adr/`](docs/adr/).

---

## Contributing

The project follows a pull-request-based development workflow.

1. Create a feature branch from `main`.
2. Implement the change with appropriate tests.
3. Run all local quality checks.
4. Open a pull request.
5. Ensure GitHub Actions checks pass.
6. Merge only after the required checks are satisfied.

Code should prioritize readability, explicit interfaces, type safety, testability, and maintainability.

---

## Project Philosophy

The objective is to understand and engineer the complete RAG lifecycle rather than simply connect an embedding model to an LLM.

Every major component should have a clear responsibility, measurable behaviour, and documented design rationale.

**Build it. Measure it. Understand it. Improve it.**