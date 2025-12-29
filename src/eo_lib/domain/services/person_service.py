from __future__ import annotations

from collections.abc import Callable

from eo_lib.domain.errors import NotFoundError, RepositoryError, ValidationError
from eo_lib.domain.models.person import Person
from eo_lib.domain.repositories.uow import UnitOfWork
from eo_lib.domain.types import PersonId


class PersonService:
    def __init__(self, uow_factory: Callable[[], UnitOfWork]):
        self._uow_factory = uow_factory

    def create(self, *, id: PersonId, name: str) -> None:
        try:
            with self._uow_factory() as uow:
                uow.people.add(Person(id=id, name=name))
                uow.commit()
        except ValidationError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def get(self, person_id: PersonId) -> Person:
        try:
            with self._uow_factory() as uow:
                person = uow.people.get(person_id)
                if person is None:
                    raise NotFoundError(f"Person {person_id!r} not found")
                return person
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def update(self, *, id: PersonId, name: str) -> None:
        try:
            with self._uow_factory() as uow:
                if uow.people.get(id) is None:
                    raise NotFoundError(f"Person {id!r} not found")
                uow.people.update(Person(id=id, name=name))
                uow.commit()
        except NotFoundError:
            raise
        except ValidationError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def delete(self, person_id: PersonId) -> None:
        try:
            with self._uow_factory() as uow:
                if uow.people.get(person_id) is None:
                    raise NotFoundError(f"Person {person_id!r} not found")
                uow.people.delete(person_id)
                uow.commit()
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def list(self) -> list[Person]:
        try:
            with self._uow_factory() as uow:
                return uow.people.list()
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc
