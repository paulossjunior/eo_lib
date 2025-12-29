from __future__ import annotations

from collections.abc import Callable

from sqlalchemy.orm import Session

from eo_lib.domain.repositories.uow import UnitOfWork
from eo_lib.persistence.sqlalchemy.repositories import (
    SqlAlchemyOrganizationRepository,
    SqlAlchemyPersonRepository,
    SqlAlchemyProjectRepository,
    SqlAlchemyRoleRepository,
    SqlAlchemyTeamRepository,
)


class SqlAlchemyUnitOfWork(UnitOfWork):
    def __init__(self, session_factory: Callable[[], Session]):
        self._session_factory = session_factory
        self._session: Session | None = None

    def __enter__(self) -> "SqlAlchemyUnitOfWork":
        self._session = self._session_factory()
        self.teams = SqlAlchemyTeamRepository(self._session)
        self.people = SqlAlchemyPersonRepository(self._session)
        self.roles = SqlAlchemyRoleRepository(self._session)
        self.organizations = SqlAlchemyOrganizationRepository(self._session)
        self.projects = SqlAlchemyProjectRepository(self._session)
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        try:
            if exc_type is not None:
                self.rollback()
        finally:
            if self._session is not None:
                self._session.close()
            self._session = None

    def commit(self) -> None:
        if self._session is None:
            raise RuntimeError("Unit of Work not started")
        self._session.commit()

    def rollback(self) -> None:
        if self._session is None:
            return
        self._session.rollback()
