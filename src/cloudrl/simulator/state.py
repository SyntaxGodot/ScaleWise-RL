"""State definitions for the simulator."""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np
import numpy.typing as npt

from cloudrl.interfaces.types import SimTime


@dataclass
class ClusterState:
    """Internal mutable state of the cluster."""
    
    time: SimTime
    num_servers: int
    active_servers: int
    cpu_utilization: npt.NDArray[np.float32]
    mem_utilization: npt.NDArray[np.float32]
    
    @classmethod
    def initial(cls, num_servers: int) -> ClusterState:
        """Create the initial state."""
        return cls(
            time=SimTime(0.0),
            num_servers=num_servers,
            active_servers=1,
            cpu_utilization=np.zeros(num_servers, dtype=np.float32),
            mem_utilization=np.zeros(num_servers, dtype=np.float32),
        )