"""Exceptions related to RL agents and policies."""

from __future__ import annotations

from typing import Any

from cloudrl.errors.base import CloudRLError, ErrorCode


class PolicyError(CloudRLError):
    """Raised when an agent attempts an invalid action or forward pass."""

    def __init__(
        self,
        message: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        """Initialize the error.
        
        Args:
            message: The error message.
            details: Optional context (e.g., tensor shapes).
        """
        super().__init__(message, ErrorCode.POLICY, details)


class ConvergenceError(PolicyError):
    """Raised when a training run fails to converge or diverges (NaN loss)."""

    def __init__(
        self,
        message: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        """Initialize the error.
        
        Args:
            message: The error message.
            details: Optional context (e.g., epoch number, loss value).
        """
        super().__init__(message, details)
        self.code = ErrorCode.CONVERGENCE