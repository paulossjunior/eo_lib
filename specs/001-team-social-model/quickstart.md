# Quickstart — Team Social Model

This feature is a reusable domain library (models/services/ports + adapters).

## Scenario A: In-memory (tests / prototyping)

```python
from eo_lib.domain.models.organization import Organization
from eo_lib.domain.models.project import Project
from eo_lib.domain.services.team_service import TeamService
from eo_lib.domain.types import OrganizationId, ProjectId, TeamId
from eo_lib.persistence.memory.uow import InMemoryUnitOfWork

uow = InMemoryUnitOfWork()
service = TeamService(lambda: uow)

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

## Scenario B: SQLAlchemy Unit of Work (production adapter)

Use `SqlAlchemyUnitOfWork` with a session factory.

```python
from eo_lib.domain.services.team_service import TeamService
from eo_lib.persistence.sqlalchemy.db import create_engine_and_session_factory
from eo_lib.persistence.sqlalchemy.uow import SqlAlchemyUnitOfWork

engine, session_factory = create_engine_and_session_factory("sqlite+pysqlite:///:memory:")

uow_factory = lambda: SqlAlchemyUnitOfWork(session_factory)
service = TeamService(uow_factory)
```

Migrations live under `src/eo_lib/persistence/sqlalchemy/alembic/versions/`.
