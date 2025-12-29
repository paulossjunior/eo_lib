from __future__ import annotations

from dataclasses import dataclass

from eo_lib.domain.errors import ValidationError
from eo_lib.domain.models.team import Team


@dataclass(frozen=True, slots=True)
class ProjectTeam:
    team: Team

    @staticmethod
    def from_team(team: Team) -> "ProjectTeam":
        if getattr(team, "project_id", None) is None:
            raise ValidationError("Project team must have a project_id")
        return ProjectTeam(team=team)


@dataclass(frozen=True, slots=True)
class OrganizationalTeam:
    team: Team

    @staticmethod
    def from_team(team: Team) -> "OrganizationalTeam":
        if getattr(team, "project_id", None) is not None:
            raise ValidationError("Organizational team must not have a project_id")
        return OrganizationalTeam(team=team)
