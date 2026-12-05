from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Protocol, runtime_checkable

from cloudrl.interfaces.agent import AgentABC, UpdateStats


@runtime_checkable
class TrainingConfigProtocol(Protocol):
    """Structural type for a training config (see ``cloudrl.configs``)."""

    total_steps: int
    eval_interval: int
    checkpoint_interval: int
    seed: int
    experiment_name: str


@dataclass(frozen=True, slots=True)
class TrainResult:
    """Summary returned by :meth:`TrainerABC.run`.

    Attributes:
        total_steps: Number of env steps taken.
        total_episodes: Number of episodes completed.
        best_eval_return: Best mean return observed at an eval checkpoint.
        final_agent_state_path: Path to the last saved agent state.
        mlflow_run_id: The MLflow run ID (``""`` if tracking is disabled).
    """

    total_steps: int
    total_episodes: int
    best_eval_return: float
    final_agent_state_path: str
    mlflow_run_id: str = ""


class TrainerABC(ABC):
    """Abstract training-loop driver."""

    @abstractmethod
    def setup(self) -> None:
        """Build envs, agents, constraints, logging, and checkpoint dirs."""

    @abstractmethod
    def run(self) -> TrainResult:
        """Run the full training loop and return a :class:`TrainResult`."""

    @abstractmethod
    def step(self) -> UpdateStats | None:
        """Execute one training step (single update or rollout+update).

        Returns:
            :class:`UpdateStats` if an update happened this step, else ``None``.
        """

    @abstractmethod
    def save_checkpoint(self, path: str) -> None:
        """Write a full checkpoint (agent + constraint + optimiser state)."""

    @abstractmethod
    def load_checkpoint(self, path: str) -> None:
        """Restore from a checkpoint produced by :meth:`save_checkpoint`."""

    @property
    @abstractmethod
    def agent(self) -> AgentABC:
        """The (primary) agent being trained."""

    def teardown(self) -> None:  # noqa: B027
        """Release resources. Default is a no-op."""

    def metrics(self) -> Mapping[str, float]:
        """Return current scalar metrics for logging. Default empty."""
        return {}
