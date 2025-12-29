from __future__ import annotations

from dataclasses import dataclass

from eo_lib.domain.errors import ValidationError
from eo_lib.domain.types import PersonId, RoleId


def _dedupe_preserve_order(values: list[RoleId]) -> tuple[RoleId, ...]:
    seen: set[RoleId] = set()
    result: list[RoleId] = []
    for value in values:
        if value in seen:
            continue
        seen.add(value)
        result.append(value)
    return tuple(result)


@dataclass(frozen=True, slots=True)
class TeamMembership:
    person_id: PersonId
    role_ids: tuple[RoleId, ...]

    def __init__(self, *, person_id: PersonId, role_ids: list[RoleId] | tuple[RoleId, ...]):
        role_list = list(role_ids)
        deduped = _dedupe_preserve_order(role_list)
        if len(deduped) == 0:
            raise ValidationError("TeamMembership must have at least one role.")
        object.__setattr__(self, "person_id", person_id)
        object.__setattr__(self, "role_ids", deduped)
