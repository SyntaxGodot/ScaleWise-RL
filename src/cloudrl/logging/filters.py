"""Log filters for redaction and sampling."""

from __future__ import annotations

import logging
import random
from typing import Any, MutableMapping

import structlog

# Keys whose values should never appear in logs
SENSITIVE_KEYS = frozenset({
    "password", "secret", "token", "api_key", "access_key",
    "auth", "credential", "jwt"
})


def redact_secrets(
    logger: logging.Logger, method_name: str, event_dict: MutableMapping[str, Any]
) -> MutableMapping[str, Any]:
    """Structlog processor that redacts sensitive keys.
    
    Args:
        logger: The wrapped logger object.
        method_name: The name of the log method (e.g., "info").
        event_dict: The dictionary of log fields.
        
    Returns:
        The mutated event dictionary with secrets replaced by "***".
    """
    for key in list(event_dict.keys()):
        if key.lower() in SENSITIVE_KEYS:
            event_dict[key] = "***"
    return event_dict


class SamplingFilter(logging.Filter):
    """Filter that drops a random fraction of DEBUG/INFO logs.
    
    Useful in production to prevent log flooding without losing all context.
    ERROR and CRITICAL logs are never dropped.
    """

    def __init__(self, sample_rate: float) -> None:
        """Initialize the filter.
        
        Args:
            sample_rate: Fraction of low-level logs to keep (0.0 to 1.0).
        """
        super().__init__()
        if not 0.0 <= sample_rate <= 1.0:
            raise ValueError("sample_rate must be between 0.0 and 1.0")
        self.sample_rate = sample_rate

    def filter(self, record: logging.LogRecord) -> bool:
        """Determine whether to log the record."""
        if record.levelno >= logging.WARNING:
            return True
        return random.random() < self.sample_rate


def add_context(
    logger: logging.Logger, method_name: str, event_dict: MutableMapping[str, Any]
) -> MutableMapping[str, Any]:
    """Structlog processor that injects the active ContextVar values.

    Args:
        logger: The wrapped logger object.
        method_name: The name of the log method.
        event_dict: The dictionary of log fields.

    Returns:
        The mutated event dictionary with context fields added.
    """
    from cloudrl.logging.context import get_context

    ctx = get_context()
    # Add context fields without overwriting explicit log fields
    for k, v in ctx.items():
        if k not in event_dict:
            event_dict[k] = v
    return event_dict
    