from __future__ import annotations


def test_uow_exposes_expected_repositories(uow_factory):
    with uow_factory() as uow:
        assert hasattr(uow, "teams")
        assert hasattr(uow, "people")
        assert hasattr(uow, "roles")
        assert hasattr(uow, "organizations")
        assert hasattr(uow, "projects")
