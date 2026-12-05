"""Prometheus metric wrappers."""

from __future__ import annotations

from prometheus_client import (
    CollectorRegistry,
)
from prometheus_client import (
    Counter as PromCounter,
)
from prometheus_client import (
    Gauge as PromGauge,
)
from prometheus_client import (
    Histogram as PromHistogram,
)

_REGISTRY = CollectorRegistry(auto_describe=True)


def get_registry() -> CollectorRegistry:
    """Get the global Prometheus registry."""
    return _REGISTRY


class Counter:
    """A monotonically increasing counter metric."""

    def __init__(self, name: str, description: str, labels: list[str] | None = None) -> None:
        self._metric = PromCounter(name, description, labels or [], registry=_REGISTRY)

    def inc(self, amount: float = 1.0, **labels: str) -> None:
        if amount < 0:
            raise ValueError("Counters can only increase")
        if labels:
            self._metric.labels(**labels).inc(amount)
        else:
            self._metric.inc(amount)


class Gauge:
    """A metric that can arbitrarily go up and down."""

    def __init__(self, name: str, description: str, labels: list[str] | None = None) -> None:
        self._metric = PromGauge(name, description, labels or [], registry=_REGISTRY)

    def set(self, value: float, **labels: str) -> None:
        if labels:
            self._metric.labels(**labels).set(value)
        else:
            self._metric.set(value)


class Histogram:
    """A metric that tracks the distribution of values."""

    def __init__(
        self,
        name: str,
        description: str,
        buckets: tuple[float, ...] = (0.01, 0.05, 0.1, 0.5, 1.0, 5.0),
        labels: list[str] | None = None,
    ) -> None:
        self._metric = PromHistogram(
            name, description, labels or [], buckets=buckets, registry=_REGISTRY
        )

    def observe(self, value: float, **labels: str) -> None:
        if labels:
            self._metric.labels(**labels).observe(value)
        else:
            self._metric.observe(value)
