"""Tests for log formatters."""

import json
import logging

from cloudrl.logging.formatters import ConsoleFormatter, JSONFormatter


def test_json_formatter() -> None:
    formatter = JSONFormatter()
    record = logging.LogRecord(
        name="test",
        level=logging.INFO,
        pathname="",
        lineno=0,
        msg="Hello %s",
        args=("World",),
        exc_info=None,
    )

    output = formatter.format(record)
    data = json.loads(output)

    assert data["level"] == "INFO"
    assert data["logger"] == "test"
    assert data["message"] == "Hello World"
    assert "timestamp" in data


def test_console_formatter() -> None:
    formatter = ConsoleFormatter(include_timestamp=False)
    record = logging.LogRecord(
        name="test",
        level=logging.WARNING,
        pathname="",
        lineno=0,
        msg="Warning msg",
        args=(),
        exc_info=None,
    )

    output = formatter.format(record)
    assert output == "WARNING [test] Warning msg"
