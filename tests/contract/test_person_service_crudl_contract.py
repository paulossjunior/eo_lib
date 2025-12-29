from __future__ import annotations

from eo_lib.domain.models.person import Person
from eo_lib.domain.services.person_service import PersonService
from eo_lib.domain.types import PersonId


def test_person_service_crudl(uow_factory) -> None:
    service = PersonService(uow_factory)

    person_id = PersonId("p1")

    service.create(id=person_id, name="Alice")

    loaded = service.get(person_id)
    assert loaded == Person(id=person_id, name="Alice")

    assert service.list() == [Person(id=person_id, name="Alice")]

    service.update(id=person_id, name="Alice 2")
    assert service.get(person_id).name == "Alice 2"

    service.delete(person_id)
    assert service.list() == []
