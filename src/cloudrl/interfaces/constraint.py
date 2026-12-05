from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True, slots=True)
class ConstraintSignal:
    """The output of a single constraint evaluation.

    Attributes:
        penalty: Scalar reward penalty to add to the base reward.
        multipliers: Current Lagrange multipliers, keyed by constraint name.
        per_constraint_cost: The raw per-constraint costs that produced this
            signal (``{name: cost}``).
        per_constraint_budget: The budget each cost is measured against.
        violation: Whether any constraint exceeded its budget this step.
        severity: Aggregate ordinal severity (see :class:`Severity`).
    """

    penalty: float
    multipliers: Mapping[str, float]
    per_constraint_cost: Mapping[str, float]
    per_constraint_budget: Mapping[str, float]
    violation: bool
    severity: int = 0

    def __post_init__(self) -> None:
        if not np.isfinite(self.penalty):
            raise ValueError("penalty must be finite")
        for k, v in self.multipliers.items():
            if v < 0:
                raise ValueError(f"multiplier {k!r} must be >= 0")
        if self.severity < 0 or self.severity > 3:
            raise ValueError("severity must be in [0, 3]")


class ConstraintABC(ABC):
    """A constraint module.

    Lifecycle per step::

        signal = constraint.evaluate(info["cost"])
        penalised_reward = reward - signal.penalty
        constraint.update(signal)   # optional, for adaptive multipliers
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Stable name used as a key in logs and checkpoint state."""

    @abstractmethod
    def evaluate(self, per_constraint_cost: Mapping[str, float]) -> ConstraintSignal:
        """Turn raw costs into a penalty signal.

        Args:
            per_constraint_cost: The ``info["cost"]`` dict from the env.

        Returns:
            A :class:`ConstraintSignal`.
        """

    @abstractmethod
    def update(self, signal: ConstraintSignal) -> None:
        """Update internal state (e.g. multipliers) given the last signal."""

    @abstractmethod
    def state_dict(self) -> Mapping[str, object]:
        """Return a picklable state for checkpointing."""

    @abstractmethod
    def load_state_dict(self, state: Mapping[str, object]) -> None:
        """Restore state produced by :meth:`state_dict`."""

    @property
    @abstractmethod
    def multipliers(self) -> Mapping[str, float]:
        """Current multipliers (for logging)."""

    def reset(self) -> None:  # noqa: B027
        """Reset episode-scoped state (e.g. episode cost accumulators)."""
