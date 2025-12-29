from __future__ import annotations

from collections.abc import Callable

from eo_lib.domain.errors import NotFoundError, RepositoryError, ValidationError
from eo_lib.domain.models.role import Role
from eo_lib.domain.repositories.uow import UnitOfWork
from eo_lib.domain.types import OrganizationId, RoleId


class RoleService:
    def __init__(self, uow_factory: Callable[[], UnitOfWork]):
        self._uow_factory = uow_factory

    def create(self, *, id: RoleId, organization_id: OrganizationId, name: str) -> None:
        try:
            with self._uow_factory() as uow:
                if uow.organizations.get(organization_id) is None:
                    raise NotFoundError(f"Organization {organization_id!r} not found")
                uow.roles.add(Role(id=id, organization_id=organization_id, name=name))
                uow.commit()
        except NotFoundError:
            raise
        except ValidationError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def get(self, role_id: RoleId) -> Role:
        try:
            with self._uow_factory() as uow:
                role = uow.roles.get(role_id)
                if role is None:
                    raise NotFoundError(f"Role {role_id!r} not found")
                return role
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def update(self, *, id: RoleId, organization_id: OrganizationId, name: str) -> None:
        try:
            with self._uow_factory() as uow:
                if uow.roles.get(id) is None:
                    raise NotFoundError(f"Role {id!r} not found")
                if uow.organizations.get(organization_id) is None:
                    raise NotFoundError(f"Organization {organization_id!r} not found")
                uow.roles.update(Role(id=id, organization_id=organization_id, name=name))
                uow.commit()
        except NotFoundError:
            raise
        except ValidationError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def delete(self, role_id: RoleId) -> None:
        try:
            with self._uow_factory() as uow:
                if uow.roles.get(role_id) is None:
                    raise NotFoundError(f"Role {role_id!r} not found")
                uow.roles.delete(role_id)
                uow.commit()
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def list(self) -> list[Role]:
        try:
            with self._uow_factory() as uow:
                return uow.roles.list()
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def list_by_organization(self, organization_id: OrganizationId) -> list[Role]:
        try:
            with self._uow_factory() as uow:
                if uow.organizations.get(organization_id) is None:
                    raise NotFoundError(f"Organization {organization_id!r} not found")
                return uow.roles.list_by_organization(organization_id)
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc
