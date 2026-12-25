# ADR-0001: Project Foundation and Engineering Standards

- **Status:** Accepted
- **Date:** 2026-12-26
- **Decision owners:** Project maintainers
- **Scope:** Repository structure, Python environment, packaging, development tooling, and CI/CD foundation.

## 1. Context

Knowledge Brain is a local-first, hybrid Retrieval-Augmented Generation (RAG) engine intended to explore and implement a modular, production-oriented RAG architecture.

The project is expected to evolve through multiple implementation milestones, introducing components for document ingestion, chunking, embedding generation, dense and sparse retrieval, rank fusion, reranking, generation, evaluation, and observability.

Before implementing these components, the project requires a consistent engineering foundation.

The initial setup must address:

- Reproducible dependency management.
- A maintainable Python package structure.
- Static code quality and type checking.
- Automated testing.
- Continuous integration.
- A controlled contribution and merge workflow.

The decisions in this ADR establish the baseline that subsequent implementation milestones will follow.

## 2. Decisions

### 2.1 Python Version

**Decision:** Use Python 3.14 or later.

**Rationale:**

- Establish a modern Python baseline.
- Use current language and standard-library capabilities.
- Maintain consistency between local development and CI environments.

**Trade-offs:**

- Some third-party libraries may not immediately support the newest Python release.
- Compatibility must be validated when introducing new dependencies.
- Dependency upgrades may require additional investigation.

The project will retain Python 3.14 unless a concrete compatibility or operational issue justifies changing the baseline.

### 2.2 Dependency and Environment Management

**Decision:** Use `uv` for Python environment and dependency management.

**Rationale:**

- Fast dependency resolution and installation.
- Centralized project configuration through `pyproject.toml`.
- Reproducible dependency installation through `uv.lock`.
- Support for project and development dependency groups.

**Implementation:**

- Declare project metadata and dependencies in `pyproject.toml`.
- Commit `uv.lock` to version control.
- Use `uv sync --locked --dev` in CI.

**Trade-offs:**

- Developers need to install and understand `uv`.
- Dependency updates must be reflected in the committed lockfile.

### 2.3 Python Package Structure

**Decision:** Use the `src/` layout.

```text
src/
└── knowledge_brain/
    └── __init__.py
```

**Rationale:**

The `src/` layout separates the installable Python package from the repository root.

In a flat layout, the repository root can appear on Python's import path during development. This can allow imports to succeed directly from the source tree even when the package has not been installed correctly.

With the `src/` layout, the package must be installed or explicitly added to the import path.

This helps expose packaging and import errors earlier and ensures tests exercise the installed package.

**Trade-offs:**

- Requires explicit package installation during development.
- Adds a small amount of initial project configuration.

### 2.4 Build System and Package Installation

**Decision:** Use `uv_build` as the build backend and configure the project as an installable package.

**Implementation:**

- Build backend: `uv_build`.
- Package root: `src/`.
- Package name: `knowledge_brain`.
- Distribution name: `knowledge-brain`.
- Enable package installation through uv.

**Rationale:**

An installable package provides a consistent import mechanism across local development, tests, and future deployment environments.

The editable installation allows changes to source code to be reflected without repeatedly rebuilding the package.

**Trade-offs:**

- Introduces explicit build-system configuration.
- Package metadata and import naming must be kept conceptually distinct.

### 2.5 Code Quality and Formatting

**Decision:** Use Ruff for linting and formatting.

**Configuration:**

- Line length: 88 characters.
- Target Python version: `py314`.
- Selected lint rule groups:
  - `E`: pycodestyle errors.
  - `F`: Pyflakes.
  - `I`: Import sorting.
  - `B`: flake8-bugbear.
  - `UP`: pyupgrade.

**Rationale:**

- Enforce consistent coding conventions.
- Detect common implementation mistakes.
- Standardize import ordering.
- Reduce formatting-related differences in code reviews.

**Trade-offs:**

- Some stylistic preferences are enforced automatically.
- Rule changes must be deliberate and consistent across the repository.

### 2.6 Static Type Checking

**Decision:** Use Pyright in standard type-checking mode.

**Configuration:**

- Type-checking mode: `standard`.
- Source directories: `src` and `tests`.
- Virtual environment: `.venv`.

**Rationale:**

As the project grows, explicit types will help define component contracts and reduce integration errors between ingestion, retrieval, ranking, and generation modules.

Static type checking is particularly valuable for maintaining clear interfaces between independently developed components.

**Trade-offs:**

- Requires maintaining useful type annotations.
- Third-party libraries may have incomplete or imperfect type information.

### 2.7 Automated Testing

**Decision:** Use Pytest as the testing framework.

**Configuration:**

- Test directory: `tests/`.
- Test file pattern: `test_*.py`.
- Test function pattern: `test_*`.
- Test class pattern: `Test*`.

**Rationale:**

Pytest provides a flexible foundation for unit, integration, and system-level testing.

The initial test validates installed package metadata. As functionality is introduced, tests will expand to cover component behaviour and integration contracts.

**Trade-offs:**

- Test quality depends on meaningful assertions and appropriate test boundaries.
- External services and model inference will require isolation or controlled test environments.

### 2.8 Continuous Integration

**Decision:** Use GitHub Actions to automate repository quality checks.

**Trigger conditions:**

- Pushes targeting `main`.
- Pull requests targeting `main`.

**Execution environment:**

- Runner: `ubuntu-latest`.
- Python: `3.14`.
- Dependency management: `uv`.

**Validation sequence:**

1. Checkout repository.
2. Set up uv and Python.
3. Install dependencies using `uv sync --locked --dev`.
4. Run Ruff linting.
5. Validate Ruff formatting.
6. Run Pyright.
7. Run Pytest.

**Rationale:**

Local checks alone cannot guarantee that every contribution has been validated consistently.

CI provides a centralized, repeatable environment for validating changes before integration.

The lockfile is enforced through `--locked` to ensure that CI validates the committed dependency resolution rather than silently updating it.

GitHub Actions are pinned to full commit SHAs to improve workflow supply-chain security.

**Trade-offs:**

- CI introduces execution time and maintenance overhead.
- Dependencies and action versions need periodic maintenance.
- CI environment behaviour may differ from local macOS development.

### 2.9 Branch Protection and Contribution Workflow

**Decision:** Protect `main` using a GitHub branch ruleset.

**Rules enforced:**

- Pull request required before merging.
- Required CI status check must pass.
- Branch must be up to date before merging.
- Force pushes are blocked.
- Branch deletion is restricted.

Required approval count is initially zero to support solo development.

**Rationale:**

The main branch should represent a validated, stable integration point.

A pull-request-based workflow creates a consistent integration process and establishes a foundation for future collaboration.

**Trade-offs:**

- Direct pushes to `main` are restricted.
- Even small changes require a pull request.
- Keeping branches up to date introduces occasional merge or rebase work.

## 3. Alternatives Considered

| Decision area | Selected approach | Alternative considered | Reason for selection |
|---|---|---|---|
| Python environment | uv | pip + venv | Integrated project and lockfile management |
| Package structure | `src/` layout | Flat layout | Better isolation of installed-package imports |
| Build backend | uv_build | Setuptools | Native integration with the selected tooling |
| Linting and formatting | Ruff | Separate Flake8, isort, Black tools | Consolidated tooling |
| Type checking | Pyright | Mypy | Selected static analysis workflow |
| Testing | Pytest | unittest | Flexible testing and fixture ecosystem |
| CI | GitHub Actions | Local-only validation | Centralized automated validation |

These alternatives were not necessarily unsuitable; the selected approaches were chosen to establish a consistent, lightweight engineering workflow.

## 4. Consequences

### Positive consequences

- Consistent development environment.
- Reproducible dependency installation.
- Clear separation between package source and repository-level files.
- Automated code quality and type validation.
- Foundation for unit and integration testing.
- Automated validation before merging changes.
- A protected main branch with a defined contribution workflow.

### Negative consequences

- Additional initial configuration.
- Developers must use the established tooling.
- New dependencies must be checked for Python 3.14 compatibility.
- CI and branch rules introduce additional workflow steps.

### Future considerations

The following decisions are intentionally outside the scope of this ADR and will be documented separately when implementation requires them:

- Application configuration and secrets management.
- Logging and error-handling conventions.
- Document ingestion architecture.
- Chunking and metadata models.
- Vector database schema and indexing strategy.
- Hybrid retrieval and rank-fusion implementation.
- Reranking and model-serving architecture.
- Evaluation methodology.
- Observability and tracing.
- API and deployment architecture.

## 5. Validation Criteria

This decision is considered successfully implemented when:

- [x] Python 3.14 environment is configured.
- [x] uv project and lockfile are established.
- [x] Installable `src/` package is configured.
- [x] Ruff linting and formatting are configured.
- [x] Pyright is configured.
- [x] Pytest is configured.
- [x] Initial packaging test passes.
- [x] GitHub Actions CI executes all quality checks.
- [x] GitHub Actions checks pass successfully.
- [x] Main branch ruleset is configured.

## 6. References

- [Python Packaging User Guide](https://packaging.python.org/)
- [uv Documentation](https://docs.astral.sh/uv/)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [Pyright Documentation](https://microsoft.github.io/pyright/)
- [Pytest Documentation](https://docs.pytest.org/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)

---

**Decision outcome:** The foundational engineering standards for Knowledge Brain are established. Future implementation milestones should follow these standards unless a subsequent ADR explicitly supersedes them.