from __future__ import annotations

import pytest

from eo_lib.domain.errors import ValidationError
from eo_lib.domain.models.team import Team
from eo_lib.domain.types import OrganizationId, TeamId


def test_team_validate_requires_at_least_one_purpose() -> None:
    team = Team(id=TeamId("t1"), organization_id=OrganizationId("o1"), name="Team")
    with pytest.raises(ValidationError):
        team.validate()


def test_team_validate_passes_with_one_purpose() -> None:
    team = Team(id=TeamId("t1"), organization_id=OrganizationId("o1"), name="Team")
    team.add_purpose(purpose_id="p1", statement="Ship value")
    team.validate()
