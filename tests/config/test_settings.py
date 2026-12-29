from pydantic import ValidationError
import pytest

from knowledge_brain.config.settings import Settings

SETTINGS_ENV_VARS = ["APP_NAME", "APP_ENV", "LOG_LEVEL"]

@pytest.fixture(autouse=True)
def clean_settings_env(monkeypatch: pytest.MonkeyPatch):
    for var in SETTINGS_ENV_VARS:
        monkeypatch.delenv(var, raising=False)

def test_default_settings():
    settings = Settings(_env_file=None)

    assert settings.app_name == "knowledge-brain"
    assert settings.app_env == "development"
    assert settings.log_level == "INFO"

def test_environment_override(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("APP_NAME", "hybrid-RAG")
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("LOG_LEVEL", "CRITICAL")

    settings = Settings(_env_file=None)

    assert settings.app_name == "hybrid-RAG"
    assert settings.app_env == "production"
    assert settings.log_level == "CRITICAL"

def test_invalid_environment(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("APP_ENV", "local")

    with pytest.raises(ValidationError):
        Settings(_env_file=None)

def test_invalid_log_level(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("LOG_LEVEL", "VERBOSE")

    with pytest.raises(ValidationError):
        Settings(_env_file=None)

def test_unknown_environment_variable(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("UNKNOWN_VARIABLE", "some-value")

    settings = Settings(_env_file=None)

    assert settings.app_name == "knowledge-brain"
    assert settings.app_env == "development"
    assert settings.log_level == "INFO"