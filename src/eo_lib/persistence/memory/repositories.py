from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import Any

from eo_lib.domain.repositories.ports import (
    OrganizationRepository,
    PersonRepository,
    ProjectRepository,
    RoleRepository,
    TeamRepository,
)
from eo_lib.domain.types import OrganizationId, PersonId, ProjectId, RoleId, TeamId


@dataclass(slots=True)
class _Store:
    teams: dict[TeamId, Any] = field(default_factory=dict)
    people: dict[PersonId, Any] = field(default_factory=dict)
    roles: dict[RoleId, Any] = field(default_factory=dict)
    organizations: dict[OrganizationId, Any] = field(default_factory=dict)
    projects: dict[ProjectId, Any] = field(default_factory=dict)


def _clone(value: Any) -> Any:
    return copy.deepcopy(value)


class InMemoryTeamRepository(TeamRepository):
    def __init__(self, store: _Store):
        self._store = store

    def get(self, team_id: TeamId):
        team = self._store.teams.get(team_id)
        return _clone(team) if team is not None else None

    def add(self, team: Any) -> None:
        team_id = getattr(team, "id")
        self._store.teams[team_id] = _clone(team)

    def update(self, team: Any) -> None:
        team_id = getattr(team, "id")
        self._store.teams[team_id] = _clone(team)

    def delete(self, team_id: TeamId) -> None:
        self._store.teams.pop(team_id, None)

    def list(self):
        return [_clone(self._store.teams[k]) for k in sorted(self._store.teams.keys(), key=str)]

    def list_by_organization(self, organization_id: OrganizationId):
        result = []
        for team in self._store.teams.values():
            if getattr(team, "organization_id", None) == organization_id:
                result.append(_clone(team))
        return result

    def list_by_project(self, project_id: ProjectId):
        result = []
        for team in self._store.teams.values():
            if getattr(team, "project_id", None) == project_id:
                result.append(_clone(team))
        return result

    def list_by_person(self, person_id: PersonId):
        result = []
        for team in self._store.teams.values():
            memberships = getattr(team, "memberships", [])
            if any(getattr(m, "person_id", None) == person_id for m in memberships):
                result.append(_clone(team))
        return result


class InMemoryPersonRepository(PersonRepository):
    def __init__(self, store: _Store):
        self._store = store

    def get(self, person_id: PersonId):
        person = self._store.people.get(person_id)
        return _clone(person) if person is not None else None

    def add(self, person: Any) -> None:
        person_id = getattr(person, "id")
        self._store.people[person_id] = _clone(person)

    def update(self, person: Any) -> None:
        person_id = getattr(person, "id")
        self._store.people[person_id] = _clone(person)

    def delete(self, person_id: PersonId) -> None:
        self._store.people.pop(person_id, None)

    def list(self):
        return [_clone(self._store.people[k]) for k in sorted(self._store.people.keys(), key=str)]


class InMemoryRoleRepository(RoleRepository):
    def __init__(self, store: _Store):
        self._store = store

    def get(self, role_id: RoleId):
        role = self._store.roles.get(role_id)
        return _clone(role) if role is not None else None

    def add(self, role: Any) -> None:
        role_id = getattr(role, "id")
        self._store.roles[role_id] = _clone(role)

    def update(self, role: Any) -> None:
        role_id = getattr(role, "id")
        self._store.roles[role_id] = _clone(role)

    def delete(self, role_id: RoleId) -> None:
        self._store.roles.pop(role_id, None)

    def list(self):
        return [_clone(self._store.roles[k]) for k in sorted(self._store.roles.keys(), key=str)]

    def list_by_organization(self, organization_id: OrganizationId):
        result = []
        for role in self._store.roles.values():
            if getattr(role, "organization_id", None) == organization_id:
                result.append(_clone(role))
        return result


class InMemoryOrganizationRepository(OrganizationRepository):
    def __init__(self, store: _Store):
        self._store = store

    def get(self, organization_id: OrganizationId):
        org = self._store.organizations.get(organization_id)
        return _clone(org) if org is not None else None

    def add(self, organization: Any) -> None:
        org_id = getattr(organization, "id")
        self._store.organizations[org_id] = _clone(organization)

    def update(self, organization: Any) -> None:
        org_id = getattr(organization, "id")
        self._store.organizations[org_id] = _clone(organization)

    def delete(self, organization_id: OrganizationId) -> None:
        self._store.organizations.pop(organization_id, None)

    def list(self):
        return [
            _clone(self._store.organizations[k])
            for k in sorted(self._store.organizations.keys(), key=str)
        ]


class InMemoryProjectRepository(ProjectRepository):
    def __init__(self, store: _Store):
        self._store = store

    def get(self, project_id: ProjectId):
        project = self._store.projects.get(project_id)
        return _clone(project) if project is not None else None

    def add(self, project: Any) -> None:
        project_id = getattr(project, "id")
        self._store.projects[project_id] = _clone(project)

    def update(self, project: Any) -> None:
        project_id = getattr(project, "id")
        self._store.projects[project_id] = _clone(project)

    def delete(self, project_id: ProjectId) -> None:
        self._store.projects.pop(project_id, None)

    def list(self):
        return [_clone(self._store.projects[k]) for k in sorted(self._store.projects.keys(), key=str)]
