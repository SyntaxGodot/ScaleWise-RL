"""Proximal Policy Optimization (PPO) Agent."""

from __future__ import annotations

from typing import Any, Mapping

import numpy as np
import numpy.typing as npt
import torch
import torch.nn as nn
import torch.optim as optim
from torch.distributions import Categorical

from cloudrl.interfaces.agent import AgentABC, ActResult, UpdateStats
from cloudrl.interfaces.types import AgentId


class ActorCritic(nn.Module):
    """Actor-Critic network for PPO."""
    
    def __init__(self, obs_dim: int, action_dim: int, hidden_dim: int = 64) -> None:
        super().__init__()
        self.shared = nn.Sequential(
            nn.Linear(obs_dim, hidden_dim),
            nn.Tanh()
        )
        self.actor = nn.Linear(hidden_dim, action_dim)
        self.critic = nn.Linear(hidden_dim, 1)

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        x = self.shared(x)
        # Return action logits and state value
        return self.actor(x), self.critic(x)


class PPOAgent(AgentABC):
    """Standard PPO Agent with Clipped Surrogate Objective."""

    def __init__(
        self,
        obs_dim: int,
        action_dim: int,
        lr: float = 3e-4,
        gamma: float = 0.99,
        clip_ratio: float = 0.2,
        seed: int = 42
    ) -> None:
        """Initialize the PPO agent."""
        self._id = AgentId(f"ppo_{seed}")
        self.obs_dim = obs_dim
        self.action_dim = action_dim
        self.gamma = gamma
        self.clip_ratio = clip_ratio
        self._seed = seed

        self.net = ActorCritic(obs_dim, action_dim)
        self.optimizer = optim.Adam(self.net.parameters(), lr=lr)
        
        self.device = torch.device("cpu")

    @property
    def agent_id(self) -> AgentId:
        return self._id

    @property
    def rng_seed(self) -> int:
        return self._seed

    def act(self, observation: npt.NDArray[np.float32], *, deterministic: bool = False) -> ActResult:
        """Select an action using the current policy."""
        with torch.no_grad():
            obs_tensor = torch.as_tensor(observation, dtype=torch.float32, device=self.device).unsqueeze(0)
            logits, value = self.net(obs_tensor)
            dist = Categorical(logits=logits)
            
            if deterministic:
                action = int(logits.argmax(dim=1).item())
                log_prob = float(dist.log_prob(torch.tensor(action)).item())  # type: ignore[no-untyped-call]  # type: ignore[no-untyped-call]
            else:
                action_tensor = dist.sample()  # type: ignore[no-untyped-call]  # type: ignore[no-untyped-call]
                action = int(action_tensor.item())
                log_prob = float(dist.log_prob(action_tensor).item())  # type: ignore[no-untyped-call]  # type: ignore[no-untyped-call]

        return ActResult(
            action=action,
            log_prob=log_prob,
            value=float(value.item())
        )

    def update(self, batch: Mapping[str, npt.NDArray[np.generic]]) -> UpdateStats:
        """Perform one PPO update on a batch of on-policy data."""
        obs = torch.as_tensor(batch["obs"], dtype=torch.float32, device=self.device)
        actions = torch.as_tensor(batch["actions"], dtype=torch.long, device=self.device)
        old_log_probs = torch.as_tensor(batch["log_probs"], dtype=torch.float32, device=self.device)
        returns = torch.as_tensor(batch["returns"], dtype=torch.float32, device=self.device)
        
        # Forward pass
        logits, values = self.net(obs)
        values = values.squeeze(-1)
        dist = Categorical(logits=logits)
        new_log_probs = dist.log_prob(actions)  # type: ignore[no-untyped-call]  # type: ignore[no-untyped-call]
        entropy = dist.entropy().mean()  # type: ignore[no-untyped-call]  # type: ignore[no-untyped-call]

        # Ratio (pi_theta / pi_theta_old)
        ratio = torch.exp(new_log_probs - old_log_probs)

        # Actor loss (clipped surrogate)
        surr1 = ratio * returns # Note: returns here acts as advantage
        surr2 = torch.clamp(ratio, 1.0 - self.clip_ratio, 1.0 + self.clip_ratio) * returns
        actor_loss = -torch.min(surr1, surr2).mean()

        # Critic loss
        critic_loss = nn.MSELoss()(values, returns)

        # Total loss
        loss = actor_loss + 0.5 * critic_loss - 0.01 * entropy

        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

        return UpdateStats(
            policy_loss=float(actor_loss.item()),
            value_loss=float(critic_loss.item()),
            entropy=float(entropy.item())
        )

    def state_dict(self) -> Mapping[str, Any]:
        return {
            "net": self.net.state_dict(),
            "optimizer": self.optimizer.state_dict()
        }

    def load_state_dict(self, state: Mapping[str, Any]) -> None:
        self.net.load_state_dict(state["net"])
        self.optimizer.load_state_dict(state["optimizer"])

    def to(self, device: torch.device | str) -> AgentABC:
        self.device = torch.device(device)
        self.net.to(self.device)
        return self

    def train(self) -> None:
        self.net.train()

    def eval(self) -> None:
        self.net.eval()