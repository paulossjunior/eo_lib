from __future__ import annotations

import pytest

from eo_lib.domain.errors import ValidationError
from eo_lib.domain.models.organization import Organization
from eo_lib.domain.models.person import Person
from eo_lib.domain.models.project import Project
from eo_lib.domain.models.role import Role
from eo_lib.domain.types import OrganizationId, PersonId, ProjectId, RoleId


@pytest.mark.parametrize(
    "factory",
    [
        lambda: Organization(id=OrganizationId("o1"), name=""),
        lambda: Organization(id=OrganizationId("o1"), name="   "),
        lambda: Person(id=PersonId("p1"), name=""),
        lambda: Person(id=PersonId("p1"), name="   "),
        lambda: Role(id=RoleId("r1"), organization_id=OrganizationId("o1"), name=""),
        lambda: Role(id=RoleId("r1"), organization_id=OrganizationId("o1"), name="   "),
        lambda: Project(id=ProjectId("pr1"), name=""),
        lambda: Project(id=ProjectId("pr1"), name="   "),
    ],
)
def test_simple_entities_require_non_empty_name(factory) -> None:
    with pytest.raises(ValidationError):
        factory()


def test_simple_entity_names_are_stripped() -> None:
    org = Organization(id=OrganizationId("o1"), name="  Org  ")
    person = Person(id=PersonId("p1"), name="  Alice  ")
    role = Role(id=RoleId("r1"), organization_id=OrganizationId("o1"), name="  Dev  ")
    project = Project(id=ProjectId("pr1"), name="  Project  ")

    assert org.name == "Org"
    assert person.name == "Alice"
    assert role.name == "Dev"
    assert project.name == "Project"
