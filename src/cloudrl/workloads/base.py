"""Base classes for workload sources."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator

from cloudrl.interfaces.types import ResourceVector, SimTime
from cloudrl.interfaces.workload import WorkloadSourceABC


@dataclass(frozen=True, slots=True)
class TraceRecord:
    """A single request arrival."""
    arrival_time: SimTime
    duration: float
    demand: ResourceVector
    tenant_id: str = "default"
    trace_id: str = "unknown"


class WorkloadSource(WorkloadSourceABC):
    """Base implementation for workload sources."""
    
    def __init__(self, trace_id: str, horizon: float) -> None:
        self._trace_id = trace_id
        self._horizon = horizon

    @property
    def trace_id(self) -> str:
        return self._trace_id

    @property
    def horizon(self) -> float:
        return self._horizon

    def arrivals_between(self, start: SimTime, end: SimTime) -> list[TraceRecord]:
        """Default implementation (inefficient for large traces)."""
        return [r for r in self if start <= r.arrival_time < end]

    def peek(self) -> TraceRecord | None:
        return None

    def reset(self) -> None:
        pass

    def __iter__(self) -> Iterator[TraceRecord]:
        raise NotImplementedError