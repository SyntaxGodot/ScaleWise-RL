"""Tests for simulator errors."""

from cloudrl.errors.base import ErrorCode
from cloudrl.errors.simulator import SimulationError, TopologyError


def test_simulation_error() -> None:
    err = SimulationError("Queue overflow")
    assert err.code == ErrorCode.SIMULATION


def test_topology_error() -> None:
    err = TopologyError("Disconnected node")
    assert err.code == ErrorCode.TOPOLOGY
    assert isinstance(err, SimulationError)
