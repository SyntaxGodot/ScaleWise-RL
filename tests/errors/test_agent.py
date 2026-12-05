"""Tests for agent errors."""

from cloudrl.errors.agent import ConvergenceError, PolicyError
from cloudrl.errors.base import ErrorCode


def test_policy_error() -> None:
    err = PolicyError("NaN action")
    assert err.code == ErrorCode.POLICY


def test_convergence_error() -> None:
    err = ConvergenceError("Loss exploded")
    assert err.code == ErrorCode.CONVERGENCE
    assert isinstance(err, PolicyError)
