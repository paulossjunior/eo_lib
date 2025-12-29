from __future__ import annotations

from eo_lib.domain.models.project import Project
from eo_lib.domain.services.project_service import ProjectService
from eo_lib.domain.types import ProjectId


def test_project_service_crudl(uow_factory) -> None:
    service = ProjectService(uow_factory)

    project_id = ProjectId("pr1")

    service.create(id=project_id, name="Project")

    assert service.get(project_id) == Project(id=project_id, name="Project")

    assert service.list() == [Project(id=project_id, name="Project")]

    service.update(id=project_id, name="Project 2")
    assert service.get(project_id).name == "Project 2"

    service.delete(project_id)
    assert service.list() == []
