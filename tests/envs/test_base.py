"""Tests for the CloudEnv."""

import numpy as np
from cloudrl.envs.base import CloudEnv


def test_env_lifecycle() -> None:
    env = CloudEnv(num_servers=5, max_steps=10)
    obs, info = env.reset()
    
    assert obs.shape == (11,)  # 5 util + 5 status + 1 time
    assert obs.dtype == np.float32
    assert info["step"] == 0
    
    # Take a step (Scale up)
    obs, reward, term, trunc, info = env.step(2)
    assert reward <= 0  # Reward is negative cost
    assert "cost" in info
    assert not term
    assert not trunc


def test_env_horizon() -> None:
    env = CloudEnv(max_steps=5)
    env.reset()
    
    done = False
    steps = 0
    while not done:
        _, _, term, trunc, _ = env.step(1)
        done = term or trunc
        steps += 1
        
    assert steps == 5