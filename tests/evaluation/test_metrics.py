"""Tests for metrics calculation."""

import pytest
import numpy as np
from cloudrl.evaluation.metrics import MetricsCalculator


def test_compute_episode_metrics() -> None:
    rewards = [-1.0, -1.0, -1.0]
    costs = [0.1, 0.1, 0.1]
    energies = [10.0, 10.0, 10.0]
    violations = [0, 1, 0]
    utils = [0.5, 0.8, 0.2]
    
    metrics = MetricsCalculator.compute_episode_metrics(
        rewards, costs, energies, violations, utils
    )
    
    assert metrics.total_reward == -3.0
    assert metrics.total_cost_usd == pytest.approx(0.3)
    assert metrics.total_energy_wh == 30.0
    assert metrics.total_violations == 1


def test_empty_episode() -> None:
    with pytest.raises(ValueError):
        MetricsCalculator.compute_episode_metrics([], [], [], [], [])


def test_aggregate_episodes() -> None:
    e1 = MetricsCalculator.compute_episode_metrics([-1], [0.1], [10], [0], [0.5])
    e2 = MetricsCalculator.compute_episode_metrics([-3], [0.3], [30], [1], [0.8])
    
    agg = MetricsCalculator.aggregate_episodes([e1, e2])
    
    assert agg["mean_reward"] == -2.0
    assert agg["mean_violations"] == 0.5