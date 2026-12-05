"""Base classes for workload sources."""

from __future__ import annotations

from collections.abc import Iterator

from cloudrl.interfaces.types import SimTime, TraceId
from cloudrl.interfaces.workload import TraceRecord, WorkloadSourceABC

__all__ = ["TraceRecord", "WorkloadSource"]


class WorkloadSource(WorkloadSourceABC):
    """Base implementation for workload sources."""

    def __init__(self, trace_id: str, horizon: float) -> None:
        self._trace_id = TraceId(trace_id)
        self._horizon = SimTime(horizon)

    @property
    def trace_id(self) -> TraceId:
        return self._trace_id

    @property
    def horizon(self) -> SimTime:
        return self._horizon

    def arrivals_between(self, start: SimTime, end: SimTime) -> list[TraceRecord]:
        """Default implementation (inefficient for large traces)."""
        return []

    def peek(self) -> TraceRecord | None:
        return None

    def reset(self) -> None:
        pass

    def __iter__(self) -> Iterator[TraceRecord]:
        raise NotImplementedError
