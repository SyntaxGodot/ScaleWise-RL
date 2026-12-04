# `cloudrl.training`

**Layer:** Application (Phase 3). **Depends on:** `numpy`, `torch`.

This module connects the environments and agents to facilitate learning.

## Features

- **ReplayBuffer**: Efficient memory storage for off-policy algorithms (DQN).
- **Trainer**: A generic training loop that handles interactions, updates, and logging.

## Usage

```python
from cloudrl.envs import make_env
from cloudrl.agents import DQNAgent
from cloudrl.training import Trainer

env = make_env("SmallCluster-v0")
agent = DQNAgent(obs_dim=11, action_dim=3)

trainer = Trainer(env, agent, total_steps=1000)
result = trainer.run()
print(f"Trained for {result.total_steps} steps")