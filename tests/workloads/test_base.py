"""Tests for base workload classes."""

import pytest
from cloudrl.interfaces.types import SimTime
from cloudrl.workloads.base import WorkloadSource


def test_workload_base() -> None:
    base = WorkloadSource("test", 100.0)
    assert base.trace_id == "test"
    assert base.horizon == 100.0
    assert base.peek() is None
    
    # Default arrivals_between should be empty
    assert base.arrivals_between(SimTime(0), SimTime(10)) == []