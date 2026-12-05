"""Tests for cloudrl.interfaces.constraint."""

from __future__ import annotations

from collections.abc import Mapping

import numpy as np
import pytest

from cloudrl.interfaces.constraint import ConstraintABC, ConstraintSignal


class TestConstraintSignal:
    def test_valid(self) -> None:
        s = ConstraintSignal(
            penalty=1.0,
            multipliers={"lat": 0.5},
            per_constraint_cost={"lat": 200.0},
            per_constraint_budget={"lat": 100.0},
            violation=True,
            severity=2,
        )
        assert s.violation is True

    def test_rejects_nan_penalty(self) -> None:
        with pytest.raises(ValueError):
            ConstraintSignal(
                penalty=float("nan"),
                multipliers={},
                per_constraint_cost={},
                per_constraint_budget={},
                violation=False,
            )

    def test_rejects_negative_multiplier(self) -> None:
        with pytest.raises(ValueError):
            ConstraintSignal(
                penalty=0.0,
                multipliers={"x": -1.0},
                per_constraint_cost={},
                per_constraint_budget={},
                violation=False,
            )

    def test_rejects_out_of_range_severity(self) -> None:
        with pytest.raises(ValueError):
            ConstraintSignal(
                penalty=0.0,
                multipliers={},
                per_constraint_cost={},
                per_constraint_budget={},
                violation=False,
                severity=4,
            )


class _DummyConstraint(ConstraintABC):
    @property
    def name(self) -> str:
        return "dummy"

    def evaluate(self, per_constraint_cost: Mapping[str, float]) -> ConstraintSignal:
        return ConstraintSignal(
            penalty=0.0,
            multipliers={"x": 0.0},
            per_constraint_cost=dict(per_constraint_cost),
            per_constraint_budget={},
            violation=False,
        )

    def update(self, signal: ConstraintSignal) -> None:
        return None

    def state_dict(self) -> Mapping[str, object]:
        return {}

    def load_state_dict(self, state: Mapping[str, object]) -> None:
        return None

    @property
    def multipliers(self) -> Mapping[str, float]:
        return {"x": 0.0}


def test_dummy_constraint_lifecycle() -> None:
    c = _DummyConstraint()
    assert c.name == "dummy"
    sig = c.evaluate({"x": 1.0})
    assert sig.per_constraint_cost == {"x": 1.0}
    c.update(sig)
    assert c.state_dict() == {}
    c.load_state_dict({})
    c.reset()
    assert c.multipliers == {"x": 0.0}


def test_abstract_cannot_instantiate() -> None:
    with pytest.raises(TypeError):
        ConstraintABC()  # type: ignore[abstract]


def test_numpy_finite_check_importable() -> None:
    # Guards against accidental reliance on Python float nan.
    assert not np.isfinite(np.array([np.nan]))
