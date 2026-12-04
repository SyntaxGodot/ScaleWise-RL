"""Public interface for workload traces."""

from cloudrl.workloads.base import TraceRecord, WorkloadSource
from cloudrl.workloads.synthetic.poisson import PoissonWorkload
from cloudrl.workloads.synthetic.diurnal import DiurnalWorkload
from cloudrl.workloads.google.loader import GoogleTraceLoader

__all__ = [
    "TraceRecord",
    "WorkloadSource",
    "PoissonWorkload",
    "DiurnalWorkload",
    "GoogleTraceLoader",
]