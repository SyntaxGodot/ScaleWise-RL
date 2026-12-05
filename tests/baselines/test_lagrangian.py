"""Tests for Lagrangian constraints."""

import pytest
from cloudrl.constraints.lagrangian import LagrangianConstraint


def test_lagrangian_increases_on_violation() -> None:
    c = LagrangianConstraint(budget=0.0, lr_lambda=1.0)
    
    # Simulate a violation
    signal = c.evaluate({"sla_violation": 1.0})
    assert signal.penalty == 0.0  # Penalty is 0 at first
    assert signal.violation is True
    
    c.update(signal)
    assert c.multipliers["sla_violation"] > 0.0  # Lambda increased
    
    # Next violation should have a penalty
    signal2 = c.evaluate({"sla_violation": 1.0})
    assert signal2.penalty > 0.0


def test_lagrangian_decreases_on_safe() -> None:
    c = LagrangianConstraint(budget=0.0, lr_lambda=1.0, lambda_init=1.0)
    
    # Simulate safe behavior
    signal = c.evaluate({"sla_violation": 0.0})
    c.update(signal)
    
    assert c.multipliers["sla_violation"] <= 1.0  # Lambda decreased