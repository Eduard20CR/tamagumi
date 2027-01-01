from collections.abc import Iterator
from functools import lru_cache
from typing import Annotated, Any

from fastapi import Depends
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import get_settings

# Connections per process: the first stay open, the rest open when those are busy.
POOL_SIZE = 5
MAX_OVERFLOW = 5


class Base(DeclarativeBase):
    """The declarative base of every model. Models only map tables that Liquibase created."""


@lru_cache
def get_engine() -> Engine:
    """The engine. The API reads and writes rows; Liquibase owns the schema."""
    connect_args: dict[str, Any] = {
        # Seconds to wait for the database to answer when connecting.
        "connect_timeout": 10,
        # Neon's pooler (PgBouncer, transaction mode) may move each transaction to another
        # server connection, so psycopg must not prepare statements.
        "prepare_threshold": None,
    }
    return create_engine(
        get_settings().database_url,
        pool_size=POOL_SIZE,
        max_overflow=MAX_OVERFLOW,
        # Seconds to wait for a free connection. Requests do not get here: see SessionDep.
        pool_timeout=10,
        # Check a connection before using it: Neon drops them when it suspends the database.
        pool_pre_ping=True,
        connect_args=connect_args,
    )


@lru_cache
def get_sessionmaker() -> sessionmaker[Session]:
    return sessionmaker(get_engine(), expire_on_commit=False)


def get_session() -> Iterator[Session]:
    with get_sessionmaker()() as session:
        yield session


# The session every route uses. Only as many requests as the pool has connections hold one;
# the rest wait here without a thread. If they waited in the pool, they would take every
# thread, and the requests holding a connection could not finish and give it back.
SessionDep = Annotated[Session, Depends(get_session, max_concurrency=POOL_SIZE + MAX_OVERFLOW)]
