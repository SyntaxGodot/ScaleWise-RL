"""Standard reactive threshold autoscaler."""

from __future__ import annotations

from typing import Any, Mapping

import numpy as np
import numpy.typing as npt

from cloudrl.interfaces.baseline import BaselinePolicyABC
from cloudrl.interfaces.environment import ObservationT


class ThresholdAutoscaler(BaselinePolicyABC):
    """A simple reactive autoscaler.
    
    Rule: If average CPU utilization > upper_threshold, scale up.
          If average CPU utilization < lower_threshold, scale down.
          Otherwise, do nothing.
    """

    def __init__(self, upper_threshold: float = 0.8, lower_threshold: float = 0.3) -> None:
        """Initialize the autoscaler."""
        self.upper_threshold = upper_threshold
        self.lower_threshold = lower_threshold

    @property
    def name(self) -> str:
        return "ThresholdAutoscaler"

    def reset(self) -> None:
        """No internal state to reset."""
        pass

    def act(self, observation: ObservationT) -> int:
        """Select an action based on current utilization.
        
        Args:
            observation: The observation vector (CPU util, status, time).
            
        Returns:
            Action (0 = scale down, 1 = no-op, 2 = scale up)
        """
        # Assuming the first half of the observation is CPU utilization
        # (This matches the logic in cloudrl.envs.base.CloudEnv)
        obs_dim = len(observation)
        num_servers = (obs_dim - 1) // 2
        
        cpu_utils = observation[:num_servers]
        active_status = observation[num_servers:num_servers * 2]
        
        # Only consider servers that are actually active
        active_cpu = cpu_utils[active_status == 1.0]
        
        if len(active_cpu) == 0:
            return 2  # Scale up if everything is off
            
        avg_cpu = float(np.mean(active_cpu))
        
        if avg_cpu > self.upper_threshold:
            return 2  # Scale up
        elif avg_cpu < self.lower_threshold:
            return 0  # Scale down
        else:
            return 1  # No-op

    def config(self) -> Mapping[str, Any]:
        return {
            "upper_threshold": self.upper_threshold,
            "lower_threshold": self.lower_threshold
        }