from __future__ import annotations

from dataclasses import dataclass

from eo_lib.domain.errors import ValidationError
from eo_lib.domain.types import OrganizationId


@dataclass(frozen=True, slots=True)
class Organization:
    id: OrganizationId
    name: str

    def __post_init__(self) -> None:
        name = self.name.strip()
        if not name:
            raise ValidationError("Organization name must not be empty")
        object.__setattr__(self, "name", name)
