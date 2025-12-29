from __future__ import annotations

import pytest

from eo_lib.domain.errors import NotFoundError
from eo_lib.domain.models.organization import Organization
from eo_lib.domain.models.project import Project
from eo_lib.domain.services.team_service import TeamService
from eo_lib.domain.types import OrganizationId, ProjectId, TeamId
from eo_lib.persistence.memory.uow import InMemoryUnitOfWork


def test_create_project_and_org_teams_and_query_by_context() -> None:
    uow = InMemoryUnitOfWork()
    with uow:
        uow.organizations.add(Organization(id=OrganizationId("o1"), name="Org"))
        uow.projects.add(Project(id=ProjectId("p1"), name="Project"))
        uow.commit()

    service = TeamService(lambda: uow)

    service.create_organizational_team(team_id=TeamId("t-org"), organization_id=OrganizationId("o1"), name="Org Team")
    service.create_project_team(
        team_id=TeamId("t-proj"),
        organization_id=OrganizationId("o1"),
        project_id=ProjectId("p1"),
        name="Project Team",
    )

    org_teams = service.list_teams_by_organization(OrganizationId("o1"))
    assert sorted([str(t.id) for t in org_teams]) == ["t-org", "t-proj"]

    project_teams = service.list_teams_by_project(ProjectId("p1"))
    assert [str(t.id) for t in project_teams] == ["t-proj"]


def test_create_project_team_requires_existing_project() -> None:
    uow = InMemoryUnitOfWork()
    with uow:
        uow.organizations.add(Organization(id=OrganizationId("o1"), name="Org"))
        uow.commit()

    service = TeamService(lambda: uow)

    with pytest.raises(NotFoundError):
        service.create_project_team(
            team_id=TeamId("t-proj"),
            organization_id=OrganizationId("o1"),
            project_id=ProjectId("missing"),
            name="Project Team",
        )
