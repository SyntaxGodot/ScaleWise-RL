"""Bridge between Python's standard library logging and structlog."""

from __future__ import annotations

import logging
import sys
from collections.abc import Callable, MutableMapping
from typing import Any

import structlog


def intercept_stdlib_logging(
    processors: list[Callable[[Any, str, MutableMapping[str, Any]], MutableMapping[str, Any]]],
) -> None:
    """Route standard library log records through structlog processors.

    This captures warnings and errors emitted by third-party libraries
    (e.g., `requests`, `urllib3`, `boto3`) and formats them consistently
    with our own logs.

    Args:
        processors: The list of structlog processors to apply.
    """
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=logging.INFO,
    )

    structlog.configure(
        processors=processors,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )
