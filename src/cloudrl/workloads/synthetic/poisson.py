"""Poisson arrival workload generator."""

from __future__ import annotations

from collections.abc import Iterator

import numpy as np

from cloudrl.interfaces.types import ResourceVector, Seconds, SimTime
from cloudrl.interfaces.workload import TraceRecord
from cloudrl.workloads.base import WorkloadSource


class PoissonWorkload(WorkloadSource):
    """Generates arrivals following a Poisson process."""

    def __init__(self, rate: float, horizon: float = 3600.0, seed: int = 42) -> None:
        super().__init__("synthetic_poisson", horizon)
        self.rate = rate
        self._rng = np.random.default_rng(seed)
        self._records = self._generate()

    def _generate(self) -> list[TraceRecord]:
        records = []
        t = 0.0
        while t < float(self.horizon):
            inter_arrival = self._rng.exponential(1.0 / self.rate)
            t += inter_arrival
            if t >= float(self.horizon):
                break
            demand = ResourceVector(cpu_cores=1.0, memory_gib=2.0, network_gbps=0.1)
            duration = float(self._rng.exponential(10.0))
            records.append(
                TraceRecord(
                    arrival_time=SimTime(t),
                    duration=Seconds(duration),
                    demand=demand,
                    tenant_id="default",
                    trace_id=self.trace_id,
                )
            )
        return records

    def __iter__(self) -> Iterator[TraceRecord]:
        return iter(self._records)
