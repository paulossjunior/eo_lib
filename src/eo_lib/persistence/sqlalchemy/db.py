from __future__ import annotations

import os
from typing import Callable

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker


def get_database_url(*, default: str | None = None) -> str:
    return os.environ.get("SQLALCHEMY_DATABASE_URL") or default or "sqlite+pysqlite:///:memory:"


def create_engine_from_url(url: str | None = None) -> Engine:
    return create_engine(url or get_database_url(), future=True)


def create_session_factory(engine: Engine) -> Callable[[], Session]:
    maker = sessionmaker(bind=engine, expire_on_commit=False, future=True)
    return maker
