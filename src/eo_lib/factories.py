from __future__ import annotations

from collections.abc import Callable

from eo_lib.domain.repositories.uow import UnitOfWork
from eo_lib.domain.services.organization_service import OrganizationService
from eo_lib.domain.services.person_service import PersonService
from eo_lib.domain.services.project_service import ProjectService
from eo_lib.domain.services.role_service import RoleService
from eo_lib.domain.services.team_service import TeamService


def make_organization_service(uow_factory: Callable[[], UnitOfWork]) -> OrganizationService:
	return OrganizationService(uow_factory=uow_factory)


def make_person_service(uow_factory: Callable[[], UnitOfWork]) -> PersonService:
	return PersonService(uow_factory=uow_factory)


def make_project_service(uow_factory: Callable[[], UnitOfWork]) -> ProjectService:
	return ProjectService(uow_factory=uow_factory)


def make_role_service(uow_factory: Callable[[], UnitOfWork]) -> RoleService:
	return RoleService(uow_factory=uow_factory)


def make_team_service(uow_factory: Callable[[], UnitOfWork]) -> TeamService:
	return TeamService(uow_factory=uow_factory)
