from __future__ import annotations

from dataclasses import dataclass, field

from eo_lib.domain.errors import ValidationError
from eo_lib.domain.models.membership import TeamMembership
from eo_lib.domain.models.purpose import TeamPurpose
from eo_lib.domain.types import OrganizationId, PersonId, ProjectId, PurposeId, RoleId, TeamId


@dataclass(slots=True)
class Team:
    id: TeamId
    organization_id: OrganizationId
    name: str
    project_id: ProjectId | None = None
    memberships: list[TeamMembership] = field(default_factory=list)
    purposes: list[TeamPurpose] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.name = self.name.strip()
        if not self.name:
            raise ValidationError("Team name must not be empty")

    def add_membership(self, *, person_id: PersonId, role_ids: list[RoleId] | tuple[RoleId, ...]) -> TeamMembership:
        if any(m.person_id == person_id for m in self.memberships):
            raise ValidationError("Person is already a member of this team.")
        membership = TeamMembership(person_id=person_id, role_ids=role_ids)
        self.memberships.append(membership)
        return membership

    def memberships_for_person(self, person_id: PersonId) -> list[TeamMembership]:
        return [m for m in self.memberships if m.person_id == person_id]

    def add_purpose(self, *, purpose_id: PurposeId | str, statement: str) -> TeamPurpose:
        pid = PurposeId(purpose_id) if isinstance(purpose_id, str) else purpose_id
        if any(p.id == pid for p in self.purposes):
            raise ValidationError("Purpose id already exists in this team.")
        purpose = TeamPurpose(id=pid, statement=statement)
        self.purposes.append(purpose)
        return purpose

    def validate(self) -> None:
        if not self.purposes:
            raise ValidationError("Team must have at least one purpose")
