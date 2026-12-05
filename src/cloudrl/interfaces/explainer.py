"""Explainability contract (SHAP, attention maps, decision traces)."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import numpy.typing as npt

from cloudrl.interfaces.agent import AgentABC
from cloudrl.interfaces.environment import ObservationT


@dataclass(frozen=True, slots=True)
class Explanation:
    """A single explanation record."""

    method: str
    action: Any
    feature_attributions: npt.NDArray[np.float32]
    feature_names: Sequence[str]
    summary: str
    extras: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.feature_attributions.ndim != 1:
            raise ValueError("feature_attributions must be 1-D")
        if len(self.feature_names) != self.feature_attributions.shape[0]:
            raise ValueError("feature_names must align with feature_attributions")


class ExplainerABC(ABC):
    """Produces Explanation objects for a trained agent."""

    @property
    @abstractmethod
    def method_name(self) -> str:
        """Return the stable method name (e.g., "shap", "attention")."""

    @abstractmethod
    def explain(
        self,
        agent: AgentABC,
        observation: ObservationT,
        *,
        top_k: int = 10,
    ) -> Explanation:
        """Explain the agent's action for a given observation.

        Args:
            agent: The trained agent.
            observation: The observation that was explained.
            top_k: Return at most top_k features in summary.

        Returns:
            An Explanation.
        """
