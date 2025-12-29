from __future__ import annotations

import copy
from dataclasses import dataclass
from typing import Optional

from eo_lib.domain.repositories.uow import UnitOfWork
from eo_lib.persistence.memory.repositories import (
    InMemoryOrganizationRepository,
    InMemoryPersonRepository,
    InMemoryProjectRepository,
    InMemoryRoleRepository,
    InMemoryTeamRepository,
    _Store,
)


@dataclass(slots=True)
class InMemoryDatabase:
    store: _Store


class InMemoryUnitOfWork(UnitOfWork):
    def __init__(self, db: Optional[InMemoryDatabase] = None):
        self._db = db or InMemoryDatabase(store=_Store())
        self._working: Optional[_Store] = None

    def __enter__(self) -> "InMemoryUnitOfWork":
        self._working = copy.deepcopy(self._db.store)
        self.teams = InMemoryTeamRepository(self._working)
        self.people = InMemoryPersonRepository(self._working)
        self.roles = InMemoryRoleRepository(self._working)
        self.organizations = InMemoryOrganizationRepository(self._working)
        self.projects = InMemoryProjectRepository(self._working)
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        if exc_type is not None:
            self.rollback()
        self._working = None

    def commit(self) -> None:
        if self._working is None:
            raise RuntimeError("Unit of Work not started")
        self._db.store = self._working

    def rollback(self) -> None:
        # No-op: discards the working copy by not committing it.
        pass
