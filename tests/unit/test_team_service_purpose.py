from __future__ import annotations

import pytest

from eo_lib.domain.errors import NotFoundError, ValidationError
from eo_lib.domain.models.organization import Organization
from eo_lib.domain.models.team import Team
from eo_lib.domain.services.team_service import TeamService
from eo_lib.domain.types import OrganizationId, TeamId
from eo_lib.persistence.memory.uow import InMemoryUnitOfWork


def test_add_purpose_persists_and_validate_team_enforces_minimum() -> None:
    uow = InMemoryUnitOfWork()
    with uow:
        org = Organization(id=OrganizationId("o1"), name="Org")
        team = Team(id=TeamId("t1"), organization_id=org.id, name="Team")
        uow.organizations.add(org)
        uow.teams.add(team)
        uow.commit()

    service = TeamService(lambda: uow)

    with pytest.raises(ValidationError):
        service.validate_team(TeamId("t1"))

    service.add_purpose(team_id=TeamId("t1"), purpose_id="p1", statement="Ship value")
    service.validate_team(TeamId("t1"))


def test_add_purpose_requires_existing_team() -> None:
    uow = InMemoryUnitOfWork()
    service = TeamService(lambda: uow)

    with pytest.raises(NotFoundError):
        service.add_purpose(team_id=TeamId("missing"), purpose_id="p1", statement="X")
