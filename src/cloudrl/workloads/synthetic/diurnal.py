"""Diurnal (daily) seasonality workload generator."""

from __future__ import annotations

import numpy as np
from typing import Iterator

from cloudrl.interfaces.types import ResourceVector, SimTime
from cloudrl.interfaces.workload import TraceRecord
from cloudrl.workloads.base import WorkloadSource


class DiurnalWorkload(WorkloadSource):
    """Generates a workload that follows a sine wave (daily peak)."""

    def __init__(
        self, 
        base_rate: float, 
        amplitude: float,
        horizon: float = 86400.0, # 24 hours
        seed: int = 42
    ) -> None:
        """Initialize the generator."""
        super().__init__("synthetic_diurnal", horizon)
        self.base_rate = base_rate
        self.amplitude = amplitude
        self._rng = np.random.default_rng(seed)
        self._records = self._generate()

    def _generate(self) -> list[TraceRecord]:
        records = []
        t = 0.0
        
        while t < self.horizon:
            # Rate varies sinusoidally over the day
            current_rate = self.base_rate + self.amplitude * np.sin(2 * np.pi * t / self.horizon)
            current_rate = max(0.01, current_rate)
            
            inter_arrival = self._rng.exponential(1.0 / current_rate)
            t += inter_arrival
            if t >= self.horizon:
                break
                
            demand = ResourceVector(cpu_cores=0.5, memory_gib=1.0, network_gbps=0.05)
            records.append(TraceRecord(
                arrival_time=SimTime(t),
                duration=5.0,
                demand=demand
            ))
        return records

    def __iter__(self) -> Iterator[TraceRecord]:
        return iter(self._records)