"""Tests for stdlib interception."""

from cloudrl.logging.interceptors import intercept_stdlib_logging


def test_intercept() -> None:
    # Just ensures it runs without error
    intercept_stdlib_logging([])
