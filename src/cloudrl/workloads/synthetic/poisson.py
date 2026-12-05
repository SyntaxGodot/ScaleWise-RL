"""Poisson arrival workload generator."""

from __future__ import annotations

import numpy as np
from typing import Iterator

from cloudrl.interfaces.types import ResourceVector, SimTime
from cloudrl.interfaces.workload import TraceRecord
from cloudrl.workloads.base import WorkloadSource


class PoissonWorkload(WorkloadSource):
    """Generates arrivals following a Poisson process."""

    def __init__(
        self, 
        rate: float, 
        horizon: float = 3600.0, 
        seed: int = 42
    ) -> None:
        """Initialize the generator.
        
        Args:
            rate: Arrivals per second (lambda).
            horizon: Total simulated time in seconds.
            seed: Random seed.
        """
        super().__init__("synthetic_poisson", horizon)
        self.rate = rate
        self._rng = np.random.default_rng(seed)
        self._records = self._generate()

    def _generate(self) -> list[TraceRecord]:
        records = []
        t = 0.0
        while t < self.horizon:
            # Time until next arrival follows exponential distribution
            inter_arrival = self._rng.exponential(1.0 / self.rate)
            t += inter_arrival
            if t >= self.horizon:
                break
            
            # Fixed demand for this synthetic trace
            demand = ResourceVector(cpu_cores=1.0, memory_gib=2.0, network_gbps=0.1)
            duration = float(self._rng.exponential(10.0))
            
            records.append(TraceRecord(
                arrival_time=SimTime(t),
                duration=duration,
                demand=demand
            ))
        return records

    def __iter__(self) -> Iterator[TraceRecord]:
        return iter(self._records)