from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, IntEnum, auto
from typing import NewType

import numpy as np
import numpy.typing as npt

# ---------------------------------------------------------------------------
# Numeric domain aliases (documentation-only; runtime type is float / int).
# ---------------------------------------------------------------------------
Seconds = NewType("Seconds", float)
"""Wall-clock or simulated duration, in seconds (must be >= 0)."""

SimTime = NewType("SimTime", float)
"""Monotonic simulated timestamp, in seconds since episode start."""

Money = NewType("Money", float)
"""Cost in USD (must be >= 0)."""

Power = NewType("Power", float)
"""Instantaneous electrical power, in watts (must be >= 0)."""

# ---------------------------------------------------------------------------
# Identifier aliases.
# ---------------------------------------------------------------------------
AgentId = NewType("AgentId", str)
EpisodeId = NewType("EpisodeId", int)
StepId = NewType("StepId", int)
TraceId = NewType("TraceId", str)


class ActionSpaceKind(str, Enum):
    """Kind of action space exposed by an environment or agent.

    Attributes:
        DISCRETE: ``gymnasium.spaces.Discrete``.
        MULTI_DISCRETE: ``gymnasium.spaces.MultiDiscrete``.
        BOX: ``gymnasium.spaces.Box`` (continuous).
        DICT: ``gymnasium.spaces.Dict`` (heterogeneous, per-node or per-tenant).
    """

    DISCRETE = "discrete"
    MULTI_DISCRETE = "multi_discrete"
    BOX = "box"
    DICT = "dict"


class SLAKind(str, Enum):
    """Service-level-agreement signal that an environment must track.

    Attributes:
        P95_LATENCY: 95th percentile request latency, milliseconds.
        AVAILABILITY: Fraction of successful requests in ``[0, 1]``.
        THROUGHPUT: Requests served per second.
    """

    P95_LATENCY = "p95_latency_ms"
    AVAILABILITY = "availability"
    THROUGHPUT = "throughput_rps"


class Severity(IntEnum):
    """Ordinal severity used by constraint signals and health checks."""

    OK = 0
    WARN = 1
    VIOLATION = 2
    CRITICAL = 3


@dataclass(frozen=True, slots=True)
class SLABudget:
    """Hard SLA targets an environment must not violate (per episode average).

    Attributes:
        p95_latency_ms: Upper bound on p95 request latency, milliseconds.
        availability: Lower bound on successful-request fraction in ``[0, 1]``.
        max_violations: Optional cap on total violations per episode (``None``
            means "unbounded" — only averaging constraints apply).
    """

    p95_latency_ms: float = 200.0
    availability: float = 0.999
    max_violations: int | None = None

    def __post_init__(self) -> None:
        if self.p95_latency_ms <= 0:
            raise ValueError("p95_latency_ms must be > 0")
        if not 0.0 <= self.availability <= 1.0:
            raise ValueError("availability must be in [0, 1]")
        if self.max_violations is not None and self.max_violations < 0:
            raise ValueError("max_violations must be >= 0 or None")


@dataclass(frozen=True, slots=True)
class ResourceVector:
    """A point in resource space: CPU cores, memory GiB, and network Gbps.

    Attributes:
        cpu_cores: Allocated CPU cores (must be >= 0).
        memory_gib: Allocated memory in gibibytes (must be >= 0).
        network_gbps: Allocated network bandwidth in Gbps (must be >= 0).
    """

    cpu_cores: float
    memory_gib: float
    network_gbps: float

    def __post_init__(self) -> None:
        for name in ("cpu_cores", "memory_gib", "network_gbps"):
            if getattr(self, name) < 0:
                raise ValueError(f"{name} must be >= 0")

    def as_array(self) -> npt.NDArray[np.float32]:
        """Return this vector as a float32 array of shape ``(3,)``."""
        return np.array(
            [self.cpu_cores, self.memory_gib, self.network_gbps],
            dtype=np.float32,
        )


@dataclass(frozen=True, slots=True)
class MoneyPower:
    """A scalar pair for reward decomposition (cost and energy in one object).

    Attributes:
        cost_usd: Monetary cost in USD (>= 0).
        energy_wh: Energy in watt-hours (>= 0).
    """

    cost_usd: float
    energy_wh: float

    def __post_init__(self) -> None:
        if self.cost_usd < 0:
            raise ValueError("cost_usd must be >= 0")
        if self.energy_wh < 0:
            raise ValueError("energy_wh must be >= 0")

    def total(self, energy_price_per_kwh: float = 0.10) -> float:
        """Combine cost and energy into a single scalar (USD).

        Args:
            energy_price_per_kwh: Price of energy in USD per kWh.

        Returns:
            ``cost_usd + (energy_wh / 1000) * energy_price_per_kwh``.
        """
        if energy_price_per_kwh < 0:
            raise ValueError("energy_price_per_kwh must be >= 0")
        return self.cost_usd + (self.energy_wh / 1000.0) * energy_price_per_kwh


@dataclass(frozen=True, slots=True)
class RNG:
    """A frozen pair of numpy random generators for deterministic sampling.

    Attributes:
        numpy: Numpy ``Generator`` used for trajectory sampling.
        torch_seed: A plain int seed passed to ``torch.manual_seed``.
    """

    numpy: np.random.Generator
    torch_seed: int

    def __post_init__(self) -> None:
        if self.torch_seed < 0:
            raise ValueError("torch_seed must be >= 0")


# Sentinel for "no bound" on rollout horizon.
INFINITE_HORIZON: int = 2**31 - 1