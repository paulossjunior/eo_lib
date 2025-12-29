from __future__ import annotations

from collections.abc import Callable

from eo_lib.domain.errors import NotFoundError, RepositoryError, ValidationError
from eo_lib.domain.models.organization import Organization
from eo_lib.domain.repositories.uow import UnitOfWork
from eo_lib.domain.types import OrganizationId


class OrganizationService:
    def __init__(self, uow_factory: Callable[[], UnitOfWork]):
        self._uow_factory = uow_factory

    def create(self, *, id: OrganizationId, name: str) -> None:
        try:
            with self._uow_factory() as uow:
                uow.organizations.add(Organization(id=id, name=name))
                uow.commit()
        except ValidationError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def get(self, organization_id: OrganizationId) -> Organization:
        try:
            with self._uow_factory() as uow:
                org = uow.organizations.get(organization_id)
                if org is None:
                    raise NotFoundError(f"Organization {organization_id!r} not found")
                return org
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def update(self, *, id: OrganizationId, name: str) -> None:
        try:
            with self._uow_factory() as uow:
                if uow.organizations.get(id) is None:
                    raise NotFoundError(f"Organization {id!r} not found")
                uow.organizations.update(Organization(id=id, name=name))
                uow.commit()
        except NotFoundError:
            raise
        except ValidationError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def delete(self, organization_id: OrganizationId) -> None:
        try:
            with self._uow_factory() as uow:
                if uow.organizations.get(organization_id) is None:
                    raise NotFoundError(f"Organization {organization_id!r} not found")
                uow.organizations.delete(organization_id)
                uow.commit()
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def list(self) -> list[Organization]:
        try:
            with self._uow_factory() as uow:
                return uow.organizations.list()
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc
