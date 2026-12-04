"""Tests for math utilities."""

import pytest

from cloudrl.utils.math import safe_div, ema, percentile


def test_safe_div() -> None:
    assert safe_div(10, 2) == 5.0
    assert safe_div(10, 0) == 0.0
    assert safe_div(10, 0, default=99.0) == 99.0


def test_ema() -> None:
    vals = [1.0, 2.0, 3.0]
    # alpha=0.5 means equal weighting to the most recent point
    assert ema(vals, alpha=0.5) == 2.25


def test_percentile() -> None:
    vals = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert percentile(vals, 50) == 4.5