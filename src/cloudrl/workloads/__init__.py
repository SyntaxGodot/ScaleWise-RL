"""Public interface for workload traces."""

from cloudrl.workloads.base import TraceRecord, WorkloadSource
from cloudrl.workloads.google.loader import GoogleTraceLoader
from cloudrl.workloads.synthetic.diurnal import DiurnalWorkload
from cloudrl.workloads.synthetic.poisson import PoissonWorkload

__all__ = [
    "TraceRecord",
    "WorkloadSource",
    "PoissonWorkload",
    "DiurnalWorkload",
    "GoogleTraceLoader",
]
