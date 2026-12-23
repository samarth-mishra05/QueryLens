import pytest

from pydantic import ValidationError

from backend.app.core.config import Settings

def test_default_app_name(monkeypatch):
    monkeypatch.delenv("APP_NAME", raising = False)

    settings = Settings(_env_file=None)

    assert settings.APP_NAME == "QueryLens"


def test_postgres_port_conversion():
    settings = Settings(
        _env_file = None,
        POSTGRES_PORT = "5432"
    )

    assert settings.POSTGRES_PORT == 5432
    assert isinstance(settings.POSTGRES_PORT, int)

@pytest.mark.parametrize("invalid_port", [0, -1, 65536, "abc"])
def test_invalid_postgres_port(invalid_port):
    with pytest.raises(ValidationError):
        Settings(
            _env_file = None,
            POSTGRES_PORT = invalid_port
        )

def test_secret_masking():
    settings = Settings(
        _env_file = None,
        GEMINI_API_KEY = "dummy-test-key"
    )

    assert "dummy-test-key" not in str(settings)
    assert settings.GEMINI_API_KEY.get_secret_value() == "dummy-test-key"