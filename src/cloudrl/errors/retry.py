"""Mixin for transient failures that can be safely retried."""

from __future__ import annotations

from typing import Any

from cloudrl.errors.base import CloudRLError, ErrorCode


class RetryableError(CloudRLError):
    """Mixin indicating a failure is transient.

    Examples:
        Database connection drops, S3 rate limits, Ray cluster timeouts.
    """

    def __init__(
        self,
        message: str,
        details: dict[str, Any] | None = None,
        retry_after_seconds: float = 1.0,
    ) -> None:
        """Initialize the error.
        
        Args:
            message: The error message.
            details: Optional context.
            retry_after_seconds: Suggested backoff delay before retrying.
        """
        super().__init__(message, ErrorCode.RETRYABLE, details)
        self.retry_after_seconds = retry_after_seconds