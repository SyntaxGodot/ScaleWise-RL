# `cloudrl.constraints`

**Layer:** Domain (Phase 3). **Depends on:** `numpy`.

This module implements constrained RL safety mechanisms.

## Lagrangian Constraint

The `LagrangianConstraint` adapts the reward function at runtime. 
If the agent violates the SLA too often, the penalty (lambda) grows, forcing the agent to prioritize safety. If the agent behaves, the penalty shrinks, allowing it to optimize for cost again.