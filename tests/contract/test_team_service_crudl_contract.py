from __future__ import annotations

from eo_lib.domain.models.organization import Organization
from eo_lib.domain.models.person import Person
from eo_lib.domain.models.role import Role
from eo_lib.domain.models.team import Team
from eo_lib.domain.services.team_service import TeamService
from eo_lib.domain.types import OrganizationId, PersonId, RoleId, TeamId


def test_team_service_crudl_including_aggregate_values(uow_factory) -> None:
    service = TeamService(uow_factory)

    team_id = TeamId("t1")
    org_id = OrganizationId("o1")
    person_id = PersonId("p1")
    role_id = RoleId("r1")

    with uow_factory() as uow:
        uow.organizations.add(Organization(id=org_id, name="Org"))
        uow.people.add(Person(id=person_id, name="Alice"))
        uow.roles.add(Role(id=role_id, organization_id=org_id, name="Dev"))
        uow.commit()

    service.create_organizational_team(team_id=team_id, organization_id=org_id, name="Team")

    service.add_membership(team_id=team_id, person_id=person_id, role_ids=[role_id])
    service.add_purpose(team_id=team_id, purpose_id="p1", statement="Ship value")

    loaded = service.get(team_id)
    assert isinstance(loaded, Team)
    assert loaded.id == team_id
    assert loaded.organization_id == org_id
    assert loaded.name == "Team"
    assert [m.person_id for m in loaded.memberships] == [person_id]
    assert [p.statement for p in loaded.purposes] == ["Ship value"]

    assert [t.id for t in service.list()] == [team_id]

    service.update(team_id=team_id, name="Team 2")
    assert service.get(team_id).name == "Team 2"

    service.delete(team_id)
    assert service.list() == []
