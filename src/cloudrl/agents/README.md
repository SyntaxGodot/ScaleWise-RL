# `cloudrl.agents`

**Layer:** Domain (Phase 3). **Depends on:** `torch`, `numpy`, `cloudrl.interfaces`.

This module contains the Reinforcement Learning algorithms.

## Implemented Agents

1. **DQNAgent (Deep Q-Network)**: 
   - Best for discrete action spaces (e.g., scale up/down/no-op).
   - Uses Experience Replay and a Target Network.
   
2. **PPOAgent (Proximal Policy Optimization)**:
   - Works for both discrete and continuous actions.
   - Uses an Actor-Critic architecture with clipped surrogate objectives.

## Usage

```python
from cloudrl.agents import DQNAgent

agent = DQNAgent(obs_dim=11, action_dim=3)
obs = np.zeros(11, dtype=np.float32)

# Act
result = agent.act(obs)
print(f"Action: {result.action}")

# Update (assuming you have a batch from a buffer)
# stats = agent.update(batch)