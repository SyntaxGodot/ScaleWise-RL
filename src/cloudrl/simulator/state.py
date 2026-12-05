"""State definitions for the simulator."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import numpy.typing as npt

from cloudrl.interfaces.simulator import ClusterState as IClusterState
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

    def to_interface(self) -> IClusterState:
        """Convert internal state to the interface contract."""
        active_nodes: npt.NDArray[np.bool_] = np.zeros(self.num_servers, dtype=np.bool_)
        active_nodes[: self.active_servers] = True
        return IClusterState(
            time=self.time,
            utilization=np.stack(
                [self.cpu_utilization, self.mem_utilization, np.zeros_like(self.cpu_utilization)],
                axis=1,
            ),
            queue_depth=np.zeros(self.num_servers, dtype=np.int32),
            throughput_rps=np.zeros(self.num_servers, dtype=np.float32),
            p95_latency_ms=0.0,
            availability=1.0,
            active_nodes=active_nodes,
            price=__import__("cloudrl.interfaces.types", fromlist=["MoneyPower"]).MoneyPower(
                cost_usd=0.0, energy_wh=0.0
            ),
        )
