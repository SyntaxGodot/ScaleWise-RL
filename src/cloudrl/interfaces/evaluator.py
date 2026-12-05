from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

import numpy as np

from cloudrl.interfaces.agent import AgentABC


@dataclass(frozen=True, slots=True)
class EvalReport:
    scenario_name: str
    n_episodes: int
    mean_return: float
    std_return: float
    mean_cost: float
    mean_energy_wh: float
    p95_latency_ms: float
    availability: float
    violation_rate: float
    churn: float
    per_episode: Sequence[Mapping[str, float]] = field(default_factory=tuple)
    extras: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.n_episodes <= 0:
            raise ValueError("n_episodes must be > 0")
        if not np.isfinite(self.mean_return):
            raise ValueError("mean_return must be finite")
        if not 0.0 <= self.availability <= 1.0:
            raise ValueError("availability must be in [0, 1]")
        if not 0.0 <= self.violation_rate <= 1.0:
            raise ValueError("violation_rate must be in [0, 1]")


class EvaluatorABC(ABC):
    """Evaluates an agent on one or more scenarios."""

    @abstractmethod
    def evaluate(
        self,
        agent: AgentABC,
        *,
        scenario_names: Sequence[str],
        n_episodes: int,
        seed: int,
    ) -> Sequence[EvalReport]:
        """Run evaluation and return one :class:`EvalReport` per scenario.

        Args:
            agent: A *trained* agent. Implementations must not call
                ``agent.update``.
            scenario_names: Scenario identifiers (validated against a registry).
            n_episodes: Episodes per scenario.
            seed: Master seed; each episode gets ``seed + i``.

        Returns:
            One :class:`EvalReport` per scenario, in the same order.
        """
