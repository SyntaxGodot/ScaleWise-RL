"""Base classes for workload sources."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator

from cloudrl.interfaces.types import ResourceVector, SimTime, TraceId
from cloudrl.interfaces.workload import TraceRecord as ITraceRecord
from cloudrl.interfaces.workload import WorkloadSourceABC


@dataclass(frozen=True, slots=True)
TraceRecord = ITraceRecord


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

    def arrivals_between(self, start: SimTime, end: SimTime) -> list[ITraceRecord]:
        """Default implementation (inefficient for large traces)."""
        return []

    def peek(self) -> ITraceRecord | None:
        return None

    def reset(self) -> None:
        pass

    def __iter__(self) -> Iterator[ITraceRecord]:
        raise NotImplementedError