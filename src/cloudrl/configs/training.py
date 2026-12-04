"""Training loop configuration schemas."""

from __future__ import annotations

from pydantic import Field
from cloudrl.configs.base import BaseConfig


class TrainingConfig(BaseConfig):
    """Configuration for a training run."""
    
    total_steps: int = Field(default=100_000, gt=0)
    eval_interval: int = Field(default=1000, gt=0)
    checkpoint_interval: int = Field(default=5000, gt=0)
    seed: int = Field(default=42, ge=0)
    experiment_name: str = "default_experiment"