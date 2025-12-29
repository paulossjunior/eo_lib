from __future__ import annotations

import pytest

from eo_lib.domain.errors import NotFoundError
from eo_lib.domain.services.organization_service import OrganizationService
from eo_lib.domain.services.person_service import PersonService
from eo_lib.domain.services.project_service import ProjectService
from eo_lib.domain.services.role_service import RoleService
from eo_lib.domain.services.team_service import TeamService
from eo_lib.domain.types import OrganizationId, PersonId, ProjectId, RoleId, TeamId


@pytest.mark.parametrize(
    "make_service, invoke_update",
    [
        (
            lambda uow_factory: OrganizationService(uow_factory),
            lambda svc: svc.update(id=OrganizationId("missing-org"), name="X"),
        ),
        (
            lambda uow_factory: PersonService(uow_factory),
            lambda svc: svc.update(id=PersonId("missing-person"), name="X"),
        ),
        (
            lambda uow_factory: ProjectService(uow_factory),
            lambda svc: svc.update(id=ProjectId("missing-project"), name="X"),
        ),
        (
            lambda uow_factory: RoleService(uow_factory),
            lambda svc: svc.update(id=RoleId("missing-role"), organization_id=OrganizationId("o1"), name="X"),
        ),
    ],
)
def test_update_missing_entity_raises_not_found(uow_factory, make_service, invoke_update) -> None:
    svc = make_service(uow_factory)
    with pytest.raises(NotFoundError):
        invoke_update(svc)


@pytest.mark.parametrize(
    "make_service, missing_id",
    [
        (lambda uow_factory: OrganizationService(uow_factory), OrganizationId("missing-org")),
        (lambda uow_factory: PersonService(uow_factory), PersonId("missing-person")),
        (lambda uow_factory: ProjectService(uow_factory), ProjectId("missing-project")),
        (lambda uow_factory: RoleService(uow_factory), RoleId("missing-role")),
    ],
)
def test_delete_missing_entity_raises_not_found(uow_factory, make_service, missing_id) -> None:
    svc = make_service(uow_factory)
    with pytest.raises(NotFoundError):
        svc.delete(missing_id)


def test_team_service_missing_team_raises_not_found(uow_factory) -> None:
    svc = TeamService(uow_factory)
    with pytest.raises(NotFoundError):
        svc.get(TeamId("missing-team"))
    with pytest.raises(NotFoundError):
        svc.update(team_id=TeamId("missing-team"), name="X")
    with pytest.raises(NotFoundError):
        svc.delete(TeamId("missing-team"))
