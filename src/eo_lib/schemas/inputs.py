from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class Command(BaseModel):
    """Base class for input DTOs (commands)."""

    model_config = ConfigDict(extra="forbid")


class AddMembershipCommand(Command):
    team_id: str
    person_id: str
    role_ids: list[str]


class AddPurposeCommand(Command):
    team_id: str
    purpose_id: str
    statement: str


class CreateOrganizationalTeamCommand(Command):
    team_id: str
    organization_id: str
    name: str


class CreateProjectTeamCommand(Command):
    team_id: str
    organization_id: str
    project_id: str
    name: str
