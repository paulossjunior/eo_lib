from __future__ import annotations

from typing import NewType


TeamId = NewType("TeamId", str)
PersonId = NewType("PersonId", str)
RoleId = NewType("RoleId", str)
OrganizationId = NewType("OrganizationId", str)
ProjectId = NewType("ProjectId", str)
PurposeId = NewType("PurposeId", str)


def as_team_id(value: str) -> TeamId:
    return TeamId(value)


def as_person_id(value: str) -> PersonId:
    return PersonId(value)


def as_role_id(value: str) -> RoleId:
    return RoleId(value)


def as_organization_id(value: str) -> OrganizationId:
    return OrganizationId(value)


def as_project_id(value: str) -> ProjectId:
    return ProjectId(value)


def as_purpose_id(value: str) -> PurposeId:
    return PurposeId(value)
