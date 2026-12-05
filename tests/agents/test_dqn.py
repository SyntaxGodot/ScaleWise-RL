
"""Tests for the DQN Agent."""

import numpy as np
import torch
from cloudrl.agents.dqn import DQNAgent


def test_dqn_act() -> None:
    agent = DQNAgent(obs_dim=11, action_dim=3, seed=42)
    obs = np.zeros(11, dtype=np.float32)
    
    # Test deterministic
    res = agent.act(obs, deterministic=True)
    assert res.action in [0, 1, 2]
    assert "q_values" in res.extras


def test_dqn_update() -> None:
    agent = DQNAgent(obs_dim=11, action_dim=3)
    
    batch = {
        "obs": np.zeros((32, 11), dtype=np.float32),
        "actions": np.zeros(32, dtype=np.int64),
        "rewards": np.ones(32, dtype=np.float32),
        "next_obs": np.zeros((32, 11), dtype=np.float32),
        "dones": np.zeros(32, dtype=np.float32),
    }
    
    stats = agent.update(batch)
    assert stats.value_loss > 0.0


def test_dqn_checkpoint() -> None:
    agent = DQNAgent(obs_dim=11, action_dim=3)
    state = agent.state_dict()
    
    new_agent = DQNAgent(obs_dim=11, action_dim=3)
    new_agent.load_state_dict(state)
    
    obs = np.zeros(11, dtype=np.float32)
    # FIX: Use deterministic=True so it doesn't randomly explore during the test
    assert agent.act(obs, deterministic=True).action == new_agent.act(obs, deterministic=True).action