"""Tests for cloudrl.interfaces.workload."""

from __future__ import annotations

from collections.abc import Iterator

import numpy as np
import pytest

from cloudrl.interfaces.types import ResourceVector, Seconds, SimTime, TraceId
from cloudrl.interfaces.workload import TraceRecord, WorkloadSourceABC


def _rec(t: float) -> TraceRecord:
    return TraceRecord(
        arrival_time=SimTime(t),
        duration=Seconds(1.0),
        demand=ResourceVector(1.0, 1.0, 0.1),
        tenant_id="t0",
        trace_id=TraceId("trace"),
    )


class TestTraceRecord:
    def test_valid(self) -> None:
        r = _rec(0.0)
        assert r.tenant_id == "t0"

    def test_rejects_negative_arrival(self) -> None:
        with pytest.raises(ValueError):
            TraceRecord(
                arrival_time=SimTime(-1.0),
                duration=Seconds(1.0),
                demand=ResourceVector(1, 1, 1),
                tenant_id="t",
                trace_id=TraceId("x"),
            )

    def test_rejects_negative_duration(self) -> None:
        with pytest.raises(ValueError):
            TraceRecord(
                arrival_time=SimTime(0.0),
                duration=Seconds(-1.0),
                demand=ResourceVector(1, 1, 1),
                tenant_id="t",
                trace_id=TraceId("x"),
            )


class _ListSource(WorkloadSourceABC):
    def __init__(self, records: list[TraceRecord]) -> None:
        self._recs = records
        self._cursor = 0

    @property
    def trace_id(self) -> TraceId:
        return TraceId("list")

    def arrivals_between(self, start: SimTime, end: SimTime) -> list[TraceRecord]:
        return [r for r in self._recs if start <= r.arrival_time < end]

    def peek(self) -> TraceRecord | None:
        if self._cursor >= len(self._recs):
            return None
        return self._recs[self._cursor]

    def __iter__(self) -> Iterator[TraceRecord]:
        return iter(self._recs)

    def reset(self) -> None:
        self._cursor = 0

    @property
    def horizon(self) -> SimTime:
        return SimTime(10.0) if self._recs else SimTime(0.0)


def test_list_source() -> None:
    recs = [_rec(0.0), _rec(1.0), _rec(2.0)]
    src = _ListSource(recs)
    assert src.trace_id == "list"
    assert src.peek() is recs[0]
    assert src.arrivals_between(SimTime(0.5), SimTime(2.0)) == [recs[1]]
    assert list(src) == recs
    src.reset()
    assert src.peek() is recs[0]
    assert src.horizon == 10.0


def test_demand_matrix_shape() -> None:
    src = _ListSource([_rec(0.0), _rec(1.0)])
    m = src.demand_matrix()
    assert m.shape == (2, 3)
    assert m.dtype == np.float32


def test_abstract_cannot_instantiate() -> None:
    with pytest.raises(TypeError):
        WorkloadSourceABC()  # type: ignore[abstract]
