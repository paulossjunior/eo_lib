# EO Lib

Earth Observation library intended to be imported by other applications.

## Install

### From GitHub Packages

1. Configure pip to use GitHub Packages (replace `OWNER`):

- `~/.config/pip/pip.conf` (Linux/macOS) or `%APPDATA%\pip\pip.ini` (Windows):

```ini
[global]
index-url = https://pypi.org/simple
extra-index-url = https://pypi.pkg.github.com/OWNER
```

2. Authenticate with a token that has `read:packages`:

- `export PIP_EXTRA_INDEX_URL="https://__token__:YOUR_TOKEN@pypi.pkg.github.com/OWNER/simple"`

3. Install:

- `pip install eo-lib`

## Usage

```python
from eo_lib import __version__

print(__version__)
```

## Team Social Model

This library ships a small domain model for organizations/teams/roles/memberships/purposes, plus a `TeamService`.

### In-memory example

```python
from eo_lib.domain.models.organization import Organization
from eo_lib.domain.models.project import Project
from eo_lib.factories import make_team_service
from eo_lib.domain.types import OrganizationId, ProjectId, TeamId
from eo_lib.persistence.memory.uow import InMemoryUnitOfWork

uow = InMemoryUnitOfWork()
service = make_team_service(lambda: uow)

with uow:
	uow.organizations.add(Organization(id=OrganizationId("o1"), name="Org"))
	uow.projects.add(Project(id=ProjectId("p1"), name="Project"))
	uow.commit()

service.create_project_team(
	team_id=TeamId("t1"),
	organization_id=OrganizationId("o1"),
	project_id=ProjectId("p1"),
	name="Project Team",
)

service.add_purpose(team_id=TeamId("t1"), purpose_id="purpose-1", statement="Ship value")
service.validate_team(TeamId("t1"))
```

### SQLAlchemy example

```python
from eo_lib.factories import make_team_service
from eo_lib.persistence.sqlalchemy.db import create_engine_and_session_factory
from eo_lib.persistence.sqlalchemy.uow import SqlAlchemyUnitOfWork

engine, session_factory = create_engine_and_session_factory("sqlite+pysqlite:///:memory:")
service = make_team_service(lambda: SqlAlchemyUnitOfWork(session_factory))
```

## Configuration (Environment Variables)

This library is configured via environment variables so it can be cleanly imported by other apps.

Supported variables (prefix `EO_LIB_`):

- `EO_LIB_LOG_LEVEL`: `CRITICAL|ERROR|WARNING|INFO|DEBUG` (default: `INFO`)
- `EO_LIB_STRICT`: `true|false` (default: `false`)
- `EO_LIB_DATA_DIR`: path to data directory (optional)

Example:

```bash
export EO_LIB_LOG_LEVEL=DEBUG
export EO_LIB_STRICT=true
export EO_LIB_DATA_DIR=/data/eo
```

```python
from eo_lib import Settings

settings = Settings.from_env()
print(settings)
```

## Architecture

This library follows a “library MVC” interpretation (no controllers in the library):

- **Models**: domain entities/value objects
- **Services**: use-cases and orchestration (service-per-entity for entity operations)
- **Repositories**: data access abstractions (interfaces + implementations)
- **Adapters**: I/O boundaries (CLI/SDK bridges). Thin; no business logic.
- **Factories**: composition root helpers for wiring via DI

## Development

- Tests are mandatory (TDD). Run: `python -m pytest`
- SQLAlchemy adapter tests are enabled when `EO_LIB_ENABLE_SQLALCHEMY_TESTS=1`.
  - Example: `EO_LIB_ENABLE_SQLALCHEMY_TESTS=1 python -m pytest`
- Optional: use `uv` for fast dependency management:
	- Create venv: `uv venv`
	- Install dev deps: `uv pip install -e '.[dev]'`
	- Run tests: `uv run python -m pytest`
- Formatting/linting are expected (see constitution).

See the constitution: [.specify/memory/constitution.md](.specify/memory/constitution.md)
