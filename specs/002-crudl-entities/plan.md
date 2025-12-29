# Implementation Plan: CRUD+L For Domain Entities

**Branch**: `002-crudl-entities` | **Date**: 2025-12-28 | **Spec**: `specs/002-crudl-entities/spec.md`
**Input**: Feature specification from `/specs/002-crudl-entities/spec.md`

## Summary

Add a consistent CRUD+L public API surface for all domain entities (Organization, Person, Role, Project, Team) and aggregate-owned value objects (TeamMembership, TeamPurpose).

The service layer is the use-case layer (per constitution v1.6.0): each entity/aggregate gets a dedicated service that orchestrates repository operations and enforces invariants; repositories remain data-access only.

## Technical Context

**Language/Version**: Python 3.11+ (repo currently runs tests on Python 3.13)
**Primary Dependencies**: Pydantic v2 (DTOs), SQLAlchemy 2.x + Alembic (persistence adapter)
**Storage**: In-memory adapter (for tests) + SQLAlchemy adapter (SQLite in tests; intended Postgres in production)
**Testing**: pytest (unit + contract)
**Project Type**: Python library (src-layout)

## Constitution Check

*GATE: Must pass before implementation.*

- No controllers inside the library.
- TDD is mandatory.
- DRY / Rule of Three.
- **Service-per-entity rule**: every entity/aggregate must have a service that implements use-cases.

## Design Capture (IEEE SDD-style)

### Design Summary

Introduce a uniform CRUD+L contract at the service layer, backed by repository ports and implemented consistently across adapters. Keep business rules and cross-entity validation in services; keep repositories as persistence abstractions.

### Decomposition

- Models: Organization, Person, Role, Project, Team (+ TeamMembership, TeamPurpose)
- Services:
  - `OrganizationService`, `PersonService`, `RoleService`, `ProjectService`, `TeamService`
  - Each service provides CRUD+L for its entity; `TeamService` additionally manages memberships/purposes.
- Repositories:
  - Repository ports for each entity with CRUD+L primitives.
  - Adapters implement the ports (memory + SQLAlchemy).
- Adapters:
  - `eo_lib.persistence.memory` and `eo_lib.persistence.sqlalchemy`

### Interfaces & Contracts

- Public API:
  - Service methods for create/get/update/delete/list per entity.
  - Repository ports expanded to support delete/list where missing.
  - UnitOfWork exposes repositories.
- Error model:
  - `ValidationError` for invariant violations
  - `NotFoundError` for missing entities
  - `RepositoryError` for persistence failures

### Traceability

- FR-001..FR-007 → per-entity services + repository ports + adapter implementations → contract tests per entity
- FR-010..FR-012 → error mapping in services → negative-path tests
- FR-014 → parametrized contract tests across adapters

### Diagrams (UML via Mermaid)

#### Architecture

```mermaid
flowchart LR
  subgraph Services
    OrgSvc[OrganizationService]
    PersonSvc[PersonService]
    RoleSvc[RoleService]
    ProjSvc[ProjectService]
    TeamSvc[TeamService]
  end

  subgraph Repositories
    OrgRepo[(OrganizationRepository)]
    PersonRepo[(PersonRepository)]
    RoleRepo[(RoleRepository)]
    ProjRepo[(ProjectRepository)]
    TeamRepo[(TeamRepository)]
  end

  subgraph Adapters
    Mem[(In-memory)]
    SA[(SQLAlchemy)]
  end

  OrgSvc --> OrgRepo
  PersonSvc --> PersonRepo
  RoleSvc --> RoleRepo
  ProjSvc --> ProjRepo
  TeamSvc --> TeamRepo

  OrgRepo --> Mem
  OrgRepo --> SA
```

#### Domain Model

```mermaid
classDiagram
  class Organization {+id +name}
  class Person {+id +name}
  class Role {+id +organization_id +name}
  class Project {+id +name}
  class Team {+id +organization_id +project_id? +name}
  class TeamMembership {+person_id +role_ids[*]}
  class TeamPurpose {+id +statement}

  Organization "1" --> "0..*" Role
  Organization "1" --> "0..*" Team
  Project "1" --> "0..*" Team
  Team "1" *-- "0..*" TeamMembership
  Team "1" *-- "0..*" TeamPurpose
```

## Project Structure

### Documentation (this feature)

```text
specs/002-crudl-entities/
├── spec.md
├── plan.md
├── checklists/
└── tasks.md
```

### Source Code (repository root)

```text
src/eo_lib/
├── domain/
│   ├── models/
│   ├── services/
│   └── repositories/
└── persistence/
    ├── memory/
    └── sqlalchemy/

tests/
├── unit/
└── contract/
```
