import logging
import re
from collections.abc import Generator

import pytest

from knowledge_brain.config.settings import Settings
from knowledge_brain.core.logging import configure_logging


@pytest.fixture(autouse=True)
def restore_root_handlers() -> Generator[None]:
    root = logging.getLogger()

    original_handlers = root.handlers.copy()
    original_level = root.level
    original_filters = root.filters.copy()

    yield

    for h in root.handlers[:]:
        if h not in original_handlers:
            root.removeHandler(h)
            h.close()

    root.handlers = original_handlers
    root.setLevel(original_level)
    root.filters = original_filters


def _console_handlers(logger: logging.Logger) -> list[logging.StreamHandler]:
    return [h for h in logger.handlers if isinstance(h, logging.StreamHandler)]


def test_logger_configured_level():
    configure_logging(settings=Settings())
    logger = logging.getLogger()
    assert logger.level == logging.INFO


def test_logger_configured_formatting(capsys: pytest.CaptureFixture[str]):
    configure_logging(settings=Settings())
    logger = logging.getLogger(__name__)

    logger.warning("Something happened")
    output = capsys.readouterr().err
    assert re.search(
        r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}"
        + re.escape(" | WARNING | ")
        + re.escape(f"{__name__} | Something happened"),
        output,
    )


def test_repeated_configuration(monkeypatch: pytest.MonkeyPatch):
    configure_logging(settings=Settings())
    monkeypatch.setenv("LOG_LEVEL", "CRITICAL")
    configure_logging(settings=Settings())

    root = logging.getLogger()
    console_handlers = _console_handlers(root)

    assert len(console_handlers) == 1
    assert root.level == logging.CRITICAL


def test_log_level_filters_messages(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    monkeypatch.setenv("LOG_LEVEL", "WARNING")
    configure_logging(settings=Settings())
    logger = logging.getLogger()

    logger.debug("This is a debug message")
    logger.info("This is an info message")
    logger.warning("This is a warning message")

    output = capsys.readouterr().err

    assert "This is a warning message" in output
    assert "This is a debug message" not in output
    assert "This is a info message" not in output
