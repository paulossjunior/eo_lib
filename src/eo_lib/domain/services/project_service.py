from __future__ import annotations

from collections.abc import Callable

from eo_lib.domain.errors import NotFoundError, RepositoryError, ValidationError
from eo_lib.domain.models.project import Project
from eo_lib.domain.repositories.uow import UnitOfWork
from eo_lib.domain.types import ProjectId


class ProjectService:
    def __init__(self, uow_factory: Callable[[], UnitOfWork]):
        self._uow_factory = uow_factory

    def create(self, *, id: ProjectId, name: str) -> None:
        try:
            with self._uow_factory() as uow:
                uow.projects.add(Project(id=id, name=name))
                uow.commit()
        except ValidationError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def get(self, project_id: ProjectId) -> Project:
        try:
            with self._uow_factory() as uow:
                project = uow.projects.get(project_id)
                if project is None:
                    raise NotFoundError(f"Project {project_id!r} not found")
                return project
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def update(self, *, id: ProjectId, name: str) -> None:
        try:
            with self._uow_factory() as uow:
                if uow.projects.get(id) is None:
                    raise NotFoundError(f"Project {id!r} not found")
                uow.projects.update(Project(id=id, name=name))
                uow.commit()
        except NotFoundError:
            raise
        except ValidationError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def delete(self, project_id: ProjectId) -> None:
        try:
            with self._uow_factory() as uow:
                if uow.projects.get(project_id) is None:
                    raise NotFoundError(f"Project {project_id!r} not found")
                uow.projects.delete(project_id)
                uow.commit()
        except NotFoundError:
            raise
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc

    def list(self) -> list[Project]:
        try:
            with self._uow_factory() as uow:
                return uow.projects.list()
        except Exception as exc:  # pragma: no cover
            raise RepositoryError(str(exc)) from exc
