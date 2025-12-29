# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog, and this project follows Semantic Versioning
(SemVer): MAJOR.MINOR.PATCH.

Releases are cut by pushing a tag in the form `vX.Y.Z`.

## [Unreleased]

### Added

- Environment-variable based configuration (`EO_LIB_*`) via `eo_lib.Settings.from_env()`.
- Team Social Model feature (US1–US3): organizations, people, roles, teams, memberships, purposes, and project context.
- SQLAlchemy + Alembic schema/migrations for the Team Social Model (`001_us1_initial`, `002_us2_purposes`, `003_us3_project_org`).
- CRUD+L services for Organization, Person, Role, Project, and Team (service-per-entity use-case layer).
- CRUD+L repository capabilities across in-memory and SQLAlchemy adapters (including deterministic `list()` ordering).

## [1.4.0] - 2025-12-28

### Added

- CI workflow to run tests on pull requests and main branch pushes.
- Publish workflow to deploy the package to GitHub Packages on `v*` tags.
- Minimal Python packaging scaffold (pyproject, src-layout, basic import tests).

## [1.3.0] - 2025-12-28

### Added

- Mandatory UML diagrams authored in Mermaid for design documentation:
  - Architecture flowchart (adapters → services → repositories → external dependencies)
  - Domain model class diagram (entities/value objects and relationships)

### Changed

- Expanded documentation standards to require Mermaid UML diagrams for non-trivial changes.

## [1.2.0] - 2025-12-28

### Added

- IEEE SDD-style design documentation requirements (purpose/scope, decomposition, interfaces, data design,
  behavior/use-cases, quality attributes, and FR-to-design-to-tests traceability).

### Changed

- Spec and plan templates now include mandatory IEEE SDD-style design capture sections.

## [1.1.0] - 2025-12-28

### Added

- Explicit library architecture rules:
  - MVC interpretation for a library: models + services + repositories + adapters
  - Controllers are prohibited inside the library (controllers belong in consuming apps)

### Changed

- Strengthened design pattern requirements to mandate repository + service layering.
- Tasks template now treats tests as required by default under TDD.

## [1.0.0] - 2025-12-28

### Added

- Initial project constitution establishing:
  - Library-first architecture
  - Clean code and anti-pattern avoidance
  - Non-negotiable TDD discipline
  - Observability/logging expectations
  - Versioning and API stability rules

[Unreleased]: https://github.com/${GITHUB_REPOSITORY}/compare/v1.4.0...HEAD
[1.4.0]: https://github.com/${GITHUB_REPOSITORY}/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/${GITHUB_REPOSITORY}/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/${GITHUB_REPOSITORY}/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/${GITHUB_REPOSITORY}/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/${GITHUB_REPOSITORY}/releases/tag/v1.0.0
