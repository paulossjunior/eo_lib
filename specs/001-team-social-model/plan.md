# Implementation Plan: 001-team-social-model

**Branch**: `001-team-social-model` | **Date**: 2025-12-28 | **Spec**: ./spec.md
**Input**: Feature specification from `/specs/001-team-social-model/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Modelar times como agentes sociais intencionais, com pertencimento explícito (TeamMembership), papéis, propósitos e contexto (Organization/Project). A implementação seguirá Clean Architecture (ports & adapters) com repositórios + Unit of Work, in-memory adapters para testes e contract tests para garantir que implementações (in-memory/SQLAlchemy) respeitam os mesmos contratos.

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.11+ (per `pyproject.toml`)  
**Primary Dependencies**: Pydantic v2 (DTOs/edges), SQLAlchemy 2.x (persistence adapter, later)  
**Storage**: N/A for MVP (in-memory), later: SQLAlchemy-backed DB  
**Testing**: pytest (unit + contract)  
**Target Platform**: library imported by other Python apps (Linux CI)  
**Project Type**: single Python package under `src/eo_lib/`  
**Performance Goals**: correctness > throughput (domain model + tests)  
**Constraints**: stable import surface; avoid ORM/framework coupling in domain  
**Scale/Scope**: small, reusable domain library

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

[Gates determined based on constitution file]

## Design Capture (IEEE SDD-style)

<!--
  ACTION REQUIRED: Capture the design using an IEEE SDD-inspired structure.
  This plan should make the design implementable and testable, and should align
  with the library MVC interpretation (models/services/repositories/adapters).
-->

### Design Summary

Implementar o domínio como “núcleo puro” (entidades/VOs/invariantes), com serviços de aplicação orquestrando casos de uso via repositórios (ports) e Unit of Work (transação). Adapters (in-memory e SQLAlchemy) implementam os ports. Contract tests travam a semântica dos ports, e o public API é exposto por uma superfície pequena e estável.

### Decomposition

- Models: Person, Organization, Role, Team, TeamPurpose, TeamMembership, Project (+ especializações/atributos de contexto)
- Services: TeamService e casos de uso (criar time, adicionar propósito, adicionar membership com papéis, validação/finalização, consultas)
- Repositories: interfaces (ports) no domínio; implementações in-memory (tests) e SQLAlchemy (produção)
- Adapters: persistence adapters; sem UI/controllers

### Interfaces & Contracts

- Public API: símbolos estáveis exportados por `eo_lib/__init__.py` (ex.: entidades, serviços, ports, erros)
- Contracts: contratos de repositórios/UoW + modelo de erros; ver `./research.md`

### Traceability

- FR-001..FR-010 → (a) domínio (invariantes) + (b) serviços (orquestração) + (c) contract tests (ports) + (d) unit tests (invariantes)
- Referência detalhada: `./spec.md` e `./research.md`

### Diagrams (UML via Mermaid)

<!--
  ACTION REQUIRED: Include Mermaid diagrams as the source of truth.
  Minimum: an architecture flowchart and a domain model class diagram.
-->

#### Architecture

```mermaid
flowchart LR
  subgraph Adapters
    CLI[CLI / SDK Adapter]
  end

  subgraph Services
    Svc[Use-case Service]
  end

  subgraph Repositories
    Repo[(Repository Interface)]
  end

  Ext[(External System / Storage)]

  CLI --> Svc --> Repo --> Ext
```

#### Domain Model

```mermaid
classDiagram
  class Entity1 {
    +id
  }
  class Entity2 {
    +id
  }
  Entity1 "1" --> "0..*" Entity2 : relates_to
```

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)

Notes:
- `research.md` já captura as decisões de repositories/UoW/services/in-memory + contract tests e estabilidade de API.
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
src/
  eo_lib/
    domain/
      models/
      repositories/
      services/
      errors.py
    schemas/
    persistence/
      memory/
      sqlalchemy/

tests/
  unit/
  contract/
```

**Structure Decision**: Single reusable library package. Domain ports live in `domain/`; adapters live in `persistence/`; tests split into unit vs contract to keep port semantics stable across implementations.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
