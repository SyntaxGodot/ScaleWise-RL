# Constrained RL

Cloud autoscaling requires balancing resource cost and energy efficiency against strict Service Level Agreements (SLAs) such as p95 latency and availability.

ScaleWise-RL models this as a **Constrained Markov Decision Process (CMDP)** and uses `LagrangianConstraint` (`cloudrl.constraints.lagrangian`) to dynamically adjust penalty multipliers $\lambda$ based on observed SLA violations:

- When SLA violations exceed the target budget, $\lambda$ increases to penalize unsafe scaling decisions.
- When the agent operates within the SLA budget, $\lambda$ decays toward zero so the policy focuses on cost and energy optimization.
