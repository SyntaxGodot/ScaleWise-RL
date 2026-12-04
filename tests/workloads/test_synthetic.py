"""Tests for synthetic workloads."""

from cloudrl.workloads.synthetic.poisson import PoissonWorkload
from cloudrl.workloads.synthetic.diurnal import DiurnalWorkload


def test_poisson_generation() -> None:
    w = PoissonWorkload(rate=1.0, horizon=10.0, seed=42)
    records = list(w)
    
    assert len(records) > 0
    assert all(r.arrival_time < 10.0 for r in records)
    # Rate is 1.0, so over 10 seconds we expect roughly 10 arrivals
    assert 5 <= len(records) <= 15 


def test_diurnal_generation() -> None:
    w = DiurnalWorkload(base_rate=1.0, amplitude=0.9, horizon=10.0)
    records = list(w)
    
    assert len(records) > 0
    assert all(r.arrival_time < 10.0 for r in records)