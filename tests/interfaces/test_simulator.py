"""Tests for cloudrl.interfaces.simulator."""

from __future__ import annotations

import numpy as np
import pytest

from cloudrl.interfaces.simulator import (
    ClusterState,
    SimulatorABC,
    SimulatorStepResult,
)
from cloudrl.interfaces.types import MoneyPower, SimTime, SLABudget


def _state(**overrides: object) -> ClusterState:
    n = 2
    defaults = {
        "time": SimTime(0.0),
        "utilization": np.zeros((n, 3), dtype=np.float32),
        "queue_depth": np.zeros(n, dtype=np.int32),
        "throughput_rps": np.zeros(n, dtype=np.float32),
        "p95_latency_ms": 10.0,
        "availability": 1.0,
        "active_nodes": np.ones(n, dtype=np.bool_),
        "price": MoneyPower(cost_usd=0.0, energy_wh=0.0),
    }
    defaults.update(overrides)
    return ClusterState(**defaults)  # type: ignore[arg-type]


class TestClusterState:
    def test_num_nodes(self) -> None:
        s = _state()
        assert s.num_nodes == 2

    def test_violation_on_latency(self) -> None:
        s = _state(p95_latency_ms=500.0)
        assert s.violated(SLABudget(p95_latency_ms=200.0, availability=0.9))

    def test_violation_on_availability(self) -> None:
        s = _state(availability=0.5)
        assert s.violated(SLABudget(p95_latency_ms=200.0, availability=0.999))

    def test_no_violation(self) -> None:
        s = _state()
        assert not s.violated(SLABudget())

    def test_rejects_bad_util_shape(self) -> None:
        with pytest.raises(ValueError):
            _state(utilization=np.zeros((2, 2), dtype=np.float32))

    def test_rejects_mismatched_queue_shape(self) -> None:
        with pytest.raises(ValueError):
            _state(queue_depth=np.zeros(3, dtype=np.int32))

    def test_rejects_bad_availability(self) -> None:
        with pytest.raises(ValueError):
            _state(availability=1.5)

    def test_rejects_negative_latency(self) -> None:
        with pytest.raises(ValueError):
            _state(p95_latency_ms=-1.0)


class TestSimulatorStepResult:
    def test_rejects_negative_violations(self) -> None:
        with pytest.raises(ValueError):
            SimulatorStepResult(
                state=_state(),
                cost=MoneyPower(0.0, 0.0),
                sla={},
                violations=-1,
                done=False,
            )

    def test_accepts_valid(self) -> None:
        r = SimulatorStepResult(
            state=_state(),
            cost=MoneyPower(1.0, 2.0),
            sla={},
            violations=0,
            done=True,
            info={"k": "v"},
        )
        assert r.done is True


class _DummySim(SimulatorABC):
    def reset(self) -> ClusterState:
        return _state()

    def step(self, action: np.ndarray) -> SimulatorStepResult:  # type: ignore[type-arg]
        if action.shape != (2,):
            raise ValueError("bad shape")
        return SimulatorStepResult(_state(), MoneyPower(0, 0), {}, 0, False, {})

    def action_spec(self) -> dict[str, object]:
        return {"kind": "box", "shape": (2,)}

    def observation_spec(self) -> dict[str, object]:
        return {"shape": (2, 3)}

    @property
    def horizon(self) -> int:
        return 100


def test_dummy_sim_lifecycle() -> None:
    sim = _DummySim()
    st = sim.reset()
    assert st.num_nodes == 2
    res = sim.step(np.zeros(2, dtype=np.float32))
    assert not res.done
    assert sim.horizon == 100
    assert sim.action_spec()["shape"] == (2,)


def test_dummy_sim_step_validates_action() -> None:
    sim = _DummySim()
    with pytest.raises(ValueError):
        sim.step(np.zeros(3, dtype=np.float32))


def test_abstract_cannot_instantiate() -> None:
    with pytest.raises(TypeError):
        SimulatorABC()  # type: ignore[abstract]
