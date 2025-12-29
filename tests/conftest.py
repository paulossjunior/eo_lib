from __future__ import annotations

import os
from collections.abc import Callable

import pytest
from sqlalchemy.pool import StaticPool

from eo_lib.domain.repositories.uow import UnitOfWork
from eo_lib.persistence.memory.repositories import _Store
from eo_lib.persistence.memory.uow import InMemoryDatabase, InMemoryUnitOfWork


@pytest.fixture
def memory_uow_factory() -> Callable[[], UnitOfWork]:
    db = InMemoryDatabase(store=_Store())
    return lambda: InMemoryUnitOfWork(db)


@pytest.fixture(params=["memory", "sqlalchemy"])
def uow_factory(request, memory_uow_factory):
    if request.param == "memory":
        return memory_uow_factory

    # SQLAlchemy adapter is introduced later; allow CI to run without DB setup.
    if os.environ.get("EO_LIB_ENABLE_SQLALCHEMY_TESTS") not in {"1", "true", "TRUE"}:
        pytest.skip("SQLAlchemy adapter tests disabled (set EO_LIB_ENABLE_SQLALCHEMY_TESTS=1)")

    from eo_lib.persistence.sqlalchemy.db import create_session_factory
    from eo_lib.persistence.sqlalchemy.models import Base
    from eo_lib.persistence.sqlalchemy.uow import SqlAlchemyUnitOfWork
    from sqlalchemy import create_engine

    engine = create_engine(
        "sqlite+pysqlite://",
        future=True,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session_factory = create_session_factory(engine)
    return lambda: SqlAlchemyUnitOfWork(session_factory)
