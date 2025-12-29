from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class Result(BaseModel):
    """Base class for output DTOs (results/views)."""

    model_config = ConfigDict(frozen=True)


class MembershipView(Result):
    team_id: str
    person_id: str
    role_ids: list[str]


class PurposeView(Result):
    team_id: str
    purpose_id: str
    statement: str


class TeamView(Result):
    team_id: str
    organization_id: str
    project_id: str | None
    name: str
