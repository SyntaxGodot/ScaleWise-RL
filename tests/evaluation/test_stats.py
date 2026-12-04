"""Tests for statistical analysis."""

import pytest
from cloudrl.evaluation.stats import bootstrap_ci


def test_bootstrap_ci() -> None:
    # Normal distribution mean=100, std=10
    data = [100.0] * 100
    lower, upper = bootstrap_ci(data, n_resamples=100)
    
    # Since all data is 100, CI should be exactly 100
    assert lower == 100.0
    assert upper == 100.0


def test_bootstrap_ci_variance() -> None:
    # Alternating high/low data
    data = [0.0, 100.0] * 50
    lower, upper = bootstrap_ci(data, n_resamples=100)
    
    assert lower < 50.0
    assert upper > 50.0


def test_empty_ci() -> None:
    with pytest.raises(ValueError):
        bootstrap_ci([])