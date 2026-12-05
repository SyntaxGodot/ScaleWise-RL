from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import numpy.typing as npt
import torch

from cloudrl.interfaces.environment import ActionT, ObservationT
from cloudrl.interfaces.types import AgentId


@dataclass(frozen=True, slots=True)
class ActResult:
    """The result of a single :meth:`AgentABC.act` call.

    Attributes:
        action: The chosen action, matching the env's action kind.
        log_prob: Log-probability of the action under the current policy
            (``None`` for deterministic agents).
        value: The critic's value estimate for the current observation
            (``None`` for agents without a critic).
        extras: Algorithm-specific payload (e.g. ``"q_values"``, ``"lagrange"``).
    """

    action: ActionT
    log_prob: float | None = None
    value: float | None = None
    extras: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class UpdateStats:
    """Diagnostics emitted by :meth:`AgentABC.update`.

    Attributes:
        policy_loss: Mean policy (actor) loss this update.
        value_loss: Mean value (critic) loss this update.
        entropy: Mean policy entropy.
        extra: Free-form diagnostics (e.g. per-constraint Lagrange multipliers).
    """

    policy_loss: float
    value_loss: float
    entropy: float
    extra: Mapping[str, float] = field(default_factory=dict)


class AgentABC(ABC):
    """Abstract RL agent.

    Agents are *pure* with respect to observations: :meth:`act` must not mutate
    the observation array. Any stochasticity must flow through :attr:`rng_seed`.
    """

    @property
    @abstractmethod
    def agent_id(self) -> AgentId:
        """Stable identifier used for logging and checkpointing."""

    @property
    @abstractmethod
    def rng_seed(self) -> int:
        """The seed used to construct the agent's RNG. Immutable."""

    @abstractmethod
    def act(
        self,
        observation: ObservationT,
        *,
        deterministic: bool = False,
    ) -> ActResult:
        """Select an action for ``observation``.

        Args:
            observation: The current observation.
            deterministic: If ``True``, use the mean/mode of the policy.

        Returns:
            An :class:`ActResult`.
        """

    @abstractmethod
    def update(self, batch: Mapping[str, npt.NDArray[np.generic]]) -> UpdateStats:
        """Perform one gradient update on a batch of transitions.

        Args:
            batch: A mapping of arrays keyed by the algorithm's field names
                (``"obs"``, ``"actions"``, ``"rewards"``, ``"next_obs"``,
                ``"dones"``, and, for constrained agents, ``"costs"``).

        Returns:
            An :class:`UpdateStats`.
        """

    @abstractmethod
    def state_dict(self) -> Mapping[str, Any]:
        """Return a picklable state dict for checkpointing.

        Must include network weights, optimiser state, and the RNG state.
        """

    @abstractmethod
    def load_state_dict(self, state: Mapping[str, Any]) -> None:
        """Restore state produced by :meth:`state_dict`."""

    @abstractmethod
    def to(self, device: torch.device | str) -> AgentABC:
        """Move all tensors to ``device`` and return ``self`` for chaining."""

    def train(self) -> None:  # noqa: B027
        """Put the underlying modules in training mode. Default is a no-op."""

    def eval(self) -> None:  # noqa: B027
        """Put the underlying modules in eval mode. Default is a no-op."""
