"""Integration tests for logger configuration."""

import logging
import pytest
from cloudrl.logging.config import LoggingConfig, LogFormat
from cloudrl.logging.loggers import configure_logging, get_logger


def test_configure_logging_json(capsys: pytest.CaptureFixture[str]) -> None:
    configure_logging(LoggingConfig(format=LogFormat.JSON))
    log = get_logger("test_json")
    log.info("Hello JSON")
    
    captured = capsys.readouterr()
    assert '"message": "Hello JSON"' in captured.out
    assert '"level": "INFO"' in captured.out


def test_configure_logging_console(capsys: pytest.CaptureFixture[str]) -> None:
    configure_logging(LoggingConfig(format=LogFormat.CONSOLE, include_timestamp=False))
    log = get_logger("test_console")
    log.info("Hello Console")
    
    captured = capsys.readouterr()
    assert "INFO [test_console] Hello Console" in captured.out