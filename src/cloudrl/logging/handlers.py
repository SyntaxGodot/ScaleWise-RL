"""Custom log handlers."""

from __future__ import annotations

import logging
import sys
from typing import IO


def create_stdout_handler() -> logging.Handler:
    """Create a handler that writes to standard output.
    
    Returns:
        A logging.StreamHandler pointing to sys.stdout.
    """
    handler = logging.StreamHandler(sys.stdout)
    return handler


def create_stderr_handler() -> logging.Handler:
    """Create a handler that writes to standard error.
    
    Returns:
        A logging.StreamHandler pointing to sys.stderr.
    """
    handler = logging.StreamHandler(sys.stderr)
    return handler


class OTELHandler(logging.Handler):
    """Handler that routes records to OpenTelemetry.
    
    This is a stub for future integration.
    """

    def emit(self, record: logging.LogRecord) -> None:
        """Emit the record to OTEL.
        
        Args:
            record: The log record.
        """
        # In a real implementation, this would add an OTEL span event
        pass