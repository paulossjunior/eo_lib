from __future__ import annotations

import pytest

from eo_lib.domain.errors import NotFoundError, RepositoryError, ValidationError
from eo_lib.domain.repositories.uow import UnitOfWork
from eo_lib.domain.services.organization_service import OrganizationService
from eo_lib.domain.types import OrganizationId


class _FailingOrganizationsRepo:
    def get(self, organization_id):
        raise RuntimeError("db is down")


class _FailingUow(UnitOfWork):
    def __init__(self):
        self.organizations = _FailingOrganizationsRepo()
        self.people = None  # type: ignore[assignment]
        self.roles = None  # type: ignore[assignment]
        self.projects = None  # type: ignore[assignment]
        self.teams = None  # type: ignore[assignment]

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        return None

    def commit(self) -> None:
        return None

    def rollback(self) -> None:
        return None


def test_repository_exceptions_are_wrapped_as_repository_error() -> None:
    svc = OrganizationService(lambda: _FailingUow())
    with pytest.raises(RepositoryError):
        svc.get(OrganizationId("o1"))


def test_not_found_is_not_wrapped(uow_factory) -> None:
    svc = OrganizationService(uow_factory)
    with pytest.raises(NotFoundError):
        svc.get(OrganizationId("missing"))


def test_validation_error_is_not_wrapped(uow_factory) -> None:
    svc = OrganizationService(uow_factory)
    with pytest.raises(ValidationError):
        svc.create(id=OrganizationId("o1"), name="   ")
