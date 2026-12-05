from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping
from typing import Any, SupportsFloat, TypeAlias

import numpy as np
import numpy.typing as npt

from cloudrl.interfaces.types import RNG, ActionSpaceKind

ObservationT: TypeAlias = npt.NDArray[np.float32]
ActionT: TypeAlias = npt.NDArray[np.generic] | int


class CloudEnvABC(ABC):
    """A single- or multi-agent environment with a constrained reward.

    The reward contract distinguishes *reward* from *cost*:

    * ``reward`` is the scalar an agent maximises.
    * ``info["cost"]`` is a mapping ``{constraint_name: float}`` of per-step
      constraint costs. Constraint modules turn these into Lagrange
      penalties. Keeping them separate is what enables constrained RL.
    """

    @abstractmethod
    def reset(
        self,
        *,
        seed: int | None = None,
        options: Mapping[str, Any] | None = None,
    ) -> tuple[ObservationT, Mapping[str, Any]]:
        """Reset the environment.

        Args:
            seed: Optional seed. Must reseed all internal RNG state.
            options: Optional reset overrides (e.g. ``{"episode_id": 7}``).

        Returns:
            A ``(observation, info)`` pair.
        """

    @abstractmethod
    def step(
        self, action: ActionT
    ) -> tuple[ObservationT, SupportsFloat, bool, bool, Mapping[str, Any]]:
        """Advance one step.

        Args:
            action: The action selected by an agent.

        Returns:
            ``(observation, reward, terminated, truncated, info)``. ``info``
            MUST contain ``"cost": Mapping[str, float]``.
        """

    @abstractmethod
    def action_space_kind(self) -> ActionSpaceKind:
        """Return the kind of action space this env exposes."""

    @abstractmethod
    def observation_space_shape(self) -> tuple[int, ...]:
        """Return the observation shape (dtype is always float32)."""

    @abstractmethod
    def rng(self) -> RNG:
        """Return the RNG handle so training loops can checkpoint it."""

    @property
    @abstractmethod
    def unwrapped_simulator_id(self) -> str:
        """Stable string ID of the underlying simulator (for tracking)."""

    def close(self) -> None:  # noqa: B027
        """Release env resources. Default is a no-op."""
