from __future__ import annotations

from eo_lib.domain.models.organization import Organization
from eo_lib.domain.models.role import Role
from eo_lib.domain.services.organization_service import OrganizationService
from eo_lib.domain.services.role_service import RoleService
from eo_lib.domain.types import OrganizationId, RoleId


def test_role_service_crudl(uow_factory) -> None:
    orgs = OrganizationService(uow_factory)
    roles = RoleService(uow_factory)

    org_id = OrganizationId("o1")
    role_id = RoleId("r1")

    orgs.create(id=org_id, name="Org")
    roles.create(id=role_id, organization_id=org_id, name="Dev")

    assert roles.get(role_id) == Role(id=role_id, organization_id=org_id, name="Dev")

    assert roles.list() == [Role(id=role_id, organization_id=org_id, name="Dev")]

    assert roles.list_by_organization(org_id) == [Role(id=role_id, organization_id=org_id, name="Dev")]

    roles.update(id=role_id, organization_id=org_id, name="Dev 2")
    assert roles.get(role_id).name == "Dev 2"

    roles.delete(role_id)
    assert roles.list() == []
