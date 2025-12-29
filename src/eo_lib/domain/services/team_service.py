from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from eo_lib.domain.errors import NotFoundError, RepositoryError, ValidationError
from eo_lib.domain.repositories.uow import UnitOfWork
from eo_lib.domain.models.team import Team
from eo_lib.domain.types import OrganizationId, PersonId, ProjectId, RoleId, TeamId
from eo_lib.domain.types import PurposeId


@dataclass(frozen=True, slots=True)
class MembershipInTeam:
    team_id: TeamId
    person_id: PersonId
    role_ids: tuple[RoleId, ...]


class TeamService:
    def __init__(self, uow_factory: Callable[[], UnitOfWork]):
        self._uow_factory = uow_factory

    def get(self, team_id: TeamId) -> Team:
        try:
            with self._uow_factory() as uow:
                team = uow.teams.get(team_id)
                if team is None:
                    raise NotFoundError(f"Team {team_id!r} not found")
                return team
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def update(self, *, team_id: TeamId, name: str) -> None:
        try:
            with self._uow_factory() as uow:
                existing = uow.teams.get(team_id)
                if existing is None:
                    raise NotFoundError(f"Team {team_id!r} not found")

                updated = Team(
                    id=existing.id,
                    organization_id=existing.organization_id,
                    project_id=existing.project_id,
                    name=name,
                    memberships=list(existing.memberships),
                    purposes=list(existing.purposes),
                )
                uow.teams.update(updated)
                uow.commit()
        except (NotFoundError, ValidationError):
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def delete(self, team_id: TeamId) -> None:
        try:
            with self._uow_factory() as uow:
                if uow.teams.get(team_id) is None:
                    raise NotFoundError(f"Team {team_id!r} not found")
                uow.teams.delete(team_id)
                uow.commit()
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def list(self) -> list[Team]:
        try:
            with self._uow_factory() as uow:
                return uow.teams.list()
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def add_membership(self, *, team_id: TeamId, person_id: PersonId, role_ids: list[RoleId]) -> None:
        try:
            with self._uow_factory() as uow:
                team = uow.teams.get(team_id)
                if team is None:
                    raise NotFoundError(f"Team {team_id!r} not found")

                person = uow.people.get(person_id)
                if person is None:
                    raise NotFoundError(f"Person {person_id!r} not found")

                if not role_ids:
                    raise ValidationError("At least one role is required")

                for role_id in role_ids:
                    role = uow.roles.get(role_id)
                    if role is None:
                        raise NotFoundError(f"Role {role_id!r} not found")
                    if getattr(role, "organization_id", None) != getattr(team, "organization_id", None):
                        raise ValidationError("Role does not belong to the team's organization")

                team.add_membership(person_id=person_id, role_ids=role_ids)
                uow.teams.update(team)
                uow.commit()
        except (NotFoundError, ValidationError):
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def add_purpose(self, team_id: TeamId, purpose_id: PurposeId | str, statement: str) -> None:
        try:
            with self._uow_factory() as uow:
                team = uow.teams.get(team_id)
                if team is None:
                    raise NotFoundError(f"Team not found: {team_id}")

                team.add_purpose(purpose_id=purpose_id, statement=statement)
                uow.teams.update(team)
                uow.commit()
        except (NotFoundError, ValidationError):
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def validate_team(self, team_id: TeamId) -> None:
        try:
            with self._uow_factory() as uow:
                team = uow.teams.get(team_id)
                if team is None:
                    raise NotFoundError(f"Team not found: {team_id}")
                team.validate()
        except (NotFoundError, ValidationError):
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def create_organizational_team(self, *, team_id: TeamId, organization_id: OrganizationId, name: str) -> None:
        try:
            with self._uow_factory() as uow:
                org = uow.organizations.get(organization_id)
                if org is None:
                    raise NotFoundError(f"Organization {organization_id!r} not found")

                team = Team(id=team_id, organization_id=organization_id, name=name)
                uow.teams.add(team)
                uow.commit()
        except (NotFoundError, ValidationError):
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def create_project_team(
        self,
        *,
        team_id: TeamId,
        organization_id: OrganizationId,
        project_id: ProjectId,
        name: str,
    ) -> None:
        try:
            with self._uow_factory() as uow:
                org = uow.organizations.get(organization_id)
                if org is None:
                    raise NotFoundError(f"Organization {organization_id!r} not found")

                project = uow.projects.get(project_id)
                if project is None:
                    raise NotFoundError(f"Project {project_id!r} not found")

                team = Team(id=team_id, organization_id=organization_id, project_id=project_id, name=name)
                uow.teams.add(team)
                uow.commit()
        except (NotFoundError, ValidationError):
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def list_teams_by_organization(self, organization_id: OrganizationId):
        try:
            with self._uow_factory() as uow:
                org = uow.organizations.get(organization_id)
                if org is None:
                    raise NotFoundError(f"Organization {organization_id!r} not found")
                return uow.teams.list_by_organization(organization_id)
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def list_teams_by_project(self, project_id: ProjectId):
        try:
            with self._uow_factory() as uow:
                project = uow.projects.get(project_id)
                if project is None:
                    raise NotFoundError(f"Project {project_id!r} not found")
                return uow.teams.list_by_project(project_id)
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def list_memberships_by_team(self, team_id: TeamId):
        try:
            with self._uow_factory() as uow:
                team = uow.teams.get(team_id)
                if team is None:
                    raise NotFoundError(f"Team {team_id!r} not found")
                return list(getattr(team, "memberships", []))
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def list_memberships_by_person(self, person_id: PersonId) -> list[MembershipInTeam]:
        try:
            with self._uow_factory() as uow:
                person = uow.people.get(person_id)
                if person is None:
                    raise NotFoundError(f"Person {person_id!r} not found")

                result: list[MembershipInTeam] = []
                for team in uow.teams.list_by_person(person_id):
                    for membership in team.memberships_for_person(person_id):
                        result.append(
                            MembershipInTeam(
                                team_id=getattr(team, "id"),
                                person_id=membership.person_id,
                                role_ids=membership.role_ids,
                            )
                        )
                return result
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc
