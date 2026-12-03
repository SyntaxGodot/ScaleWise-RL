"""Simulator contract: the discrete-time cluster/network model that both RL
agents and baselines interact with.

A simulator owns the physics of the system (queues, servers, network links,
failures) and exposes *only* this ABC to the outer world. It must be
deterministic given a seed and an action sequence.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Mapping

import numpy as np
import numpy.typing as npt

from cloudrl.interfaces.types import (
    MoneyPower,
    ResourceVector,
    RNG,
    SLABudget,
    SLAKind,
    SimTime,
)

# A node-level occupancy snapshot is (cpu_util, mem_util, net_util) in [0, 1].
NodeUtilization = tuple[float, float, float]

# A per-node pending-work counts vector, shape (num_nodes,).
QueueDepth = npt.NDArray[np.int32]

# A per-node admitted-throughput vector, shape (num_nodes,).
Throughput = npt.NDArray[np.float32]


@dataclass(frozen=True, slots=True)
class ClusterState:
    """Immutable snapshot of the cluster at a single simulated tick.

    Attributes:
        time: Simulated timestamp in seconds since episode start.
        utilization: Per-node ``(cpu, mem, net)`` utilisation, each in ``[0, 1]``.
            Shape ``(num_nodes, 3)``.
        queue_depth: Per-node pending job counts. Shape ``(num_nodes,)``.
        throughput_rps: Per-node admitted requests per second. Shape ``(num_nodes,)``.
        p95_latency_ms: Cluster-wide p95 request latency, milliseconds.
        availability: Cluster-wide successful-request fraction, in ``[0, 1]``.
        active_nodes: Boolean mask of nodes currently serving traffic.
        price: Instantaneous cost + energy for this tick.
        rng: Reserved for downstream determinism; unused by the snapshot itself.
    """

    time: SimTime
    utilization: npt.NDArray[np.float32]
    queue_depth: npt.NDArray[np.int32]
    throughput_rps: npt.NDArray[np.float32]
    p95_latency_ms: float
    availability: float
    active_nodes: npt.NDArray[np.bool_]
    price: MoneyPower
    rng: RNG | None = field(default=None, compare=False, repr=False)

    def __post_init__(self) -> None:
        if self.utilization.ndim != 2 or self.utilization.shape[1] != 3:
            raise ValueError("utilization must have shape (num_nodes, 3)")
        n = self.utilization.shape[0]
        if self.queue_depth.shape != (n,):
            raise ValueError("queue_depth must have shape (num_nodes,)")
        if self.throughput_rps.shape != (n,):
            raise ValueError("throughput_rps must have shape (num_nodes,)")
        if self.active_nodes.shape != (n,):
            raise ValueError("active_nodes must have shape (num_nodes,)")
        if not 0.0 <= self.availability <= 1.0:
            raise ValueError("availability must be in [0, 1]")
        if self.p95_latency_ms < 0:
            raise ValueError("p95_latency_ms must be >= 0")

    @property
    def num_nodes(self) -> int:
        """Number of nodes represented by this snapshot."""
        return int(self.utilization.shape[0])

    def violated(self, budget: SLABudget) -> bool:
        """Return ``True`` iff this tick violates the given SLA budget.

        Args:
            budget: The SLA target set to check against.

        Returns:
            ``True`` if p95 latency exceeds the budget or availability falls
            below the budget.
        """
        if self.p95_latency_ms > budget.p95_latency_ms:
            return True
        if self.availability < budget.availability:
            return True
        return False


@dataclass(frozen=True, slots=True)
class SimulatorStepResult:
    """Return type of :meth:`SimulatorABC.step`.

    Attributes:
        state: The post-transition cluster snapshot.
        cost: Cost + energy incurred during the transition.
        sla: A mapping from :class:`SLAKind` to its observed scalar value.
        violations: Number of SLA violations that occurred during the tick.
        done: ``True`` if the episode is terminal.
        info: Free-form diagnostic metadata (must be JSON-serialisable).
    """

    state: ClusterState
    cost: MoneyPower
    sla: Mapping[SLAKind, float]
    violations: int
    done: bool
    info: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.violations < 0:
            raise ValueError("violations must be >= 0")


class SimulatorABC(ABC):
    """Abstract cluster/network simulator.

    Implementations must be *deterministic given a seed and the sequence of
    actions supplied to :meth:`step`*. No hidden global RNG state is permitted.

    Lifecycle::

        sim = MySimulator(config, seed=42)
        sim.reset()
        for action in actions:
            result = sim.step(action)
            if result.done:
                sim.reset()
    """

    @abstractmethod
    def reset(self) -> ClusterState:
        """Reset the simulator to its initial state and return the first snapshot.

        Returns:
            The initial :class:`ClusterState`.
        """

    @abstractmethod
    def step(self, action: npt.NDArray[np.generic]) -> SimulatorStepResult:
        """Advance the simulation by one tick under ``action``.

        Args:
            action: The decision vector supplied by an agent or baseline.
                Shape and dtype depend on :attr:`action_spec`; validated by the
                implementation.

        Returns:
            A :class:`SimulatorStepResult` describing the new state.

        Raises:
            ValueError: If ``action`` shape/dtype does not match
                :attr:`action_spec`.
        """

    @abstractmethod
    def action_spec(self) -> Mapping[str, Any]:
        """Return a JSON-serialisable description of the action space.

        Returns:
            A mapping with at least ``{"kind": ActionSpaceKind, "shape": tuple}``.
        """

    @abstractmethod
    def observation_spec(self) -> Mapping[str, Any]:
        """Return a JSON-serialisable description of :class:`ClusterState`."""

    @property
    @abstractmethod
    def horizon(self) -> int:
        """Maximum number of steps per episode before ``done`` is forced."""

    def close(self) -> None:
        """Release any resources (threads, files). Default is a no-op."""