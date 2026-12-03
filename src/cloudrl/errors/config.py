"""Exceptions related to configuration loading and validation."""

from __future__ import annotations

from typing import Any

from cloudrl.errors.base import CloudRLError, ErrorCode


class ConfigError(CloudRLError):
    """Raised when a configuration file cannot be loaded or parsed."""

    def __init__(
        self,
        message: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        """Initialize the error.
        
        Args:
            message: The error message.
            details: Optional context (e.g., file path).
        """
        super().__init__(message, ErrorCode.CONFIG, details)


class ValidationError(ConfigError):
    """Raised when configuration data fails Pydantic validation."""
    
    def __init__(
        self,
        message: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        """Initialize the error.
        
        Args:
            message: The error message.
            details: Optional context (e.g., specific field errors).
        """
        super().__init__(message, details)
        self.code = ErrorCode.VALIDATION