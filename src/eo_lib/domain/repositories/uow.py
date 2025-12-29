from __future__ import annotations

from typing import Protocol

from eo_lib.domain.repositories.ports import (
    OrganizationRepository,
    PersonRepository,
    ProjectRepository,
    RoleRepository,
    TeamRepository,
)


class UnitOfWork(Protocol):
    teams: TeamRepository
    people: PersonRepository
    roles: RoleRepository
    organizations: OrganizationRepository
    projects: ProjectRepository

    def __enter__(self) -> "UnitOfWork": ...

    def __exit__(self, exc_type, exc, tb) -> None: ...

    def commit(self) -> None: ...

    def rollback(self) -> None: ...
