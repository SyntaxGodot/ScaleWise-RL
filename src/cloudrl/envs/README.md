# `cloudrl.envs`

**Layer:** Application (Phase 2). **Depends on:** `gymnasium`, `numpy`, `cloudrl.simulator`.

This module wraps the discrete-time simulator into a standard Gymnasium environment.

## Features

- **Discrete Action Space**: `0` (scale down), `1` (no-op), `2` (scale up).
- **Observation Space**: CPU utilization, server status, and time step.
- **Constraint Tracking**: Emits `info["cost"]` for Lagrangian RL agents.

## Usage

```python
from cloudrl.envs import make_env

env = make_env("SmallCluster-v0")
obs, info = env.reset()

action = 2  # Scale up
obs, reward, terminated, truncated, info = env.step(action)
print(f"Cost: {info['cost']}, Reward: {reward}")