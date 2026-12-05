"""Diurnal (daily) seasonality workload generator."""

from __future__ import annotations

from collections.abc import Iterator

import numpy as np

from cloudrl.interfaces.types import ResourceVector, Seconds, SimTime
from cloudrl.interfaces.workload import TraceRecord
from cloudrl.workloads.base import WorkloadSource


class DiurnalWorkload(WorkloadSource):
    """Generates a workload that follows a sine wave (daily peak)."""

    def __init__(
        self,
        base_rate: float,
        amplitude: float,
        horizon: float = 86400.0,
        seed: int = 42,
    ) -> None:
        super().__init__("synthetic_diurnal", horizon)
        self.base_rate = base_rate
        self.amplitude = amplitude
        self._rng = np.random.default_rng(seed)
        self._records = self._generate()

    def _generate(self) -> list[TraceRecord]:
        records = []
        t = 0.0
        while t < float(self.horizon):
            current_rate = self.base_rate + self.amplitude * np.sin(
                2 * np.pi * t / float(self.horizon)
            )
            current_rate = max(0.01, current_rate)
            inter_arrival = self._rng.exponential(1.0 / current_rate)
            t += inter_arrival
            if t >= float(self.horizon):
                break
            demand = ResourceVector(cpu_cores=0.5, memory_gib=1.0, network_gbps=0.05)
            records.append(
                TraceRecord(
                    arrival_time=SimTime(t),
                    duration=Seconds(5.0),
                    demand=demand,
                    tenant_id="default",
                    trace_id=self.trace_id,
                )
            )
        return records

    def __iter__(self) -> Iterator[TraceRecord]:
        return iter(self._records)
