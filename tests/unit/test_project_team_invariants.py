from __future__ import annotations

import pytest

from eo_lib.domain.errors import ValidationError
from eo_lib.domain.models.team import Team
from eo_lib.domain.models.team_context import ProjectTeam
from eo_lib.domain.types import OrganizationId, ProjectId, TeamId


def test_project_team_requires_project_id() -> None:
    team = Team(id=TeamId("t1"), organization_id=OrganizationId("o1"), name="Team")
    with pytest.raises(ValidationError):
        ProjectTeam.from_team(team)


def test_project_team_accepts_project_id() -> None:
    team = Team(
        id=TeamId("t1"),
        organization_id=OrganizationId("o1"),
        project_id=ProjectId("p1"),
        name="Team",
    )
    project_team = ProjectTeam.from_team(team)
    assert project_team.team.project_id == ProjectId("p1")
