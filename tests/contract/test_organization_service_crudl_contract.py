from __future__ import annotations

from eo_lib.domain.models.organization import Organization
from eo_lib.domain.services.organization_service import OrganizationService
from eo_lib.domain.types import OrganizationId


def test_organization_service_crudl(uow_factory) -> None:
    service = OrganizationService(uow_factory)

    org_id = OrganizationId("o1")

    service.create(id=org_id, name="Org")

    loaded = service.get(org_id)
    assert loaded == Organization(id=org_id, name="Org")

    assert service.list() == [Organization(id=org_id, name="Org")]

    service.update(id=org_id, name="Org 2")
    assert service.get(org_id).name == "Org 2"

    service.delete(org_id)
    assert service.list() == []
