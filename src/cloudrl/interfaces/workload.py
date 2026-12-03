from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Iterator, Mapping

import numpy as np
import numpy.typing as npt

from cloudrl.interfaces.types import ResourceVector, Seconds, SimTime, TraceId


@dataclass(frozen=True, slots=True)
class TraceRecord:
    """One request-arrival record.

    Attributes:
        arrival_time: Simulated arrival timestamp in seconds.
        duration: Service duration requested, in seconds.
        demand: Resource demand of the request.
        tenant_id: Optional tenant/namespace identifier.
        trace_id: The originating trace.
        meta: Extra columns (priority, gpu request, etc.).
    """

    arrival_time: SimTime
    duration: Seconds
    demand: ResourceVector
    tenant_id: str
    trace_id: TraceId
    meta: Mapping[str, float | int | str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.arrival_time < 0:
            raise ValueError("arrival_time must be >= 0")
        if self.duration < 0:
            raise ValueError("duration must be >= 0")


class WorkloadSourceABC(ABC):
    """A stream of :class:`TraceRecord` sorted by arrival time."""

    @property
    @abstractmethod
    def trace_id(self) -> TraceId:
        """Stable identifier for this source (e.g. ``"google-cluster-v3"``)."""

    @abstractmethod
    def arrivals_between(
        self, start: SimTime, end: SimTime
    ) -> list[TraceRecord]:
        """Return all records whose arrival time is in ``[start, end)``.

        Implementations must be idempotent: calling twice with the same window
        returns the same list.
        """

    @abstractmethod
    def peek(self) -> TraceRecord | None:
        """Return the next record without consuming it, or ``None`` if exhausted."""

    @abstractmethod
    def __iter__(self) -> Iterator[TraceRecord]:
        """Iterate over all records in arrival order (may be expensive)."""

    @abstractmethod
    def reset(self) -> None:
        """Reset any internal cursor to the beginning of the trace."""

    @property
    @abstractmethod
    def horizon(self) -> SimTime:
        """Total simulated duration covered by the trace, in seconds."""

    def demand_matrix(self) -> npt.NDArray[np.float32]:
        """Optional fast-path: return an ``(n_records, 3)`` float32 matrix of
        ``(cpu, mem, net)`` demands, sorted by arrival time.

        Default implementation materialises the trace via iteration and raises
        if the trace is too large. Implementations backed by columnar formats
        (Parquet) should override.
        """
        rows = [r.demand.as_array() for r in self]
        return np.stack(rows).astype(np.float32)