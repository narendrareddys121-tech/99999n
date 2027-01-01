# Low-Level Design

## Scope

This document describes the implementation flow of the `fastapi-fullstack`
generator and the principal runtime patterns rendered into a generated
application. The generated file set varies with the selected configuration;
the template is the source of truth for individual feature implementations.

## Generator components

| Module or asset | Responsibility |
| --- | --- |
| `fastapi_gen/cli.py` | Defines CLI commands and options, performs preflight checks, constructs configuration, and coordinates generation. |
| `fastapi_gen/prompts.py` | Collects interactive choices, confirms the configuration, and displays a summary. |
| `fastapi_gen/config.py` | Defines typed option enums and Pydantic models, defaults, derived values, and cross-option validation. |
| `fastapi_gen/generator.py` | Locates the packaged or development template, renders it with Cookiecutter, writes upgrade metadata, and reports next steps. |
| `template/cookiecutter.json` | Defines the Cookiecutter input context and default template choices. |
| `template/hooks/` | Applies template lifecycle behavior during or after project rendering. |
| `fastapi_gen/upgrade/` | Implements template-version fetching, classification, merge/reconciliation, recovery, and upgrade reporting. |
| `--mongodb-crud` template option | Adds an authenticated async MongoDB CRUD example without changing the PostgreSQL application database. |
| `tests/` | Exercises generator configuration, CLI behavior, generated projects, and upgrade behavior. |

## Project creation flow

```mermaid
sequenceDiagram
    actor User
    participant CLI as fastapi_gen.cli
    participant Prompts as fastapi_gen.prompts
    participant Config as fastapi_gen.config
    participant Generator as fastapi_gen.generator
    participant Cookiecutter
    participant Template
    User->>CLI: Run create command and provide options
    opt Interactive mode
        CLI->>Prompts: Collect choices
        Prompts-->>CLI: Option values
    end
    CLI->>CLI: Preflight-check option dependencies
    CLI->>Config: Build and validate ProjectConfig
    Config-->>CLI: Validated configuration or validation error
    CLI->>Generator: Generate project
    Generator->>Generator: Check output directory
    Generator->>Template: Resolve template location
    Generator->>Cookiecutter: Render with configuration context
    Cookiecutter->>Template: Evaluate conditional files and contents
    Template-->>Cookiecutter: Rendered project files
    Cookiecutter-->>Generator: Generated project path
    Generator->>Generator: Write upgrade manifest
    Generator-->>CLI: Generated project path
    CLI-->>User: Summary and next steps
```

### Validation and output safety

1. CLI parsing converts user flags into supported option values.
2. Preflight checks report multiple known incompatible option combinations
   together with suggested fixes.
3. `ProjectConfig` performs typed validation and acts as the source of truth
   for programmatic configuration as well as CLI use.
4. The generator refuses to overwrite a non-empty target directory. An empty
   existing target is allowed.
5. Cookiecutter receives the configuration context with input prompts
   disabled.
6. On a rendering failure, the generator removes the partial target directory
   and re-raises the error.
7. On success, the generator records manifest metadata used by the upgrade
   workflow and prints setup instructions based on the selected features.

## Configuration model

`ProjectConfig` groups project identity and feature choices, including
database/ORM, frontend, authentication, AI framework and LLM providers,
background tasks, RAG and vector storage, email, billing, observability, and
deployment. Enums constrain supported values. Pydantic validation and explicit
preflight checks enforce dependencies between features.

Examples of configuration constraints include:

- RAG requires a database for document metadata.
- pgvector requires PostgreSQL.
- Google Drive and S3 ingestion require RAG.
- Redis-backed task queues and caching require Redis.
- Billing requires teams; credits and usage features require billing/credits
  as applicable.
- Frontend-dependent pages and callbacks require the Next.js frontend.

For exact supported flags and defaults, refer to the CLI help, configuration
models, and `template/cookiecutter.json`.

### Optional MongoDB CRUD

The `--mongodb-crud` flag adds a PyMongo async client to the application
lifespan and exposes owner-scoped CRUD routes under `/api/v1/mongo/items`.
MongoDB connection details come from `MONGODB_URI` and `MONGODB_DATABASE`;
the MongoDB server must be available at application startup. MongoDB documents
are independent of the PostgreSQL models and do not alter SQL migrations.

### Structured LLM response

Pydantic AI projects expose `POST /api/v1/agent/structured`. A bounded prompt
schema is sent to the configured provider through a separate Pydantic AI agent
whose `output_type` is the response Pydantic model. The response is validated
before it is returned; the existing text chat and WebSocket stream are
unchanged.

## Generated backend request patterns

### HTTP API and database access

The generated backend separates transport from domain behavior:

```text
FastAPI route
  → dependencies (authentication, request-scoped database session)
  → service (business rules and orchestration)
  → repository (queries and persistence)
  → SQLAlchemy / SQLModel and configured database
```

Pydantic schemas validate inputs and shape responses. Domain exceptions are
translated into HTTP responses by exception handlers. Database dependencies
own request-level transaction completion and rollback; repositories flush
changes rather than committing independently. See
[`docs/architecture.md`](docs/architecture.md) for the generated backend's
layer details and examples.

### Agent chat

When an AI framework and chat capability are enabled, the generated frontend
or another client sends chat messages to the FastAPI agent endpoint. The
backend authenticates the request, loads conversation context as configured,
invokes the selected framework adapter and LLM provider, and returns or streams
the response. WebSocket streaming is available for the configured chat
experience. Provider credentials and model settings are supplied through
environment configuration. See [`docs/ai-agent.md`](docs/ai-agent.md).

### Retrieval-augmented generation

When RAG is enabled, ingestion parses supported documents, creates embeddings,
and writes document metadata and vectors to the configured database and vector
store. A query is embedded and searched against that store; retrieved context
is then made available to the selected agent/model workflow. Parser, embedding
provider, reranker, and vector-store options are configurable. See
[`docs/rag.md`](docs/rag.md) for the supported pipeline details.

## Template rendering and feature selection

The Cookiecutter context drives conditional directories, files, and file
contents. The generated project may include backend-only or full-stack layouts,
optional service configuration, provider adapters, CI workflows, and
deployment manifests. The generator packages the template for installed use
and can also locate the repository-level template during development.

Changes to template options should be kept consistent across:

1. The typed option and validation in `fastapi_gen/config.py`.
2. CLI arguments and interactive prompts.
3. Cookiecutter context and conditional rendering.
4. Generated dependencies, environment examples, and setup instructions.
5. Tests for the option and relevant combinations.

## Upgrade flow

The `fastapi_gen/upgrade/` package handles upgrades independently from initial
rendering. It fetches template versions, reads project manifest metadata,
classifies and normalizes files, reconciles template and user changes, and
produces reports or recovery information. Upgrade commands use a dedicated
branch/workflow so the generated project's owner can inspect and resolve
conflicts before finalizing an update. See
[`docs/guides/version-upgrade.md`](docs/guides/version-upgrade.md).

## Failure handling

- Invalid or incompatible options are reported before template rendering.
- A non-empty target directory causes generation to stop rather than overwrite
  user files.
- Template rendering errors are propagated after partial output cleanup.
- External services are not contacted during basic project rendering; their
  credentials and runtime failures are handled by the generated application.
- Upgrade conflicts are surfaced for user review rather than silently
  discarding project-specific changes.

## Testing and change guidance

The repository's tests validate configuration rules, CLI behavior, generated
output, and upgrade operations. For a new generator option, add focused tests
for its validation and rendered effect, including a relevant invalid
combination. For runtime changes, add tests in the generated application's
test suite or the repository's generated-project tests, as appropriate.
