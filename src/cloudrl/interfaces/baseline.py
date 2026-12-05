from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping
from typing import Any

import numpy as np
import numpy.typing as npt

from cloudrl.interfaces.environment import ActionT, ObservationT


class BaselinePolicyABC(ABC):
    """A non-learning policy used for comparison and safety fallback."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable baseline name for plots/tables."""

    @abstractmethod
    def reset(self) -> None:
        """Reset episode-scoped internal state (integrators, windows, models)."""

    @abstractmethod
    def act(self, observation: ObservationT) -> ActionT:
        """Select an action deterministically.

        Args:
            observation: Current observation.

        Returns:
            The chosen action.
        """

    @abstractmethod
    def config(self) -> Mapping[str, Any]:
        """Return the hyperparameters that define this baseline (for reporting)."""

    def state_dict(self) -> Mapping[str, npt.NDArray[np.generic]]:
        """Optional: persist learned/identified parameters for MPC baselines.

        Default returns an empty mapping (stateless baselines are common).
        """
        return {}
