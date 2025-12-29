from __future__ import annotations

import pytest

from eo_lib.domain.errors import NotFoundError, ValidationError
from eo_lib.domain.models.organization import Organization
from eo_lib.domain.models.person import Person
from eo_lib.domain.models.role import Role
from eo_lib.domain.models.team import Team
from eo_lib.domain.services.team_service import TeamService
from eo_lib.domain.types import OrganizationId, PersonId, RoleId, TeamId
from eo_lib.persistence.memory.uow import InMemoryUnitOfWork


def test_add_membership_persists_and_can_list_by_team_and_person() -> None:
    uow = InMemoryUnitOfWork()
    with uow:
        org = Organization(id=OrganizationId("o1"), name="Org")
        person = Person(id=PersonId("p1"), name="Alice")
        role = Role(id=RoleId("r1"), organization_id=org.id, name="Dev")
        team = Team(id=TeamId("t1"), organization_id=org.id, name="Team")

        uow.organizations.add(org)
        uow.people.add(person)
        uow.roles.add(role)
        uow.teams.add(team)
        uow.commit()

    service = TeamService(lambda: uow)

    service.add_membership(team_id=TeamId("t1"), person_id=PersonId("p1"), role_ids=[RoleId("r1")])

    by_team = service.list_memberships_by_team(TeamId("t1"))
    assert len(by_team) == 1
    assert by_team[0].person_id == PersonId("p1")
    assert list(by_team[0].role_ids) == [RoleId("r1")]

    by_person = service.list_memberships_by_person(PersonId("p1"))
    assert len(by_person) == 1
    assert by_person[0].team_id == TeamId("t1")


def test_add_membership_rejects_duplicate_person_in_team() -> None:
    uow = InMemoryUnitOfWork()
    with uow:
        org = Organization(id=OrganizationId("o1"), name="Org")
        person = Person(id=PersonId("p1"), name="Alice")
        role = Role(id=RoleId("r1"), organization_id=org.id, name="Dev")
        team = Team(id=TeamId("t1"), organization_id=org.id, name="Team")

        uow.organizations.add(org)
        uow.people.add(person)
        uow.roles.add(role)
        uow.teams.add(team)
        uow.commit()

    service = TeamService(lambda: uow)

    service.add_membership(team_id=TeamId("t1"), person_id=PersonId("p1"), role_ids=[RoleId("r1")])
    with pytest.raises(ValidationError):
        service.add_membership(team_id=TeamId("t1"), person_id=PersonId("p1"), role_ids=[RoleId("r1")])


def test_add_membership_requires_existing_person_team_and_roles() -> None:
    uow = InMemoryUnitOfWork()
    service = TeamService(lambda: uow)

    with pytest.raises(NotFoundError):
        service.add_membership(team_id=TeamId("t1"), person_id=PersonId("p1"), role_ids=[RoleId("r1")])
