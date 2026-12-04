"""Tests for the PPO Agent."""

import numpy as np
from cloudrl.agents.ppo import PPOAgent


def test_ppo_act() -> None:
    agent = PPOAgent(obs_dim=11, action_dim=3)
    obs = np.zeros(11, dtype=np.float32)
    
    res = agent.act(obs)
    assert res.action in [0, 1, 2]
    assert res.log_prob is not None
    assert res.value is not None


def test_ppo_update() -> None:
    agent = PPOAgent(obs_dim=11, action_dim=3)
    
    batch = {
        "obs": np.zeros((32, 11), dtype=np.float32),
        "actions": np.zeros(32, dtype=np.int64),
        "log_probs": np.zeros(32, dtype=np.float32),
        "returns": np.ones(32, dtype=np.float32),
    }
    
    stats = agent.update(batch)
    assert stats.policy_loss != 0.0
    assert stats.value_loss > 0.0