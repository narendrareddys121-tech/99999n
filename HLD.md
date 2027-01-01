# High-Level Design

## Purpose and scope

Full-Stack AI Agent Template is a Python CLI and Cookiecutter project generator. It
creates configurable FastAPI applications, optionally paired with a Next.js
frontend, AI agents, retrieval-augmented generation (RAG), and supporting
infrastructure. This design covers both the generator and the applications it
produces; generated capabilities depend on the options selected.

## System context

```mermaid
flowchart LR
    Developer[Developer] --> CLI[fastapi-fullstack CLI]
    CLI --> Config[Validated project configuration]
    Config --> Generator[Cookiecutter generator]
    Generator --> Template[Packaged project template]
    Template --> App[Generated application]
    App --> Browser[Browser / API client]
    Browser --> Frontend[Next.js frontend, optional]
    Frontend --> Backend[FastAPI backend]
    Browser --> Backend
    Backend --> DB[(PostgreSQL, optional)]
    Backend --> Mongo[(MongoDB CRUD example, optional)]
    Backend --> Redis[(Redis, optional)]
    Backend --> LLM[LLM provider, optional]
    Backend --> Vectors[(Vector store, optional)]
    Backend --> Integrations[OAuth, email, payments, storage, observability]
```

The CLI runs locally and writes a standalone project to the chosen output
directory. The generated application is deployed and operated independently
from the generator. External services and optional infrastructure are included
only when enabled in the project configuration.

## Major components

| Component | Responsibility |
| --- | --- |
| CLI and prompts | Accept interactive or command-line project choices and report validation errors and next steps. |
| Configuration | Represent options as typed values, apply defaults, and reject incompatible feature combinations. |
| Cookiecutter template | Render the selected backend, frontend, integrations, deployment files, and documentation. |
| Upgrade subsystem | Fetch template versions and reconcile template changes with a generated project's local changes. |
| Generated frontend | Provide the optional Next.js user interface, including chat and administrative experiences when configured. |
| Generated backend | Provide the FastAPI API, authentication, business features, agent and RAG integrations, and persistence when configured. |
| Supporting services | Provide optional database, cache/queue, vector storage, proxy, and deployment infrastructure. |

## Generated application architecture

The generated backend uses a layered design:

```text
Clients
  ├── Next.js frontend (optional)
  └── External API clients
          │ HTTP / WebSocket
          ▼
FastAPI routes and dependencies
          │
          ▼
Services and application orchestration
  ├── Authentication and domain services
  ├── AI agent adapters (optional)
  └── RAG ingestion and retrieval (optional)
          │
          ├── Repositories / data access ── PostgreSQL (optional)
          ├── MongoDB CRUD example ──────── MongoDB (optional, independent collection)
          ├── Vector-store adapter ───────── Milvus / Qdrant /
          │                                  ChromaDB / pgvector (optional)
          ├── Cache / task broker ────────── Redis (optional)
          └── External provider clients ──── LLM, email, OAuth, payments, etc.
```

Routes handle transport, request validation, authentication dependencies, and
responses. Services coordinate business logic and integrations; repositories
encapsulate database access. The AI and RAG paths are optional and depend on the
selected framework, provider, and storage configuration.

## Key design decisions

- **Generate a standalone project:** Cookiecutter renders the template once;
  generated projects do not need the generator at runtime.
- **Select features at generation time:** Configuration controls which
  integrations and supporting files are rendered, reducing unnecessary
  dependencies in the result.
- **Keep MongoDB supplemental:** The optional Mongo CRUD example adds a
  separately configured document store; it does not replace PostgreSQL or
  change the generated relational schema.
- **Validate combinations before rendering:** The CLI and typed configuration
  catch incompatible options, such as RAG without a database or a Redis-backed
  task queue without Redis.
- **Keep runtime integrations replaceable:** AI frameworks, LLM providers,
  vector stores, task queues, and deployment options are selectable where
  supported by the template.
- **Support subsequent template updates:** The upgrade subsystem preserves
  project-specific work while reconciling newer template content.

## Deployment and operations

The generated project includes development and production-oriented Docker
Compose configurations, and can include CI and Kubernetes assets. Production
deployment requires operators to configure real credentials, provider access,
database services, networking, and secrets management. The exact deployment
topology is determined by the selected options and the operator's environment.

## Constraints and assumptions

- Python 3.11 or newer is required by the generator.
- PostgreSQL, Redis, a frontend, AI, RAG, and other integrations are optional
  configuration choices, not requirements for every generated project.
- LLM and integration services are external dependencies; availability,
  credentials, and usage costs are managed by the generated application's
  operator.
- This document describes the repository's template capabilities. It is not a
  deployment-specific capacity plan or a guarantee of service-level targets.

## Related documentation

- [Product Requirements](PRD.md)
- [Low-Level Design](LLD.md)
- [Generated backend architecture](docs/architecture.md)
- [AI agent integrations](docs/ai-agent.md)
- [Repository overview and feature options](README.md)
