# `cloudrl.seeding`

**Layer:** Platform (Phase 1). **Depends on:** `numpy`, `torch`.

This module guarantees **reproducibility** across the entire CloudRL stack.

## Why this exists

In RL, if a training run fails on step 10,000, you must be able to reproduce it exactly. The naive approach is `torch.manual_seed(42)` at the start of the script. However, as soon as you use parallel environments (`VectorEnv`), multiple workers, or `DataLoader`, the global seed becomes non-deterministic because different processes pull from the global RNG at different times.

## The Solution

1. **`SeedManager`**: Generates independent, deterministic child seeds for every component based on its *name*.
2. **`RNGState`**: Captures and restores the exact RNG state inside checkpoints.

```python
from cloudrl.seeding import SeedManager, RNGState

# 1. Initialize
sm = SeedManager(base_seed=42)

# 2. Spawn isolated seeds
env = make_env(seed=sm.get_seed("env_0"))
agent = make_agent(seed=sm.get_seed("agent"))

# 3. Checkpoint
state = RNGState.capture()

# 4. Resume
RNGState.restore(state)