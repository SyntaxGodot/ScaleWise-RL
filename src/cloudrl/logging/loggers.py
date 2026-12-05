"""Logger factory and global configuration."""

from __future__ import annotations

import logging
from collections.abc import MutableMapping
from datetime import UTC
from typing import Any, cast

import structlog

from cloudrl.logging.config import LogFormat, LoggingConfig
from cloudrl.logging.filters import add_context, redact_secrets
from cloudrl.logging.formatters import ConsoleFormatter, JSONFormatter
from cloudrl.logging.handlers import create_stdout_handler


def _add_timestamp(
    logger: logging.Logger, method_name: str, event_dict: MutableMapping[str, Any]
) -> MutableMapping[str, Any]:
    from datetime import datetime

    if "timestamp" not in event_dict:
        event_dict["timestamp"] = datetime.now(UTC).isoformat()
    return event_dict


def configure_logging(config: LoggingConfig) -> None:
    """Configure the global logging state."""
    root_logger = logging.getLogger()
    root_logger.setLevel(config.level.value)

    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    handler = create_stdout_handler()
    if config.format == LogFormat.JSON:
        handler.setFormatter(JSONFormatter())
    else:
        handler.setFormatter(ConsoleFormatter(config.include_timestamp))

    root_logger.addHandler(handler)

    shared_processors: list[Any] = [
        structlog.contextvars.merge_contextvars,
        add_context,
    ]

    if config.redact_secrets:
        shared_processors.append(redact_secrets)

    if config.include_timestamp:
        shared_processors.append(_add_timestamp)

    shared_processors.append(structlog.stdlib.ProcessorFormatter.wrap_for_formatter)

    formatter = structlog.stdlib.ProcessorFormatter(
        foreign_pre_chain=shared_processors,
        processors=[
            structlog.stdlib.ProcessorFormatter.remove_processors_meta,
            structlog.processors.JSONRenderer()
            if config.format == LogFormat.JSON
            else structlog.dev.ConsoleRenderer(),
        ],
    )
    handler.setFormatter(formatter)

    structlog.configure(
        processors=shared_processors,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )


def get_logger(name: str | None = None) -> structlog.stdlib.BoundLogger:
    """Get a structured logger."""
    if name:
        return cast(structlog.stdlib.BoundLogger, structlog.get_logger(name))
    return cast(structlog.stdlib.BoundLogger, structlog.get_logger())
