"""Environment configuration schemas."""

from __future__ import annotations

from pydantic import Field
from cloudrl.configs.base import BaseConfig


class ObservationConfig(BaseConfig):
    """Config for environment observations."""
    
    include_queue_depth: bool = True
    include_utilization: bool = True
    history_window: int = Field(default=5, ge=1)


class SLAConfig(BaseConfig):
    """SLA targets."""
    
    p95_latency_ms: float = Field(default=200.0, gt=0)
    availability: float = Field(default=0.999, ge=0.0, le=1.0)


class EnvConfig(BaseConfig):
    """Top-level environment configuration."""
    
    name: str
    max_steps: int = Field(default=1000, gt=0)
    observation: ObservationConfig
    sla: SLAConfig