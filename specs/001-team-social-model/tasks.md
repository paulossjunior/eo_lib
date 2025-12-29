---

description: "Task list for implementing the Team Social Model domain library"
---

# Tasks: Modelo Conceitual de Times (001-team-social-model)

**Input**: Design documents from `/specs/001-team-social-model/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md

**Tests**: Tests are REQUIRED by the project constitution (TDD is non-negotiable).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `- [ ] [TaskID] [P?] [Story?] Description with file path`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[US#]**: Which user story this task belongs to (US1, US2, US3)
- All tasks include exact file paths

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Align repository/package structure and dependencies for a reusable domain library.

- [X] T001 Update dependencies (Pydantic v2, SQLAlchemy 2.x, Alembic, psycopg3) in pyproject.toml
- [X] T002 [P] Add `uv` workflow/docs for dependency management in README.md (and optionally uv.lock)
- [X] T003 Create package structure per plan in src/eo_lib/domain/{models,repositories,services} and src/eo_lib/{schemas,persistence/{memory,sqlalchemy}}
- [X] T004 [P] Add package exports for the new public API surface in src/eo_lib/__init__.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core architecture + contracts that every user story depends on.

- [X] T005 Create domain error types in src/eo_lib/domain/errors.py (ValidationError, NotFoundError, RepositoryError)
- [X] T006 Create ID types and shared typing helpers in src/eo_lib/domain/types.py (e.g., TeamId, PersonId, RoleId, OrganizationId, ProjectId)
- [X] T007 Create repository port protocols in src/eo_lib/domain/repositories/ports.py (TeamRepository, PersonRepository, RoleRepository, OrganizationRepository, ProjectRepository)
- [X] T008 Create Unit of Work port in src/eo_lib/domain/repositories/uow.py (context-manager + commit/rollback + repo attributes)
- [X] T009 [P] Implement in-memory repositories in src/eo_lib/persistence/memory/repositories.py (reference adapter for TDD)
- [X] T010 [P] Implement in-memory Unit of Work in src/eo_lib/persistence/memory/uow.py (atomic commit discipline)
- [X] T011 [P] Add Pydantic DTO scaffolding in src/eo_lib/schemas/inputs.py and src/eo_lib/schemas/outputs.py (commands/results only; no domain logic)
- [X] T012 [P] Add SQLAlchemy base + engine/session factory in src/eo_lib/persistence/sqlalchemy/db.py
- [X] T013 [P] Add Alembic configuration files alembic.ini and src/eo_lib/persistence/sqlalchemy/alembic/env.py
- [X] T014 [P] Add SQLAlchemy models placeholder module src/eo_lib/persistence/sqlalchemy/models.py (DeclarativeBase, metadata)
- [X] T015 [P] Add SQLAlchemy mappers module src/eo_lib/persistence/sqlalchemy/mappers.py (domain↔ORM conversions)
- [X] T016 [P] Add SQLAlchemy repository implementations skeleton in src/eo_lib/persistence/sqlalchemy/repositories.py
- [X] T017 Add contract test suite skeleton in tests/contract/test_repository_contracts.py (parametrize over memory/sqlalchemy adapters)
- [X] T018 [P] Add pytest fixtures for UoW factories in tests/conftest.py (memory + sqlalchemy)
- [X] T019 Update CI to run contract tests (and, if needed, Postgres service) in .github/workflows/ci.yml

**Checkpoint**: Foundation ready (ports + adapters + test harness exist) — user story work can begin.

---

## Phase 3: User Story 1 — Representar pertencimento e papéis (Priority: P1) 🎯 MVP

**Goal**: Modelar pessoas, organizações, papéis, times e memberships com papéis explícitos e validação básica.

**Independent Test**: `python -m pytest -k US1` passes and demonstrates: create org/person/team/role, add membership with roles, list by team/person, and errors for invalid membership.

### Tests for User Story 1 (TDD-first)

- [X] T020 [P] [US1] Write domain invariant tests for membership roles non-empty in tests/unit/test_membership_invariants.py
- [X] T021 [P] [US1] Write service tests for add_membership and list_memberships in tests/unit/test_team_service_membership.py
- [X] T022 [P] [US1] Write repository contract tests for persisting team aggregate (purposes empty allowed pre-finalize; memberships persisted) in tests/contract/test_team_repository_contract.py

### Implementation for User Story 1

- [X] T023 [P] [US1] Implement Person model in src/eo_lib/domain/models/person.py
- [X] T024 [P] [US1] Implement Organization model in src/eo_lib/domain/models/organization.py
- [X] T025 [P] [US1] Implement Role model in src/eo_lib/domain/models/role.py
- [X] T026 [P] [US1] Implement TeamMembership model in src/eo_lib/domain/models/membership.py
- [X] T027 [P] [US1] Implement Team model (aggregate root) in src/eo_lib/domain/models/team.py (owns memberships; enforces uniqueness per person)
- [X] T028 [US1] Implement TeamService membership use-cases in src/eo_lib/domain/services/team_service.py (add_membership, list by team/person; cross-aggregate validation via repos)
- [X] T029 [P] [US1] Implement Pydantic input DTOs for membership commands in src/eo_lib/schemas/inputs.py
- [X] T030 [P] [US1] Implement Pydantic output DTOs for membership query results in src/eo_lib/schemas/outputs.py
- [X] T031 [US1] Wire in-memory adapter semantics for membership uniqueness and role checks in src/eo_lib/persistence/memory/repositories.py
- [X] T032 [US1] Implement SQLAlchemy tables for org/person/role/team/membership in src/eo_lib/persistence/sqlalchemy/models.py
- [X] T033 [US1] Implement domain↔ORM mappers for US1 entities in src/eo_lib/persistence/sqlalchemy/mappers.py
- [X] T034 [US1] Implement SQLAlchemy repos + UoW commit discipline for US1 in src/eo_lib/persistence/sqlalchemy/repositories.py and src/eo_lib/persistence/sqlalchemy/uow.py
- [X] T035 [US1] Create Alembic migration for US1 schema in src/eo_lib/persistence/sqlalchemy/alembic/versions/001_us1_initial.py

**Checkpoint**: US1 complete — Memberships and roles work end-to-end against memory + SQLAlchemy adapters.

---

## Phase 4: User Story 2 — Modelar propósitos/intencionalidade do time (Priority: P2)

**Goal**: Garantir que times tenham propósitos e que a validação/finalização do time reflita isso.

**Independent Test**: `python -m pytest -k US2` passes and demonstrates: add purpose(s), validate/finalize team requires ≥1 purpose, list purposes.

### Tests for User Story 2 (TDD-first)

- [X] T036 [P] [US2] Write domain invariant tests for team purpose minimum in tests/unit/test_team_purpose_invariants.py
- [X] T037 [P] [US2] Write service tests for add_purpose and validate/finalize team in tests/unit/test_team_service_purpose.py
- [X] T038 [P] [US2] Extend team repository contract tests to persist purposes in tests/contract/test_team_repository_contract.py

### Implementation for User Story 2

- [X] T039 [P] [US2] Implement TeamPurpose model in src/eo_lib/domain/models/purpose.py
- [X] T040 [US2] Extend Team aggregate to manage purposes in src/eo_lib/domain/models/team.py (add_purpose, validate)
- [X] T041 [US2] Extend TeamService purpose use-cases in src/eo_lib/domain/services/team_service.py
- [X] T042 [P] [US2] Add Pydantic DTOs for purpose commands/results in src/eo_lib/schemas/inputs.py and src/eo_lib/schemas/outputs.py
- [X] T043 [US2] Extend memory adapter to persist purposes in src/eo_lib/persistence/memory/repositories.py
- [X] T044 [US2] Extend SQLAlchemy schema for purposes + relationship in src/eo_lib/persistence/sqlalchemy/models.py
- [X] T045 [US2] Extend mappers for purposes in src/eo_lib/persistence/sqlalchemy/mappers.py
- [X] T046 [US2] Extend SQLAlchemy repositories/UoW for purposes in src/eo_lib/persistence/sqlalchemy/repositories.py
- [X] T047 [US2] Create Alembic migration for US2 schema changes in src/eo_lib/persistence/sqlalchemy/alembic/versions/002_us2_purposes.py

**Checkpoint**: US2 complete — Purposes are persisted and required for team validation.

---

## Phase 5: User Story 3 — Contextualizar times em projetos e organizações (Priority: P3)

**Goal**: Distinguir time de projeto e time organizacional, relacionando projetos a times.

**Independent Test**: `python -m pytest -k US3` passes and demonstrates: project teams require project association; list project teams by project; organizational teams belong to org.

### Tests for User Story 3 (TDD-first)

- [X] T048 [P] [US3] Write domain invariant tests for project team requires project in tests/unit/test_project_team_invariants.py
- [X] T049 [P] [US3] Write service tests for associating teams to projects/orgs in tests/unit/test_team_service_project_org.py
- [X] T050 [P] [US3] Add repository contract tests for list_by_project and list_by_organization in tests/contract/test_team_repository_contract.py

### Implementation for User Story 3

- [X] T051 [P] [US3] Implement Project model in src/eo_lib/domain/models/project.py
- [X] T052 [P] [US3] Implement team context specialization types (ProjectTeam/OrganizationalTeam) in src/eo_lib/domain/models/team_context.py
- [X] T053 [US3] Extend TeamRepository port for list_by_project/list_by_organization in src/eo_lib/domain/repositories/ports.py
- [X] T054 [US3] Extend TeamService use-cases for project/org context in src/eo_lib/domain/services/team_service.py
- [X] T055 [P] [US3] Add DTOs for project/org context commands/results in src/eo_lib/schemas/inputs.py and src/eo_lib/schemas/outputs.py
- [X] T056 [US3] Extend memory adapter for project/org queries in src/eo_lib/persistence/memory/repositories.py
- [X] T057 [US3] Extend SQLAlchemy schema for projects + team context (discriminator or linking tables) in src/eo_lib/persistence/sqlalchemy/models.py
- [X] T058 [US3] Extend mappers for project/org context in src/eo_lib/persistence/sqlalchemy/mappers.py
- [X] T059 [US3] Extend SQLAlchemy repositories for project/org queries in src/eo_lib/persistence/sqlalchemy/repositories.py
- [X] T060 [US3] Create Alembic migration for US3 schema changes in src/eo_lib/persistence/sqlalchemy/alembic/versions/003_us3_project_org.py

**Checkpoint**: US3 complete — Project and organizational context work end-to-end.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Stabilize the public API, docs, and CI for release.

- [X] T061 [P] Export stable public symbols for this feature in src/eo_lib/__init__.py (models, ports, services, errors)
- [X] T062 [P] Update README usage examples for this module (domain + repositories + UoW) in README.md
- [X] T063 [P] Add API surface import test in tests/unit/test_imports.py (ensure stable imports)
- [X] T064 Add Quickstart scenarios for consumers in specs/001-team-social-model/quickstart.md
- [X] T065 Ensure CHANGELOG entry for released version and tag workflow is documented in CHANGELOG.md
- [X] T066 [P] Add GitHub Packages install notes specific to this feature’s API surface in README.md

---

## Dependencies & Execution Order

### Phase Dependencies

- Setup (Phase 1) → Foundational (Phase 2) → User Stories (Phases 3–5) → Polish (Phase 6)

### User Story Dependencies

- US1 is the MVP baseline; US2 and US3 should build on the same Team aggregate and repos.
- US2 depends on Team aggregate existence (from US1) but should remain independently testable once implemented.
- US3 depends on ports/adapters and adds project/org context; keep logic in services + domain models.

### Parallel Opportunities

- Within Phase 2, tasks marked [P] can be implemented in parallel (different modules).
- Within each story, tests and models are heavily parallelizable ([P]) before service wiring.

---

## Parallel Example (US1)

- [ ] (in parallel) T020, T021, T022 (tests)
- [ ] (in parallel) T023, T024, T025, T026, T027 (models)
- [ ] then T028 (service) → T031/34 (adapters) → T035 (migration)

---

## Implementation Strategy

### MVP First

- Implement Phase 1 + Phase 2 + US1 (Phase 3) and stop to validate the library in memory + SQLAlchemy.

### Incremental Delivery

- Add US2, then US3; each user story remains independently testable via pytest.

