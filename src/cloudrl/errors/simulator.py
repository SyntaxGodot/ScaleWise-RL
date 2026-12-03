"""Exceptions related to the discrete-event simulator."""

from __future__ import annotations

from typing import Any

from cloudrl.errors.base import CloudRLError, ErrorCode


class SimulationError(CloudRLError):
    """Raised when the simulator enters an invalid state during a step."""

    def __init__(
        self,
        message: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        """Initialize the error.
        
        Args:
            message: The error message.
            details: Optional simulator state context.
        """
        super().__init__(message, ErrorCode.SIMULATION, details)


class TopologyError(SimulationError):
    """Raised when a cluster topology is invalid (e.g., disconnected graph)."""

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
        super().__init__(message, details)
        self.code = ErrorCode.TOPOLOGY