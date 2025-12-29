# Research: Clean Architecture patterns for a reusable Python domain library

**Feature**: 001-team-social-model  
**Date**: 2025-12-28  
**Goal**: Define clean, testable architecture patterns for a reusable domain library that models: **Person, Team, TeamMembership, Role, Organization, Project, TeamPurpose**.

This document is written as a set of **decisions + rationale** so implementation choices remain consistent over time.

---

## Decision A — Layering and dependency direction

**Decision**
- Use a Clean Architecture / Hexagonal (Ports & Adapters) split:
  - **Domain**: entities, value objects, domain rules/invariants, domain errors.
  - **Application** (service layer): use-cases orchestration, transactions, repositories (ports), and DTO mapping.
  - **Adapters**: persistence implementations (SQLAlchemy), optional serialization/IO adapters.

**Rationale**
- Keeps the domain reusable across apps (FR-010) and avoids ORM/framework leakage.
- Enables fast unit tests (domain + application) and separable contract tests (ports).

**Hard rule**
- `domain` must not import from `schemas` or `persistence`.

---

## Decision B — Aggregate boundaries and “what repositories store”

**Decision**
- Treat **Team** as the primary **aggregate root** for this feature:
  - Team owns: **TeamPurpose(s)** and **TeamMembership(s)**.
  - Membership uniqueness is enforced inside Team: unique by `(person_id, team_id)` (with `team_id` implicit when stored in Team).
- Treat **Organization** and **Project** as separate aggregates with **references** to Team IDs (not object graphs).
- Treat **Person** and **Role** as reference entities identified by ID and validated by application services when needed.

**Rationale**
- This fits your P1 story: memberships and roles are meaningful primarily “inside” a Team.
- Avoids exploding object graphs (Team→Org→Projects→Teams→…) and makes persistence simpler.
- Repositories become clearer: `TeamRepository` persists the Team aggregate including purposes/memberships.

**Implication**
- Cross-aggregate rules (e.g., “Role belongs to Organization of the Team”) are enforced in the **application service** with repositories, not by deep domain navigation.

---

## Decision C — Repository interfaces (ports): small, capability-based

**Decision**
- Define repository interfaces in `domain.repositories` using `typing.Protocol` (or `abc.ABC` if you prefer runtime enforcement).
- Prefer **capability-based** repos (aligned to use cases) over “god repositories”.
- Keep repository methods **synchronous** unless you have a clear async requirement (Python sync is simpler and works with SQLAlchemy 2.x).

**Recommended ports (minimal set)**
- `TeamRepository` (aggregate):
  - `get(team_id) -> Team | None`
  - `add(team: Team) -> None`
  - `update(team: Team) -> None` (or rely on `add` upsert semantics)
  - `list_by_organization(organization_id) -> list[Team]` (supports FR-009)
  - `list_by_project(project_id) -> list[Team]` (supports FR-009; only for project teams)
- `PersonRepository`:
  - `get(person_id) -> Person | None`
- `RoleRepository`:
  - `get(role_id) -> Role | None`
  - `list_by_organization(organization_id) -> list[Role]`
- `OrganizationRepository`:
  - `get(organization_id) -> Organization | None`
- `ProjectRepository`:
  - `get(project_id) -> Project | None`

**Rationale**
- Ports should reflect *what the application needs*, not how the database works.
- Returning domain objects keeps application services independent from persistence models.

**Error model (recommended)**
- Repositories may raise only:
  - `NotFound` if you choose strict getters (or return `None` instead).
  - `ConcurrencyError` (optional; only if optimistic locking/versioning is implemented).
  - `RepositoryError` for unexpected storage failures.

---

## Decision D — Service layer: use-cases as explicit commands/queries

**Decision**
- Implement application services that expose *use-cases*, not CRUD.
- Each use-case takes a command/params object and returns a result object (DTOs can be Pydantic at the edges, but services should accept plain Python types too if you want library flexibility).

**Minimal service API for your feature**
- `TeamService.create_team(...)`
- `TeamService.add_purpose(team_id, statement, ...)`
- `TeamService.add_membership(team_id, person_id, role_ids, ...)`
- `TeamService.list_memberships_by_person(person_id, ...)`
- `TeamService.list_memberships_by_team(team_id, ...)`
- `TeamService.validate_team(team_id, ...)` (or `finalize_team`)

**Rationale**
- Use-cases match acceptance scenarios and preserve invariants (FR-008).
- Keeps consumers from having to understand internal relationships.

**Where validations live**
- **Domain**: invariants that don’t require IO (e.g., “team must have ≥1 purpose to be valid”, “membership must have ≥1 role”).
- **Application service**: invariants requiring IO (e.g., “roles exist and belong to org”, “person exists”).

---

## Decision E — Unit of Work (UoW): transaction boundary and dependency bundle

**Decision**
- Use a UoW interface to:
  - Provide a transaction boundary (`commit`, `rollback`)
  - Bundle repositories needed by a use-case
  - Support `with uow:` usage

**Recommended UoW shape**
- `class UnitOfWork(Protocol):`
  - `teams: TeamRepository`
  - `people: PersonRepository`
  - `roles: RoleRepository`
  - `organizations: OrganizationRepository`
  - `projects: ProjectRepository`
  - `def __enter__(self) -> Self: ...`
  - `def __exit__(self, exc_type, exc, tb) -> None: ...`
  - `def commit(self) -> None: ...`
  - `def rollback(self) -> None: ...`

**Rationale**
- A clean place to decide “what is atomic”.
- Enables swapping persistence and makes tests fast.
- Prevents leaking SQLAlchemy session semantics into application services.

**Decision: commit discipline**
- Application services call `commit()` exactly once per successful use-case.
- On exceptions, UoW rolls back.

---

## Decision F — In-memory implementations for tests (fast and deterministic)

**Decision**
- Provide **in-memory repositories + in-memory UoW** in `tests/` or in a `eo_lib.adapters.memory` module (your choice), used for:
  - unit tests of service layer
  - contract tests for repository ports

**Implementation guidance**
- Store aggregates as:
  - dicts keyed by ID (e.g., `dict[TeamId, Team]`).
- To avoid tests passing due to shared references, use one of:
  - deep copy on `get`/`add`/`update`, or
  - treat domain objects as immutable/frozen dataclasses.
- Enforce the same uniqueness constraints as production:
  - membership uniqueness per team
  - role list non-empty

**Rationale**
- Unit tests should not need SQLAlchemy or a database.
- In-memory adapters are perfect for TDD and clarify port semantics.

---

## Decision G — Contract tests for repositories and UoW

**Decision**
- Write **contract tests** once against repository *interfaces* and run them against multiple implementations:
  - In-memory repos (always)
  - SQLAlchemy repos (later)

**What contract tests should cover**
- `TeamRepository` contract:
  - `add` then `get` returns equivalent Team
  - `update` persists changes
  - `list_by_organization` returns only teams for that organization
  - membership + purpose collections persist as expected
- UoW contract:
  - changes are visible after `commit`
  - on exception, `rollback` prevents partial writes

**How to structure tests (pytest pattern)**
- Use a base test suite parametrized by a fixture:
  - `@pytest.fixture(params=["memory", "sqlalchemy"])` returning a `uow_factory`
- Or: define a `contract/` test folder and run it twice in CI with different markers.

**Rationale**
- Contract tests keep ports stable and prevent adapter regressions.
- They also become a “specification” of repository semantics.

---

## Decision H — Stable public API for a reusable library

**Decision**
- Maintain a clear boundary between:
  - public API: stable imports from `eo_lib` (and optionally a small number of subpackages)
  - internal modules: everything else is private-by-convention

**Recommended API stability rules**
1. **Single import surface**: export stable symbols from `eo_lib/__init__.py` (or a small `eo_lib.team_social` package) and keep internal paths changeable.
2. **Avoid leaking adapters**: do not expose SQLAlchemy models/Session types as part of public API.
3. **Typed contracts**: repository and UoW interfaces are part of the public API once published.
4. **Semantic versioning discipline**:
   - patch: bugfixes, behavior-preserving
   - minor: additive API (new methods, new fields with defaults)
   - major: breaking changes
5. **Deprecation policy**:
   - keep deprecated API for ≥1 minor version
   - emit `DeprecationWarning` with migration hint
6. **Golden tests for API**:
   - keep `tests/unit/test_imports.py` as a “public surface” test and add imports for the domain/service symbols you commit to.

**Rationale**
- Consumers depend on imports; stable import paths are as important as stable behavior.
- Keeping adapters internal lets you refactor persistence freely.

---

## Decision I — Practical mapping to your entities

**Entity responsibilities (recommended)**
- `Person`: identity + name; no persistence concerns.
- `Organization`: context boundary; holds recognized roles.
- `Role`: belongs to an organization.
- `TeamPurpose`: value-like object; belongs to a team.
- `TeamMembership`: belongs to a team; references person + one-or-more roles.
- `Team`:
  - owns purposes and memberships
  - ensures membership uniqueness
  - exposes intent-revealing methods: `add_purpose`, `add_member`, `memberships_by_person`
- `Project`:
  - associates one-or-more team IDs (project teams)

**Rationale**
- Matches your stories and keeps invariants close to the data they protect.

---

## Summary of decisions

- Domain is framework-free; repositories and UoW are ports in the domain.
- Team is the aggregate root; memberships/purposes are owned collections.
- Services orchestrate cross-aggregate validation and commit via UoW.
- In-memory adapters power unit tests and act as a reference implementation.
- Contract tests lock down semantics across adapters.
- Public API is a small, curated surface; internal modules can refactor freely.
