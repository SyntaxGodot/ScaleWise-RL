"""Core Gymnasium environment for CloudRL."""

from __future__ import annotations

from typing import Any, Mapping

import numpy as np
import numpy.typing as npt

from cloudrl.interfaces.environment import CloudEnvABC, ActionT, ObservationT
from cloudrl.interfaces.types import ActionSpaceKind, RNG
from cloudrl.simulator.engine import Simulator


class CloudEnv(CloudEnvABC):
    """Standard environment for cloud autoscaling.
    
    Observation Space:
        Shape: (2 * num_servers + 1,)
        Includes: CPU utilization for each server, active status of each server, 
        and the current time normalized by the horizon.
        
    Action Space:
        Discrete(3)
        0: Scale down (remove 1 server)
        1: No-op
        2: Scale up (add 1 server)
    """

    def __init__(self, num_servers: int = 10, max_steps: int = 24, seed: int = 42) -> None:
        """Initialize the environment.
        
        Args:
            num_servers: Number of servers in the cluster.
            max_steps: Maximum steps per episode.
            seed: Random seed.
        """
        self.num_servers = num_servers
        self.max_steps = max_steps
        self._sim = Simulator(num_servers=num_servers)
        self._rng = RNG(numpy=np.random.default_rng(seed), torch_seed=seed)
        self._current_step = 0

    def reset(
        self,
        *,
        seed: int | None = None,
        options: Mapping[str, Any] | None = None,
    ) -> tuple[ObservationT, Mapping[str, Any]]:
        """Reset the environment."""
        if seed is not None:
            self._rng = RNG(numpy=np.random.default_rng(seed), torch_seed=seed)
            
        self._current_step = 0
        state = self._sim.reset()
        return self._get_obs(), {"step": self._current_step}

    def step(
        self, action: ActionT
    ) -> tuple[ObservationT, float, bool, bool, Mapping[str, Any]]:
        """Advance the environment by one step."""
        self._current_step += 1
        
        # Translate discrete action (0, 1, 2) to simulator action (-1, 0, 1)
        sim_action = int(action) - 1
        result = self._sim.step(np.array(sim_action))
        
        # 1. Calculate Reward
        # Reward = - (cost + energy + violation penalty)
        reward = -(result.cost.cost_usd + (result.cost.energy_wh * 0.12 / 1000))
        if result.violations > 0:
            reward -= 10.0  # Heavy penalty for SLA violation
            
        # 2. Check termination
        terminated = result.done
        truncated = self._current_step >= self.max_steps
        
        # 3. Constraint Cost (for constrained RL)
        cost = {"sla_violation": float(result.violations)}
        
        info = {
            "step": self._current_step,
            "cost": cost,
            SLAKind.P95_LATENCY: result.sla.get(SLAKind.P95_LATENCY, 0.0),
            SLAKind.AVAILABILITY: result.sla.get(SLAKind.AVAILABILITY, 1.0),
        }
        
        return self._get_obs(), float(reward), terminated, truncated, info

    def _get_obs(self) -> ObservationT:
        """Construct the observation vector."""
        state = self._sim.state
        
        # 1. CPU utilization (normalized 0 to 1)
        cpu_util = state.cpu_utilization.copy()
        
        # 2. Server status (1.0 if active, 0.0 if off)
        status = np.zeros(self.num_servers, dtype=np.float32)
        status[:state.active_servers] = 1.0
        
        # 3. Time feature (normalized)
        time_feat = np.array([self._current_step / self.max_steps], dtype=np.float32)
        
        # Flatten into a single vector
        obs = np.concatenate([cpu_util, status, time_feat])
        return obs.astype(np.float32)

    def action_space_kind(self) -> ActionSpaceKind:
        """Return the kind of action space."""
        return ActionSpaceKind.DISCRETE

    def observation_space_shape(self) -> tuple[int, ...]:
        """Return the observation shape."""
        return (2 * self.num_servers + 1,)

    def rng(self) -> RNG:
        """Return the RNG handle."""
        return self._rng

    @property
    def unwrapped_simulator_id(self) -> str:
        """Return the simulator ID."""
        return "cloud_sim_v1"