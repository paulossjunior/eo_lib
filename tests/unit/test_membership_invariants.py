from __future__ import annotations

import pytest

from eo_lib.domain.errors import ValidationError
from eo_lib.domain.models.membership import TeamMembership
from eo_lib.domain.types import PersonId, RoleId


def test_membership_requires_at_least_one_role() -> None:
    with pytest.raises(ValidationError):
        TeamMembership(person_id=PersonId("p1"), role_ids=[])


def test_membership_deduplicates_roles() -> None:
    membership = TeamMembership(
        person_id=PersonId("p1"),
        role_ids=[RoleId("r1"), RoleId("r1"), RoleId("r2")],
    )
    assert list(membership.role_ids) == [RoleId("r1"), RoleId("r2")]
