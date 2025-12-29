<!--
SYNC IMPACT REPORT
==================
Version change: 1.6.0 → 1.7.0
Last amended: 2025-12-28

Modified principles:
- III. Design Patterns & Best Practices (expanded): DI required for dependency management; factories required for composition/wiring

Modified guidelines:
- None

Modified standards:
- None

Added sections:
- None

Removed sections:
- None

Templates requiring updates:
✅ .specify/templates/spec-template.md (updated): design requires DI + factory-based composition
✅ .specify/templates/plan-template.md (updated): design requires DI + factory-based composition
✅ .specify/templates/tasks-template.md (updated): sample tasks include factory/composition work

Commands requiring updates:
⚠ None found at .specify/templates/commands/ (directory not present in this repo)

Follow-up TODOs:
- None
-->

# EO Lib Constitution

## Core Principles

### I. Library-First Architecture

Every feature MUST be developed as a standalone, reusable library with clear boundaries and minimal coupling.

**Requirements**:
- Libraries MUST be self-contained with explicit dependencies
- Each library MUST have a single, well-defined purpose (Single Responsibility Principle)
- Libraries MUST be independently testable without requiring the entire system
- Clear interfaces MUST be defined using abstract base classes or protocols
- No organizational-only libraries - each MUST provide concrete functionality

**Rationale**: Modular architecture enables independent development, testing, and reuse while reducing system complexity and improving maintainability.

### II. Clean Code & Documentation (NON-NEGOTIABLE)

All code MUST adhere to clean code principles with comprehensive documentation explaining the "why" behind implementation decisions.

**Requirements**:
- Code MUST be self-documenting with meaningful names (variables, functions, classes)
- Functions MUST do one thing well (Single Responsibility Principle)
- Maximum function length: 20 lines (excluding docstrings); exceptions require justification
- Maximum class complexity: McCabe complexity ≤ 10
- Every public interface MUST have docstrings explaining purpose, parameters, returns, and raises
- Complex algorithms MUST include inline comments explaining the approach and rationale
- README files MUST exist for each major module explaining architecture and usage

**Rationale**: Code is read far more often than written. Clear, documented code reduces cognitive load, prevents bugs, and enables effective collaboration.

### III. Design Patterns & Best Practices

Code MUST utilize established design patterns where appropriate and follow SOLID principles.

**Requirements**:
- SOLID principles MUST be followed:
  - **S**ingle Responsibility: One reason to change
  - **O**pen/Closed: Open for extension, closed for modification
  - **L**iskov Substitution: Subtypes must be substitutable for base types
  - **I**nterface Segregation: Many specific interfaces over one general
  - **D**ependency Inversion: Depend on abstractions, not concretions
- Apply Gang of Four patterns where beneficial (Factory, Strategy, Observer, etc.)
- Dependency Injection is REQUIRED for managing object dependencies:
  - Classes with dependencies MUST receive them via constructor injection (or injected callables)
  - Classes MUST NOT instantiate their concrete dependencies internally (no hidden `Foo()` inside business logic)
  - Dependencies MUST be typed as abstractions (protocols/ABCs), not concrete implementations
- Factory-based creation is REQUIRED for composition/wiring:
  - Object graphs (services, unit-of-work, repositories, adapters) MUST be created via factory functions at a
    composition root (e.g., `eo_lib.factories`)
  - Consuming applications SHOULD use these factories instead of directly instantiating services/adapters
  - Tests MAY instantiate classes directly when doing so improves clarity and keeps tests focused
- Prefer composition over inheritance
- Repository + Service layering MUST be used for business features:
  - **Repositories** encapsulate persistence/external data access behind interfaces
  - **Services** implement use-cases and orchestrate domain logic; services depend on repository interfaces
  - **Service layer implements use-cases**: business operations MUST live in services, not repositories
  - **Service-per-entity rule**: each domain entity (and each aggregate root) MUST have a dedicated service
    responsible for its use-cases, including CRUD+L where applicable (e.g., OrganizationService, PersonService)
    - Thin entity services are acceptable (wrapping a repository) if no additional rules exist
    - Repositories MUST remain data access only (no business rules)
  - Domain models MUST NOT depend on infrastructure or external SDKs
- Apply Repository pattern for data access
- Use Adapter pattern for external integrations
- MVC for a library MUST be interpreted as:
  - **Model**: domain entities/value objects
  - **Service**: use-case/application layer
  - **Repository**: data access abstraction
  - **Adapter**: I/O boundary (CLI, API wrappers, SDK bridges)
  - **Controllers are prohibited inside this library** (no framework controllers / HTTP handlers as core logic)
    - If a consuming application needs controllers, they live in the app, not in this library.

**Rationale**: Design patterns provide proven solutions to recurring problems, improving code maintainability, testability, and team communication through shared vocabulary.

### IV. Anti-Pattern Avoidance (NON-NEGOTIABLE)

Code MUST be free of common anti-patterns and code smells; violations block merge.

**Prohibited Anti-Patterns**:
- God Objects (classes exceeding 300 lines or 15 methods)
- Spaghetti Code (deeply nested conditionals > 3 levels)
- Lava Flow (dead code, commented-out code blocks)
- Golden Hammer (using same solution for every problem)
- Cargo Cult Programming (copying code without understanding)
- Magic Numbers (unexplained literal values)
- Primitive Obsession (using primitives instead of small objects)
- Feature Envy (methods using more data from other classes than their own)

**Detection & Prevention**:
- Pre-commit hooks MUST run linters (pylint, flake8, mypy for Python)
- Code complexity metrics MUST be checked in CI/CD
- Code reviews MUST explicitly check for anti-patterns
- Refactoring MUST be prioritized when anti-patterns detected

**Rationale**: Anti-patterns introduce technical debt, reduce maintainability, increase bug likelihood, and harm long-term project health.

### V. Test-First Development (NON-NEGOTIABLE)

All features MUST be developed using Test-Driven Development (TDD) methodology.

**Requirements**:
- Tests MUST be written and approved by stakeholders BEFORE implementation
- Red-Green-Refactor cycle strictly enforced:
  1. **Red**: Write failing test
  2. **Green**: Write minimal code to pass
  3. **Refactor**: Improve code while keeping tests green, including removing duplication (DRY)
- Test coverage MUST be ≥ 90% for new code
- Tests MUST cover:
  - **Unit Tests**: Individual functions/methods (pytest, unittest)
  - **Integration Tests**: Component interactions
  - **Contract Tests**: API/library interfaces
  - **Edge Cases**: Boundary conditions, error scenarios

**Testing Hierarchy**:
1. Contract tests for new libraries or API changes
2. Integration tests for cross-component communication
3. Unit tests for business logic
4. Edge case tests for error handling

**Rationale**: TDD ensures requirements are testable, reduces bugs, provides living documentation, enables confident refactoring, and improves design quality through testability constraints.

### VIII. DRY & Duplication Control (NON-NEGOTIABLE)

The codebase MUST avoid unnecessary duplication and MUST refactor repeated logic into
shared, well-named abstractions.

**Requirements**:
- Copy/paste duplication is prohibited for non-trivial logic.
- Apply the **Rule of Three**:
  - 1st time: write it
  - 2nd time: tolerate it (if it improves clarity)
  - 3rd time: refactor into a shared function/class/module
- Shared abstractions MUST remain small and cohesive:
  - No “utils dumping grounds” or new god-modules
  - Name abstractions after the domain behavior they express
- DRY refactors MUST NOT weaken correctness:
  - tests MUST cover the extracted behavior
  - extracted code MUST preserve semantics for all call sites

**Rationale**: Duplication multiplies bug surface area and slows refactoring. DRY keeps
behavior consistent and reduces long-term maintenance cost.

### VI. Observability & Logging

All components MUST implement structured logging and monitoring for production debugging.

**Requirements**:
- Structured logging MUST be used (JSON format preferred)
- Log levels MUST be appropriate:
  - **DEBUG**: Detailed diagnostic information
  - **INFO**: General informational events
  - **WARNING**: Potentially harmful situations
  - **ERROR**: Error events that might still allow continued execution
  - **CRITICAL**: Severe errors causing premature termination
- Sensitive data MUST NOT be logged (credentials, PII)
- Performance-critical operations MUST log execution time
- External integrations MUST log requests/responses (sanitized)
- Correlation IDs MUST be used for distributed tracing

**Rationale**: Observability enables rapid debugging in production, performance optimization, and proactive issue detection without deploying debug builds.

### VII. Versioning & API Stability

All libraries and APIs MUST follow semantic versioning with clear deprecation policies.

**Requirements**:
- Semantic versioning (MAJOR.MINOR.PATCH) MUST be used:
  - **MAJOR**: Breaking changes, incompatible API modifications
  - **MINOR**: New features, backward-compatible additions
  - **PATCH**: Bug fixes, backward-compatible corrections
- Breaking changes MUST:
  - Be documented in CHANGELOG.md
  - Include migration guide
  - Provide deprecation warnings for at least one MINOR version
- API stability guarantees:
  - Public APIs considered stable after 1.0.0
  - Experimental features MUST be clearly marked
  - Internal APIs may change without version bump

**Rationale**: Predictable versioning builds user trust, enables safe upgrades, and provides clear communication about compatibility and required migration effort.

## Code Quality Standards

### Design Documentation (IEEE SDD-style)

Design documentation MUST follow an IEEE SDD-inspired structure (clear, traceable, reviewable).

**Where it lives**:
- Feature-level design MUST be captured in `specs/###-feature/spec.md` and `specs/###-feature/plan.md`
- Module-level design MUST be captured in module README(s) where appropriate

**Minimum required content (for any non-trivial feature/library change)**:
- **Purpose & Scope**: what is in/out of scope
- **Context**: assumptions, external systems, dependencies
- **Decomposition**: components/modules and responsibilities (models/services/repositories/adapters)
- **Interfaces**: public APIs, contracts, data shapes, error model
- **Data Design**: key entities, invariants, persistence strategy (via repositories)
- **Behavior / Use-Cases**: flows per user story, including edge cases
- **Quality Attributes**: performance targets, security considerations, observability/logging
- **Traceability**: map each functional requirement (FR-###) to design element(s) and test(s)

**Diagrams (UML via Mermaid) (mandatory for any non-trivial feature/library change)**:
- Diagrams MUST be authored as Mermaid blocks in Markdown (no external images as the primary source).
- Provide at minimum:
  - **Architecture diagram** (Mermaid flowchart) showing adapters → services → repositories → external deps
  - **Model diagram** (Mermaid class diagram) for domain entities/value objects and key relationships
- Diagrams MUST match the library MVC interpretation (models/services/repositories/adapters) and MUST NOT
  introduce controllers within this library.

**Rationale**: IEEE-style SDD structure makes design explicit, reviewable, and keeps implementation
aligned with requirements and tests.

### Static Analysis & Linting

All code MUST pass static analysis checks before merge.

**Python Requirements**:
- **pylint**: Score ≥ 8.5/10
- **flake8**: Zero errors, max-line-length=100
- **mypy**: Strict type checking enabled
- **black**: Code formatting enforced
- **isort**: Import sorting enforced
- **bandit**: Security linting (zero high-severity issues)

**Pre-Commit Hooks**:
- All linters and formatters run automatically
- Tests executed for changed modules
- Commit blocked on failures

### Code Review Standards

All code MUST be reviewed by at least one team member before merge.

**Review Checklist**:
- [ ] Follows all constitution principles
- [ ] No anti-patterns present
- [ ] No unnecessary duplication (DRY); repeated logic is refactored appropriately
- [ ] Design patterns appropriately applied
- [ ] Entity operations implemented via per-entity services (repositories are data access only)
- [ ] Tests exist and pass (TDD followed)
- [ ] Documentation complete and accurate
- [ ] No security vulnerabilities
- [ ] Performance acceptable for use case
- [ ] Follows project coding standards

## Architectural Guidelines

### Layered Architecture

The system MUST follow a layered architecture pattern:

```
┌─────────────────────────────────────┐
│     Adapter Layer (CLI/API/SDK)      │
├─────────────────────────────────────┤
│      Application/Service Layer       │
├─────────────────────────────────────┤
│        Domain/Business Logic         │
├─────────────────────────────────────┤
│     Data Access/Repository Layer     │
├─────────────────────────────────────┤
│    Infrastructure (DB, External)     │
└─────────────────────────────────────┘
```

**Layer Interaction Rules**:
- Each layer MAY only depend on layers below it
- Domain logic MUST NOT depend on infrastructure
- Use Dependency Injection to invert infrastructure dependencies
- Adapters MUST be thin and contain no business logic (no “controller” layer)
- Services MUST contain use-case logic and MUST NOT become god-objects:
  - Prefer per-entity services over one monolithic service
  - Cross-entity coordination MAY live in a dedicated orchestration service

### Module Organization

Projects MUST follow this structure:

```
src/
├── models/          # Domain entities and value objects
├── services/        # Use-cases and orchestration (application layer; service-per-entity)
├── repositories/    # Repository interfaces + implementations (behind interfaces)
├── adapters/        # I/O boundaries (CLI, API wrappers, SDK bridges)
└── lib/             # Shared utilities and helpers

tests/
├── unit/            # Unit tests
├── integration/     # Integration tests
└── contract/        # Contract/API tests
```

## Development Workflow

### Feature Development Process

1. **Specification**: Create detailed spec in `specs/###-feature/spec.md`
2. **Constitution Check**: Verify feature aligns with all principles
3. **Test Writing**: Write comprehensive tests (TDD)
4. **Implementation**: Implement minimal code to pass tests
5. **Refactoring**: Improve code while maintaining green tests
6. **Code Review**: Peer review using review checklist
7. **Quality Gates**: Pass all linters, tests, coverage checks
8. **Merge**: Squash and merge to main branch

### Quality Gates (Block Merge)

- [ ] All tests pass (unit, integration, contract)
- [ ] Code coverage ≥ 90% for new code
- [ ] All linters pass (pylint ≥ 8.5, flake8, mypy)
- [ ] No anti-patterns detected
- [ ] Documentation complete
- [ ] Code review approved
- [ ] No security vulnerabilities (bandit scan clean)

## Release & Distribution

This repository is a Python library intended to be imported by other applications.

**CHANGELOG discipline**:
- Every user-visible change MUST be recorded in CHANGELOG.md under the correct version section.
- Releases MUST be tagged as `vMAJOR.MINOR.PATCH`.

**CI/CD requirements**:
- CI MUST run on every PR and main-branch push and MUST execute the test suite.
- Publishing MUST be automated via GitHub Actions and MUST publish to GitHub Packages.
- A release MUST NOT be published if CI is failing.

## Governance

**Constitutional Authority**: This constitution supersedes all other development practices and guidelines. When conflicts arise, constitutional principles take precedence.

**Amendment Process**:
1. Proposed changes MUST be documented with rationale
2. Changes MUST be reviewed by project maintainers
3. Breaking changes require migration plan for existing code
4. Version MUST be incremented following semantic versioning:
   - **MAJOR**: Principle removal or backward-incompatible governance changes
   - **MINOR**: New principle addition or expanded guidance
   - **PATCH**: Clarifications, typo fixes, non-semantic refinements
5. All amendments MUST update Sync Impact Report
6. Dependent templates/documentation MUST be updated for consistency

**Compliance Review**:
- All pull requests MUST verify constitutional compliance
- Code reviews MUST explicitly check adherence to principles
- Violations MUST be justified or corrected before merge
- Quarterly reviews of constitutional adherence across codebase

**Complexity Justification**:
When constitutional violations are necessary (rare), they MUST be:
- Documented in code comments with rationale
- Tracked in technical debt registry
- Reviewed and approved by project maintainers
- Include plan for future remediation

**Version**: 1.7.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28
