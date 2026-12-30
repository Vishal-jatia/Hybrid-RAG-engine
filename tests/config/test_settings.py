import pytest
from pydantic import ValidationError

from knowledge_brain.config.settings import Settings

SETTINGS_ENV_VARS = ["APP_NAME", "APP_ENV", "LOG_LEVEL"]


def create_test_settings() -> Settings:
    return Settings(_env_file=None)  # pyright: ignore[reportCallIssue]


@pytest.fixture(autouse=True)
def clean_settings_env(monkeypatch: pytest.MonkeyPatch):
    for var in SETTINGS_ENV_VARS:
        monkeypatch.delenv(var, raising=False)


def test_default_settings():
    settings = create_test_settings()

    assert settings.app_name == "knowledge-brain"
    assert settings.app_env == "development"
    assert settings.log_level == "INFO"


def test_environment_override(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("APP_NAME", "hybrid-RAG")
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("LOG_LEVEL", "CRITICAL")

    settings = create_test_settings()

    assert settings.app_name == "hybrid-RAG"
    assert settings.app_env == "production"
    assert settings.log_level == "CRITICAL"


def test_invalid_environment(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("APP_ENV", "local")

    with pytest.raises(ValidationError):
        create_test_settings()


def test_invalid_log_level(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("LOG_LEVEL", "VERBOSE")

    with pytest.raises(ValidationError):
        create_test_settings()


def test_unknown_environment_variable(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("UNKNOWN_VARIABLE", "some-value")

    settings = create_test_settings()

    assert settings.app_name == "knowledge-brain"
    assert settings.app_env == "development"
    assert settings.log_level == "INFO"
