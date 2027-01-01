from collections.abc import Iterator
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine, event
from sqlalchemy.pool import QueuePool

from app.core.config import Settings, get_settings
from app.core.database import get_engine, get_sessionmaker
from app.main import app

# Nothing listens on port 1, so the connection is refused at once.
LOCAL_URL = "postgresql://user:pass@127.0.0.1:1/db"
# Neon's string as Neon gives it, pointed at the same closed port.
NEON_URL = "postgresql://user:pass@127.0.0.1:1/db?sslmode=require&channel_binding=require"


class _ConnectCapturedError(Exception):
    """Stops the connection once its arguments are captured, so no database is needed."""


def _arguments_given_to_the_driver() -> dict[str, Any]:
    """The keyword arguments the engine passes to psycopg when it opens a connection."""
    engine = get_engine()
    captured: dict[str, Any] = {}

    def capture(_dialect: Any, _record: Any, _cargs: Any, cparams: dict[str, Any]) -> None:
        captured.update(cparams)
        raise _ConnectCapturedError

    event.listen(engine, "do_connect", capture)
    with pytest.raises(_ConnectCapturedError), engine.connect():
        pass
    return captured


def _clear_caches() -> None:
    get_sessionmaker.cache_clear()
    get_engine.cache_clear()
    get_settings.cache_clear()


@pytest.fixture
def database_env(monkeypatch: pytest.MonkeyPatch) -> Iterator[pytest.MonkeyPatch]:
    """DATABASE_URL set to a local URL and the Cognito settings set, ignoring any .env.

    Tests may change DATABASE_URL.
    """
    monkeypatch.setitem(Settings.model_config, "env_file", None)
    monkeypatch.setenv("DATABASE_URL", LOCAL_URL)
    monkeypatch.setenv("COGNITO_REGION", "us-east-1")
    monkeypatch.setenv("COGNITO_USER_POOL_ID", "us-east-1_TestPool")
    monkeypatch.setenv("COGNITO_CLIENT_ID", "test-client-id")
    _clear_caches()
    yield monkeypatch
    _clear_caches()


def test_status_is_an_error_when_neon_does_not_answer(database_env: pytest.MonkeyPatch) -> None:
    database_env.setenv("DATABASE_URL", NEON_URL)

    with TestClient(app) as client:
        response = client.get("/api/status")

    assert response.status_code == 503
    assert response.json() == {"status": "error", "database": "unreachable"}


@pytest.mark.usefixtures("database_env")
def test_the_engine_reuses_up_to_ten_connections() -> None:
    with patch("app.core.database.create_engine", wraps=create_engine) as spy:
        pool = get_engine().pool

    assert isinstance(pool, QueuePool)
    assert pool.size() == 5
    assert pool.timeout() == 10
    # The pool has no public way to read these two.
    assert spy.call_args.kwargs["max_overflow"] == 5
    assert spy.call_args.kwargs["pool_pre_ping"] is True


@pytest.mark.usefixtures("database_env")
def test_stopping_the_api_closes_the_pool() -> None:
    disposed: list[Engine] = []
    event.listen(get_engine(), "engine_disposed", disposed.append)

    with TestClient(app):
        assert disposed == []

    assert disposed == [get_engine()]


def test_a_neon_connection_requires_tls_and_channel_binding(
    database_env: pytest.MonkeyPatch,
) -> None:
    database_env.setenv("DATABASE_URL", NEON_URL)

    arguments = _arguments_given_to_the_driver()

    assert arguments["sslmode"] == "require"
    assert arguments["channel_binding"] == "require"


@pytest.mark.usefixtures("database_env")
def test_prepared_statements_are_off_for_pgbouncer() -> None:
    assert _arguments_given_to_the_driver()["prepare_threshold"] is None


@pytest.mark.usefixtures("database_env")
def test_connecting_gives_up_after_ten_seconds() -> None:
    assert _arguments_given_to_the_driver()["connect_timeout"] == 10
