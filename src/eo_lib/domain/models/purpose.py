from __future__ import annotations

from dataclasses import dataclass

from eo_lib.domain.errors import ValidationError
from eo_lib.domain.types import PurposeId


@dataclass(frozen=True, slots=True)
class TeamPurpose:
    id: PurposeId
    statement: str

    def __post_init__(self) -> None:
        statement = self.statement.strip()
        if not statement:
            raise ValidationError("Purpose statement must not be empty")
        object.__setattr__(self, "statement", statement)
