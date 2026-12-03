"""Formatters for JSON and human-readable console output."""

from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from typing import Any, Mapping


class JSONFormatter(logging.Formatter):
    """Format log records as single-line JSON strings.

    Ensures compatibility with log aggregators like Datadog, Elasticsearch,
    and Loki.
    """

    def format(self, record: logging.LogRecord) -> str:
        """Format the record.
        
        Args:
            record: The standard library log record.
            
        Returns:
            A JSON string.
        """
        payload: dict[str, Any] = {
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }

        # Include timestamp
        if hasattr(record, "timestamp") and record.timestamp:
            payload["timestamp"] = record.timestamp
        else:
            payload["timestamp"] = datetime.now(timezone.utc).isoformat()

        # Include extra fields injected by structlog or manually
        if hasattr(record, "_extra"):
            payload.update(record._extra)

        # Handle exceptions
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)

        return json.dumps(payload, default=str)


class ConsoleFormatter(logging.Formatter):
    """Format log records for human readability in a terminal.

    Example:
        `[2023-10-27 10:00:00] INFO [cloudrl.simulator] Step complete: {'cost': 1.2}`
    """

    def __init__(self, include_timestamp: bool = True) -> None:
        """Initialize the formatter.
        
        Args:
            include_timestamp: Whether to prepend the time to each line.
        """
        super().__init__()
        self.include_timestamp = include_timestamp

    def format(self, record: logging.LogRecord) -> str:
        """Format the record."""
        ts = ""
        if self.include_timestamp:
            ts = f"[{self.formatTime(record, self.datefmt)}] "

        base = f"{ts}{record.levelname} [{record.name}] {record.getMessage()}"

        if hasattr(record, "_extra") and record._extra:
            base += f" {record._extra}"

        if record.exc_info:
            base += f"\n{self.formatException(record.exc_info)}"

        return base