# Product Requirements

## Product summary

Full-Stack AI Agent Template (`fastapi-fullstack`) is an open-source project
generator for developers who want a configurable FastAPI application, with an
optional Next.js frontend and optional AI-agent, RAG, and production-oriented
integrations. It generates a standalone project that the developer can run,
customize, and deploy.

## Problem statement

Starting a full-stack application from scratch requires repeated setup across
API structure, authentication, persistence, frontend, AI integrations,
background jobs, deployment, and testing. Developers need a way to choose the
capabilities relevant to their project and receive a coherent, usable
codebase without manually assembling every integration.

## Users

- **Application developers** who need a configurable API or full-stack
  starting point.
- **AI application developers** who want agent frameworks, model providers,
  streaming chat, or RAG as selectable building blocks.
- **Teams and technical leads** who need common authentication, administration,
  deployment, and operational patterns in generated projects.
- **Maintainers of generated projects** who want a supported workflow for
  incorporating upstream template improvements.

## Product goals

1. Generate a usable project from interactive prompts or explicit CLI options.
2. Let users enable only the features and integrations their project needs.
3. Provide clear validation and setup guidance so users can get from
   generation to a running application.
4. Supply maintainable backend and frontend patterns that can be extended
   after generation.
5. Support controlled template upgrades while preserving project-specific
   changes.

## Functional requirements

### Project generation

- The CLI **shall** create a project from the packaged Cookiecutter template.
- Users **shall** be able to provide project choices interactively or through
  command-line options.
- The generator **shall** support an output directory and refuse to replace a
  non-empty project directory.
- The generator **shall** report the generated location and feature-aware next
  steps.
- The generated project **shall** be standalone and include its own
  dependencies and configuration examples.

### Configurable application features

- Users **shall** be able to select supported database/ORM and frontend
  options, including backend-only generation.
- Users **shall** be able to select supported authentication, AI framework,
  LLM provider, background-task, email, and deployment integrations.
- Users **shall** be able to enable RAG and choose supported parsers, embedding
  providers, vector stores, and reranking options where applicable.
- Users **shall** be able to select supported administration, tenancy, billing,
  observability, and other template features.
- Users **shall** be able to opt into an authenticated MongoDB CRUD example
  alongside the PostgreSQL application database.
- The CLI **shall** reject incompatible feature combinations before
  generation and provide actionable error messages.
- Generated environment examples **shall** identify required configuration
  without embedding real credentials.

### Generated application

- When configured, the backend **shall** expose HTTP APIs with validated
  request/response models and authentication support.
- When configured, the frontend **shall** provide the generated application's
  user interface and communicate with the backend.
- When configured, AI capabilities **shall** integrate with the selected
  framework and provider and support the generated chat experience.
- Pydantic AI projects **shall** provide a structured response endpoint whose
  output is validated against a Pydantic schema.
- When configured, RAG **shall** provide document ingestion and retrieval
  using the selected supported storage and provider options.
- Generated projects **shall** include relevant development, testing, and
  deployment assets for their selected options.

### Maintenance

- Generated projects **shall** include metadata needed by the template upgrade
  workflow.
- Upgrade operations **shall** make template changes reviewable and surface
  conflicts rather than silently overwriting user changes.

## Non-functional requirements

- **Usability:** Interactive prompts, summaries, validation errors, and
  post-generation instructions should help users select and run a project.
- **Maintainability:** Generated backend code should follow documented layer
  boundaries, and generator options should be represented by typed
  configuration.
- **Safety:** The generator must not overwrite a non-empty target directory;
  generated configuration must use examples/placeholders rather than real
  secrets.
- **Portability:** The generator supports Python 3.11 and newer; generated
  runtime requirements depend on selected features.
- **Reliability:** Rendering failures should be reported and partial output
  cleaned up; upgrade conflicts should be visible to the project maintainer.
- **Extensibility:** Feature options should compose where supported and avoid
  adding unused integration dependencies to generated applications.

## User journeys

### Generate a project

1. Install `fastapi-fullstack`.
2. Run the interactive generator or invoke the create command with explicit
   options.
3. Review the selected configuration and confirm generation.
4. Configure environment values and install dependencies.
5. Start the backend and, if selected, the frontend and supporting services.

### Add AI and RAG capabilities

1. Select an AI framework and LLM provider.
2. Enable RAG and select compatible parser, embedding, and vector-store
   options.
3. Configure provider credentials and runtime services in the generated
   environment.
4. Ingest documents and use the generated chat/retrieval path.

### Upgrade a generated project

1. Preview changes from a newer template version.
2. Apply the upgrade through the dedicated upgrade workflow.
3. Review the resulting branch and resolve any reported conflicts.
4. Finalize the project upgrade after review.

## Success measures

The product should be evaluated using observable outcomes such as:

- Successful generation for supported valid configurations.
- Correct rejection and actionable feedback for invalid option combinations.
- Generated projects passing the relevant setup and test checks.
- Users reaching a running project using the provided instructions.
- Upgrades preserving user changes and clearly reporting conflicts.

Specific numeric targets are not defined in the repository and should be set
by maintainers before being used as release or service-level commitments.

## Out of scope

- Hosting or operating generated applications on behalf of users.
- Providing or paying for LLM, email, OAuth, payment, database, or vector-store
  services.
- Guaranteeing a single fixed deployment topology for all generated projects.
- Defining application-specific business requirements for projects created
  with the template.
- Promising performance, availability, or compliance targets that depend on a
  generated project's configuration and deployment.

## Assumptions and dependencies

- Users have a supported Python runtime and can install the generator.
- Running a generated project may require Docker, a JavaScript runtime,
  database/cache services, and third-party credentials depending on selected
  features.
- Supported choices and behavior are defined by the CLI, typed configuration,
  template, and accompanying documentation; they may evolve between releases.

## Related documentation

- [High-Level Design](HLD.md)
- [Low-Level Design](LLD.md)
- [Quick start and feature overview](README.md)
- [Generated backend architecture](docs/architecture.md)
- [AI agent integrations](docs/ai-agent.md)
- [RAG pipeline](docs/rag.md)
