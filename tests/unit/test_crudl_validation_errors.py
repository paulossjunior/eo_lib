from __future__ import annotations

import pytest

from eo_lib.domain.errors import ValidationError
from eo_lib.domain.services.organization_service import OrganizationService
from eo_lib.domain.services.person_service import PersonService
from eo_lib.domain.services.project_service import ProjectService
from eo_lib.domain.types import OrganizationId, PersonId, ProjectId


@pytest.mark.parametrize(
    "service, create_kwargs",
    [
        (
            OrganizationService,
            {"id": OrganizationId("o1"), "name": "   "},
        ),
        (
            PersonService,
            {"id": PersonId("p1"), "name": "   "},
        ),
        (
            ProjectService,
            {"id": ProjectId("pr1"), "name": "   "},
        ),
    ],
)
def test_create_with_blank_name_raises_validation_error(uow_factory, service, create_kwargs) -> None:
    svc = service(uow_factory)
    with pytest.raises(ValidationError):
        svc.create(**create_kwargs)


@pytest.mark.parametrize(
    "service, update_kwargs",
    [
        (
            OrganizationService,
            {"id": OrganizationId("o1"), "name": "   "},
        ),
        (
            PersonService,
            {"id": PersonId("p1"), "name": "   "},
        ),
        (
            ProjectService,
            {"id": ProjectId("pr1"), "name": "   "},
        ),
    ],
)
def test_update_with_blank_name_raises_validation_error(uow_factory, service, update_kwargs) -> None:
    svc = service(uow_factory)

    # Create a valid entity first.
    if service is OrganizationService:
        svc.create(id=OrganizationId("o1"), name="Org")
    elif service is PersonService:
        svc.create(id=PersonId("p1"), name="Alice")
    else:
        svc.create(id=ProjectId("pr1"), name="Project")

    with pytest.raises(ValidationError):
        svc.update(**update_kwargs)
