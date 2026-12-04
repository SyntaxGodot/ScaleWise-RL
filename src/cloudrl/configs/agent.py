"""Agent configuration schemas."""

from __future__ import annotations

from enum import Enum
from pydantic import Field
from cloudrl.configs.base import BaseConfig


class AgentType(str, Enum):
    DQN = "dqn"
    PPO = "ppo"
    SAC = "sac"
    MAPPO = "mappo"


class NetworkConfig(BaseConfig):
    """Neural network architecture."""
    
    hidden_sizes: list[int] = Field(default=[64, 64])
    activation: str = "relu"


class AgentConfig(BaseConfig):
    """Top-level agent configuration."""
    
    type: AgentType
    learning_rate: float = Field(default=3e-4, gt=0)
    gamma: float = Field(default=0.99, ge=0.0, le=1.0)
    batch_size: int = Field(default=64, gt=0)
    network: NetworkConfig