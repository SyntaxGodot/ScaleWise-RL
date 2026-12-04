"""Base configuration model."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class BaseConfig(BaseModel):
    """Base Pydantic model for all CloudRL configs.
    
    Enforces strict validation: no extra fields are allowed (typos in YAML
    will immediately raise an error instead of being silently ignored).
    """
    
    model_config = ConfigDict(
        extra="forbid",
        frozen=True,
        strict=True,
    )