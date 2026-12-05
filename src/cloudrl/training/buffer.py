"""Experience Replay Buffer for off-policy agents."""

from __future__ import annotations

from collections.abc import Mapping

import numpy as np
import numpy.typing as npt


class ReplayBuffer:
    """A fixed-size buffer to store and sample transitions for DQN/SAC."""

    def __init__(self, capacity: int, obs_dim: int, seed: int = 42) -> None:
        """Initialize the buffer.

        Args:
            capacity: Maximum number of transitions to store.
            obs_dim: Dimension of the observation space.
            seed: Random seed.
        """
        self.capacity = capacity
        self.obs_dim = obs_dim
        self.ptr = 0
        self.size = 0

        # Pre-allocate memory for efficiency
        self.obs: npt.NDArray[np.float32] = np.zeros((capacity, obs_dim), dtype=np.float32)
        self.actions: npt.NDArray[np.int64] = np.zeros(capacity, dtype=np.int64)
        self.rewards: npt.NDArray[np.float32] = np.zeros(capacity, dtype=np.float32)
        self.next_obs: npt.NDArray[np.float32] = np.zeros((capacity, obs_dim), dtype=np.float32)
        self.dones: npt.NDArray[np.float32] = np.zeros(capacity, dtype=np.float32)

        self._rng = np.random.default_rng(seed)

    def add(
        self,
        obs: npt.NDArray[np.float32],
        action: int,
        reward: float,
        next_obs: npt.NDArray[np.float32],
        done: bool,
    ) -> None:
        """Store a single transition."""
        self.obs[self.ptr] = obs
        self.actions[self.ptr] = action
        self.rewards[self.ptr] = reward
        self.next_obs[self.ptr] = next_obs
        self.dones[self.ptr] = float(done)

        self.ptr = (self.ptr + 1) % self.capacity
        self.size = min(self.size + 1, self.capacity)

    def sample(self, batch_size: int) -> Mapping[str, npt.NDArray[np.generic]]:
        """Sample a random batch of transitions."""
        if self.size < batch_size:
            raise ValueError(f"Not enough samples in buffer ({self.size} < {batch_size})")

        indices = self._rng.choice(self.size, size=batch_size, replace=False)

        return {
            "obs": self.obs[indices],
            "actions": self.actions[indices],
            "rewards": self.rewards[indices],
            "next_obs": self.next_obs[indices],
            "dones": self.dones[indices],
        }

    def __len__(self) -> int:
        return self.size
