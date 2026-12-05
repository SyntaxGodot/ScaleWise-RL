"""Deep Q-Network (DQN) Agent."""

from __future__ import annotations

import copy
import random
from collections.abc import Mapping
from typing import Any

import numpy as np
import numpy.typing as npt
import torch
import torch.nn as nn
import torch.optim as optim

from cloudrl.interfaces.agent import ActResult, AgentABC, UpdateStats
from cloudrl.interfaces.types import AgentId


class QNetwork(nn.Module):
    """Simple MLP for Q-value estimation."""

    def __init__(self, obs_dim: int, action_dim: int, hidden_dim: int = 64) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(obs_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, action_dim),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)  # type: ignore[no-any-return]  # type: ignore[no-any-return]


class DQNAgent(AgentABC):
    """Standard DQN Agent with Experience Replay and Target Network."""

    def __init__(
        self,
        obs_dim: int,
        action_dim: int,
        lr: float = 1e-3,
        gamma: float = 0.99,
        epsilon: float = 0.1,
        target_update_freq: int = 100,
        seed: int = 42,
    ) -> None:
        """Initialize the DQN agent."""
        self._id = AgentId(f"dqn_{seed}")
        self.obs_dim = obs_dim
        self.action_dim = action_dim
        self.gamma = gamma
        self.epsilon = epsilon
        self.target_update_freq = target_update_freq
        self._seed = seed

        # Networks
        self.q_net = QNetwork(obs_dim, action_dim)
        self.target_net = copy.deepcopy(self.q_net)
        self.target_net.eval()

        self.optimizer = optim.Adam(self.q_net.parameters(), lr=lr)
        self.loss_fn = nn.MSELoss()

        self.update_count = 0
        self.device = torch.device("cpu")

    @property
    def agent_id(self) -> AgentId:
        return self._id

    @property
    def rng_seed(self) -> int:
        return self._seed

    def act(
        self, observation: npt.NDArray[np.float32], *, deterministic: bool = False
    ) -> ActResult:
        """Select an action using epsilon-greedy exploration."""
        if not deterministic and random.random() < self.epsilon:
            action = random.randint(0, self.action_dim - 1)
            return ActResult(action=action, extras={"explored": True})

        with torch.no_grad():
            obs_tensor = torch.as_tensor(
                observation, dtype=torch.float32, device=self.device
            ).unsqueeze(0)
            q_values = self.q_net(obs_tensor)
            action = int(q_values.argmax(dim=1).item())

        return ActResult(action=action, extras={"q_values": q_values.tolist()})

    def update(self, batch: Mapping[str, npt.NDArray[np.generic]]) -> UpdateStats:
        """Perform one gradient update on a batch."""
        # Parse batch
        obs = torch.as_tensor(batch["obs"], dtype=torch.float32, device=self.device)
        actions = torch.as_tensor(batch["actions"], dtype=torch.long, device=self.device).unsqueeze(
            1
        )
        rewards = torch.as_tensor(
            batch["rewards"], dtype=torch.float32, device=self.device
        ).unsqueeze(1)
        next_obs = torch.as_tensor(batch["next_obs"], dtype=torch.float32, device=self.device)
        dones = torch.as_tensor(batch["dones"], dtype=torch.float32, device=self.device).unsqueeze(
            1
        )

        # Compute Q(s, a)
        current_q = self.q_net(obs).gather(1, actions)

        # Compute max Q_target(s', a')
        with torch.no_grad():
            max_next_q = self.target_net(next_obs).max(1, keepdim=True)[0]
            target_q = rewards + (self.gamma * max_next_q * (1 - dones))

        loss = self.loss_fn(current_q, target_q)

        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

        # Update target network
        self.update_count += 1
        if self.update_count % self.target_update_freq == 0:
            self.target_net.load_state_dict(self.q_net.state_dict())

        return UpdateStats(policy_loss=0.0, value_loss=float(loss.item()), entropy=0.0)

    def state_dict(self) -> Mapping[str, Any]:
        """Return checkpoint state."""
        return {
            "q_net": self.q_net.state_dict(),
            "target_net": self.target_net.state_dict(),
            "optimizer": self.optimizer.state_dict(),
            "update_count": self.update_count,
        }

    def load_state_dict(self, state: Mapping[str, Any]) -> None:
        """Restore checkpoint state."""
        self.q_net.load_state_dict(state["q_net"])
        self.target_net.load_state_dict(state["target_net"])
        self.optimizer.load_state_dict(state["optimizer"])
        self.update_count = state.get("update_count", 0)

    def to(self, device: torch.device | str) -> AgentABC:
        """Move agent to device."""
        self.device = torch.device(device)
        self.q_net.to(self.device)
        self.target_net.to(self.device)
        return self

    def train(self) -> None:
        self.q_net.train()

    def eval(self) -> None:
        self.q_net.eval()
