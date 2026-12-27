from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from pydantic import SecretStr

from backend.app.core import database


@pytest.fixture
def database_settings(monkeypatch):

    test_settings = SimpleNamespace(
        POSTGRES_HOST="localhost",
        POSTGRES_PORT=5432,
        POSTGRES_DB="test_db",
        POSTGRES_USER="test_user",
        POSTGRES_PASSWORD=SecretStr("dummy_password")
    )

    monkeypatch.setattr(
        database,
        "settings",
        test_settings
    )

    return test_settings

def test_get_connection(database_settings, monkeypatch):

    mock_connection = Mock()

    mock_connect = Mock(
        return_value=mock_connection
    )

    monkeypatch.setattr(
        database.psycopg,
        "connect",
        mock_connect
    )

    result = database.get_connection()

    assert result is mock_connection

    mock_connect.assert_called_once_with(
        host="localhost",
        port=5432,
        dbname="test_db",
        user="test_user",
        password="dummy_password",
        connect_timeout=5
    )


@pytest.mark.parametrize(
    "missing_field",
    [
        "POSTGRES_DB",
        "POSTGRES_USER",
        "POSTGRES_PASSWORD"
    ]
)
def test_incomplete_database_configuration(
    database_settings,
    monkeypatch,
    missing_field
):

    monkeypatch.setattr(
        database_settings,
        missing_field,
        None
    )

    mock_connect = Mock()

    monkeypatch.setattr(
        database.psycopg,
        "connect",
        mock_connect
    )

    with pytest.raises(
        ValueError,
        match="PostgreSQL configuration is incomplete."
    ):
        database.get_connection()

    mock_connect.assert_not_called()