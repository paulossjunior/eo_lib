---

description: "Task list for CRUD+L for all domain entities"

---

# Tasks: CRUD+L For Domain Entities

**Input**: Design documents from `specs/002-crudl-entities/`
**Prerequisites**: `specs/002-crudl-entities/plan.md`, `specs/002-crudl-entities/spec.md`

**Tests**: Tests are REQUIRED by the project constitution (TDD is non-negotiable).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Every task MUST include exact file paths

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Ensure feature docs and scope are ready for implementation.

- [X] T001 Confirm plan/spec alignment and finalize scope in specs/002-crudl-entities/plan.md

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Expand repository ports and adapters to support CRUD+L and determinism.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T002 Define CRUD+L repository port methods (get/add/update/delete/list) in src/eo_lib/domain/repositories/ports.py
- [X] T003 Implement CRUD+L + deterministic list ordering for OrganizationRepository in src/eo_lib/persistence/memory/repositories.py
- [X] T004 Implement CRUD+L + deterministic list ordering for PersonRepository in src/eo_lib/persistence/memory/repositories.py
- [X] T005 Implement CRUD+L + deterministic list ordering for RoleRepository in src/eo_lib/persistence/memory/repositories.py
- [X] T006 Implement CRUD+L + deterministic list ordering for ProjectRepository in src/eo_lib/persistence/memory/repositories.py
- [X] T007 Implement delete/list (and deterministic ordering) for TeamRepository in src/eo_lib/persistence/memory/repositories.py
- [X] T008 Implement CRUD+L + deterministic list ordering for OrganizationRepository in src/eo_lib/persistence/sqlalchemy/repositories.py
- [X] T009 Implement CRUD+L + deterministic list ordering for PersonRepository in src/eo_lib/persistence/sqlalchemy/repositories.py
- [X] T010 Implement CRUD+L + deterministic list ordering for RoleRepository in src/eo_lib/persistence/sqlalchemy/repositories.py
- [X] T011 Implement CRUD+L + deterministic list ordering for ProjectRepository in src/eo_lib/persistence/sqlalchemy/repositories.py
- [X] T012 Implement delete/list (and deterministic ordering) for TeamRepository in src/eo_lib/persistence/sqlalchemy/repositories.py
- [X] T013 [P] Add non-empty string validation in src/eo_lib/domain/models/organization.py
- [X] T014 [P] Add non-empty string validation in src/eo_lib/domain/models/person.py
- [X] T015 [P] Add non-empty string validation in src/eo_lib/domain/models/role.py
- [X] T016 [P] Add non-empty string validation in src/eo_lib/domain/models/project.py

**Checkpoint**: Repository ports and both adapters support CRUD+L; list operations are deterministic.

---

## Phase 3: User Story 1 - CRUD+L API For Entities (Priority: P1) 🎯 MVP

**Goal**: Provide a consistent service-layer CRUD+L API for Organization, Person, Role, Project, and Team.

**Independent Test**: On the in-memory backend, the contract tests can create/get/update/list/delete each entity via services, and Team aggregate includes memberships and purposes when loaded.

### Tests for User Story 1 (REQUIRED) ⚠️

> Write these tests FIRST, ensure they FAIL before implementation.

- [X] T017 [P] [US1] Write OrganizationService CRUD+L contract tests in tests/contract/test_organization_service_crudl_contract.py
- [X] T018 [P] [US1] Write PersonService CRUD+L contract tests in tests/contract/test_person_service_crudl_contract.py
- [X] T019 [P] [US1] Write RoleService CRUD+L contract tests in tests/contract/test_role_service_crudl_contract.py
- [X] T020 [P] [US1] Write ProjectService CRUD+L contract tests in tests/contract/test_project_service_crudl_contract.py
- [X] T021 [P] [US1] Write TeamService CRUD+L contract tests in tests/contract/test_team_service_crudl_contract.py

### Implementation for User Story 1

- [X] T022 [P] [US1] Implement OrganizationService CRUD+L in src/eo_lib/domain/services/organization_service.py
- [X] T023 [P] [US1] Implement PersonService CRUD+L in src/eo_lib/domain/services/person_service.py
- [X] T024 [P] [US1] Implement RoleService CRUD+L in src/eo_lib/domain/services/role_service.py
- [X] T025 [P] [US1] Implement ProjectService CRUD+L in src/eo_lib/domain/services/project_service.py
- [X] T026 [US1] Extend TeamService with get/update/delete/list operations in src/eo_lib/domain/services/team_service.py
- [X] T027 [US1] Export new services in src/eo_lib/domain/services/__init__.py
- [X] T028 [US1] Export new services in src/eo_lib/__init__.py

**Checkpoint**: User Story 1 is fully functional and independently testable on the in-memory backend.

---

## Phase 4: User Story 2 - Consistent CRUD+L Across Adapters (Priority: P2)

**Goal**: Ensure the same CRUD+L service contract tests pass on both in-memory and SQLAlchemy adapters.

**Independent Test**: Run the contract test suite with `EO_LIB_ENABLE_SQLALCHEMY_TESTS=1` and confirm all CRUD+L service tests pass for both backends.

- [X] T029 [US2] Enable SQLAlchemy adapter tests in CI by setting EO_LIB_ENABLE_SQLALCHEMY_TESTS=1 in .github/workflows/ci.yml
- [X] T030 [US2] Document backend test matrix and EO_LIB_ENABLE_SQLALCHEMY_TESTS in README.md

**Checkpoint**: CI runs contract tests against both adapters.

---

## Phase 5: User Story 3 - Clear Error Model For CRUD+L (Priority: P3)

**Goal**: Provide consistent errors for not-found, invalid input, and persistence failures.

**Independent Test**: Unit tests verify services raise NotFoundError/ValidationError/RepositoryError consistently across entities.

### Tests for User Story 3 (REQUIRED) ⚠️

- [X] T031 [P] [US3] Add not-found error tests (update/delete missing id) in tests/unit/test_crudl_not_found_errors.py
- [X] T032 [P] [US3] Add validation error tests (blank required fields) in tests/unit/test_crudl_validation_errors.py
- [X] T033 [P] [US3] Add repository error mapping tests using failing UoW/repo in tests/unit/test_crudl_repository_errors.py

### Implementation for User Story 3

- [X] T034 [US3] Enforce NotFoundError for missing entities in src/eo_lib/domain/services/organization_service.py
- [X] T035 [US3] Enforce NotFoundError for missing entities in src/eo_lib/domain/services/person_service.py
- [X] T036 [US3] Enforce NotFoundError for missing entities in src/eo_lib/domain/services/role_service.py
- [X] T037 [US3] Enforce NotFoundError for missing entities in src/eo_lib/domain/services/project_service.py
- [X] T038 [US3] Enforce NotFoundError for missing entities in src/eo_lib/domain/services/team_service.py
- [X] T039 [US3] Enforce ValidationError for invalid inputs in src/eo_lib/domain/services/organization_service.py
- [X] T040 [US3] Enforce ValidationError for invalid inputs in src/eo_lib/domain/services/person_service.py
- [X] T041 [US3] Enforce ValidationError for invalid inputs in src/eo_lib/domain/services/role_service.py
- [X] T042 [US3] Enforce ValidationError for invalid inputs in src/eo_lib/domain/services/project_service.py
- [X] T043 [US3] Wrap unexpected persistence exceptions as RepositoryError in src/eo_lib/domain/services/organization_service.py
- [X] T044 [US3] Wrap unexpected persistence exceptions as RepositoryError in src/eo_lib/domain/services/person_service.py
- [X] T045 [US3] Wrap unexpected persistence exceptions as RepositoryError in src/eo_lib/domain/services/role_service.py
- [X] T046 [US3] Wrap unexpected persistence exceptions as RepositoryError in src/eo_lib/domain/services/project_service.py
- [X] T047 [US3] Wrap unexpected persistence exceptions as RepositoryError in src/eo_lib/domain/services/team_service.py

**Checkpoint**: Error behavior is predictable and tested.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Documentation + governance updates after implementation.

- [X] T048 [P] Update CHANGELOG entry for CRUD+L services in CHANGELOG.md
- [X] T049 Update feature checklist status after implementation in specs/002-crudl-entities/checklists/requirements.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)** → **Foundational (Phase 2)** → **US1 (Phase 3)** → **US2 (Phase 4)** and **US3 (Phase 5)** → **Polish (Phase 6)**

### User Story Dependencies

- **US1 (P1)**: Depends on Phase 2
- **US2 (P2)**: Depends on US1 (service contract tests exist) and Phase 2 (adapters implement ports)
- **US3 (P3)**: Depends on US1 (services exist)

---

## Parallel Opportunities

- **Foundational**: T013–T016 can run in parallel (different model files).
- **US1**: T017–T021 and T022–T025 can run in parallel (different test/service files).
- **US3**: T031–T033 can run in parallel (different test files).
- **Polish**: T048 can run in parallel.

---

## Parallel Example: User Story 1

- Tests in parallel: T017–T021 (each in its own file under tests/contract/)
- Services in parallel: T022–T025 (each in its own file under src/eo_lib/domain/services/)

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 2 (Foundational)
2. Implement and pass US1 tests on the in-memory backend
3. Stop and validate US1 independently before proceeding

### Incremental Delivery

1. US1 delivers the service CRUD+L API (MVP)
2. US2 ensures the same tests pass across adapters (CI enforced)
3. US3 hardens failure semantics (clear error model)
