"""Tests for the Replay Buffer."""

import numpy as np
import pytest
from cloudrl.training.buffer import ReplayBuffer


def test_buffer_add_and_sample() -> None:
    buf = ReplayBuffer(capacity=10, obs_dim=4)
    
    obs = np.zeros(4, dtype=np.float32)
    buf.add(obs, action=1, reward=1.0, next_obs=obs, done=False)
    
    assert len(buf) == 1
    
    batch = buf.sample(1)
    assert batch["obs"].shape == (1, 4)
    assert batch["actions"][0] == 1
    assert batch["rewards"][0] == 1.0


def test_buffer_overflow() -> None:
    buf = ReplayBuffer(capacity=2, obs_dim=4)
    obs = np.zeros(4, dtype=np.float32)
    
    buf.add(obs, 0, 0.0, obs, False)
    buf.add(obs, 0, 0.0, obs, False)
    buf.add(obs, 0, 0.0, obs, False) # Should overwrite index 0
    
    assert len(buf) == 2


def test_buffer_sample_empty() -> None:
    buf = ReplayBuffer(capacity=10, obs_dim=4)
    with pytest.raises(ValueError):
        buf.sample(1)