"""Exceptions related to the inference serving layer."""

from __future__ import annotations

from typing import Any

from cloudrl.errors.base import CloudRLError, ErrorCode


class InferenceError(CloudRLError):
    """Raised when the serving layer fails to process a valid request."""

    def __init__(
        self,
        message: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        """Initialize the error.
        
        Args:
            message: The error message.
            details: Optional context.
        """
        super().__init__(message, ErrorCode.INFERENCE, details)


class ModelNotFoundError(InferenceError):
    """Raised when a requested model version is not in the registry."""

    def __init__(
        self,
        message: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        """Initialize the error.
        
        Args:
            message: The error message.
            details: Optional context (e.g., requested version).
        """
        super().__init__(message, details)
        self.code = ErrorCode.MODEL_NOT_FOUND