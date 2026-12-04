"""Tests for power model."""

import pytest
from cloudrl.simulator.power import calculate_power


def test_calculate_power() -> None:
    # At 0% utilization, draw idle
    assert calculate_power(0.0, idle_watts=100, max_watts=400) == 100.0
    
    # At 100% utilization, draw max
    assert calculate_power(1.0, idle_watts=100, max_watts=400) == 400.0
    
    # At 50% utilization, draw halfway
    assert calculate_power(0.5, idle_watts=100, max_watts=400) == 250.0