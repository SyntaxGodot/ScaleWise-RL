"""Discrete-time simulation engine."""

from __future__ import annotations

import numpy as np
import numpy.typing as npt

from cloudrl.interfaces.simulator import ClusterState as IClusterState
from cloudrl.interfaces.simulator import SimulatorABC, SimulatorStepResult
from cloudrl.interfaces.types import MoneyPower, SLAKind, SLABudget, SimTime
from cloudrl.simulator.state import ClusterState
from cloudrl.simulator.power import calculate_power


class Simulator(SimulatorABC):
    """A simple discrete-time simulator for cloud autoscaling."""

    def __init__(self, num_servers: int = 10, budget: SLABudget | None = None) -> None:
        """Initialize the simulator."""
        self.num_servers = num_servers
        self.budget = budget or SLABudget()
        self.state = ClusterState.initial(num_servers)
        self._action_spec = {"kind": "discrete", "shape": ()} # Simple scalar action for now

    def reset(self) -> IClusterState:
        """Reset the simulator to time 0."""
        self.state = ClusterState.initial(self.num_servers)
        return self.state.to_interface()

    def step(self, action: npt.NDArray[np.generic]) -> SimulatorStepResult:
        """Advance the simulation by one step.
        
        Action space for this simple version: 
        -1 = scale down, 0 = no-op, 1 = scale up.
        """
        # Handle scalar action
        act = int(action) if isinstance(action, np.ndarray) else int(action)
        
        # 1. Update active servers based on action
        if act > 0:
            self.state.active_servers = min(self.num_servers, self.state.active_servers + 1)
        elif act < 0:
            self.state.active_servers = max(1, self.state.active_servers - 1)
            
        # 2. Simulate traffic and utilization (stochastic)
        # For now, just generate a random utilization per active server
        new_util = np.random.uniform(0.2, 0.9, size=self.num_servers).astype(np.float32)
        new_util[self.state.active_servers:] = 0.0 # Inactive servers have 0 util
        self.state.cpu_utilization = new_util
        
        # 3. Calculate cost and power
        total_power = 0.0
        for i in range(self.num_servers):
            if i < self.state.active_servers:
                total_power += calculate_power(float(self.state.cpu_utilization[i]))
            else:
                total_power += 0.0 # Off servers draw no power
                
        # Energy = Power * time (assume 1 hour steps = 1 hour)
        energy_wh = total_power * 1.0
        
        # Cost = Energy * price + server cost
        server_cost = self.state.active_servers * 0.10 # $0.10 per active server per hour
        energy_cost = (energy_wh / 1000.0) * 0.12 # $0.12 per kWh
        total_cost = server_cost + energy_cost
        
        # 4. SLA violations (dummy calculation)
        p95_latency = float(np.max(self.state.cpu_utilization) * 300.0)
        availability = 1.0 if self.state.active_servers > 0 else 0.0
        
        violations = 1 if p95_latency > self.budget.p95_latency_ms else 0
        
        # 5. Advance time
        self.state.time = SimTime(self.state.time + 3600.0) # 1 hour step
        
        return SimulatorStepResult(
            state=self.state.to_interface(),
            cost=MoneyPower(cost_usd=total_cost, energy_wh=energy_wh),
            sla={SLAKind.P95_LATENCY: p95_latency, SLAKind.AVAILABILITY: availability},
            violations=violations,
            done=self.state.time >= 86400.0, # End after 24 hours
            info={}
        )

    def action_spec(self) -> dict[str, object]:
        return self._action_spec

    def observation_spec(self) -> dict[str, object]:
        return {"shape": (self.num_servers * 2 + 1,)}

    def to_interface(self) -> IClusterState:  # noqa: D401
        """Adapter stub; state conversion lives in state.py."""
        raise NotImplementedError

    def to_interface(self) -> IClusterState:  # noqa: D401
        """Adapter stub; state conversion lives in state.py."""
        raise NotImplementedError

    @property
    def horizon(self) -> int:
        return 24