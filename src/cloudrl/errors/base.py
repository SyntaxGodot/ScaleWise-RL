"""Base exception classes for CloudRL."""

from __future__ import annotations

from enum import StrEnum
from typing import Any


class ErrorCode(StrEnum):
    """Stable error codes for monitoring and alerting.

    Using enums prevents typos in alert matching rules.
    """

    UNKNOWN = "CLOUD-0000"
    CONFIG = "CLOUD-1000"
    VALIDATION = "CLOUD-1001"
    SIMULATION = "CLOUD-2000"
    TOPOLOGY = "CLOUD-2001"
    POLICY = "CLOUD-3000"
    CONVERGENCE = "CLOUD-3001"
    INFERENCE = "CLOUD-4000"
    MODEL_NOT_FOUND = "CLOUD-4001"
    RETRYABLE = "CLOUD-5000"


class CloudRLError(Exception):
    """Base exception for all CloudRL errors.

    Attributes:
        code: The stable error code.
        message: Human-readable message.
        details: Optional dictionary of debugging context.
    """

    def __init__(
        self,
        message: str,
        code: ErrorCode = ErrorCode.UNKNOWN,
        details: dict[str, Any] | None = None,
    ) -> None:
        """Initialize the error.

        Args:
            message: The error message.
            code: The associated error code.
            details: Optional dictionary of extra context.
        """
        super().__init__(message)
        self.message = message
        self.code = code
        self.details = details or {}

    def __str__(self) -> str:
        """Format the error for logging.

        Returns:
            A string like `[CLOUD-1000] Invalid config: missing 'seed' (details: {'file': 'x.yaml'})`
        """
        base = f"[{self.code.value}] {self.message}"
        if self.details:
            return f"{base} (details: {self.details})"
        return base

    def to_dict(self) -> dict[str, Any]:
        """Serialize the error to a dictionary for API responses or JSON logs."""
        return {
            "code": self.code.value,
            "message": self.message,
            "details": self.details,
        }
