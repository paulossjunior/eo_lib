from __future__ import annotations

from eo_lib.domain.models.organization import Organization
from eo_lib.domain.models.team import Team
from eo_lib.domain.types import OrganizationId, ProjectId, TeamId


def test_team_repository_persists_team_aggregate_including_memberships(uow_factory) -> None:
    team_id = TeamId("t1")
    org_id = OrganizationId("o1")

    with uow_factory() as uow:
        uow.organizations.add(Organization(id=org_id, name="Org"))
        uow.teams.add(Team(id=team_id, organization_id=org_id, name="Team"))
        uow.commit()

    with uow_factory() as uow:
        loaded = uow.teams.get(team_id)
        assert loaded is not None
        assert loaded.id == team_id
        assert loaded.organization_id == org_id
        assert loaded.name == "Team"
        assert loaded.memberships == []


def test_team_repository_persists_purposes(uow_factory) -> None:
    team_id = TeamId("t1")
    org_id = OrganizationId("o1")

    with uow_factory() as uow:
        uow.organizations.add(Organization(id=org_id, name="Org"))
        team = Team(id=team_id, organization_id=org_id, name="Team")
        team.add_purpose(purpose_id="p1", statement="Ship value")
        uow.teams.add(team)
        uow.commit()

    with uow_factory() as uow:
        loaded = uow.teams.get(team_id)
        assert loaded is not None
        assert [p.statement for p in loaded.purposes] == ["Ship value"]


def test_team_repository_lists_by_project_and_organization(uow_factory) -> None:
    from eo_lib.domain.models.project import Project

    team_org = TeamId("t-org")
    team_proj = TeamId("t-proj")
    org_id = OrganizationId("o1")
    project_id = ProjectId("p1")

    with uow_factory() as uow:
        uow.organizations.add(Organization(id=org_id, name="Org"))
        uow.projects.add(Project(id=project_id, name="Project"))

        t1 = Team(id=team_org, organization_id=org_id, name="Org Team")
        t2 = Team(id=team_proj, organization_id=org_id, project_id=project_id, name="Project Team")
        uow.teams.add(t1)
        uow.teams.add(t2)
        uow.commit()

    with uow_factory() as uow:
        by_org = uow.teams.list_by_organization(org_id)
        assert sorted([str(t.id) for t in by_org]) == ["t-org", "t-proj"]

        by_project = uow.teams.list_by_project(project_id)
        assert [str(t.id) for t in by_project] == ["t-proj"]
