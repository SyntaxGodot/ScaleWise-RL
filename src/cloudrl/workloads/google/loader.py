"""Loader for the Google Cluster Trace."""

from __future__ import annotations

from collections.abc import Iterator

from cloudrl.interfaces.workload import TraceRecord
from cloudrl.workloads.base import WorkloadSource


class GoogleTraceLoader(WorkloadSource):
    """Loads a pre-processed Google Cluster Trace file."""

    def __init__(self, file_path: str) -> None:
        super().__init__("google_cluster_v3", horizon=86400.0)
        self.file_path = file_path
        self._records: list[TraceRecord] = []

    def __iter__(self) -> Iterator[TraceRecord]:
        return iter(self._records)
