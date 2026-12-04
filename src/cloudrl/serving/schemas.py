"""Pydantic schemas for API requests and responses."""

from __future__ import annotations

from typing import Any, Mapping

from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    """Request body for inference."""
    
    observation: list[float] = Field(
        ..., 
        description="Flattened observation vector (float32).",
        min_length=1
    )
    deterministic: bool = Field(
        default=True, 
        description="If true, select the most likely action."
    )


class PredictResponse(BaseModel):
    """Response body for inference."""
    
    action: int = Field(..., description="The selected discrete action.")
    log_prob: float | None = Field(default=None)
    value: float | None = Field(default=None)
    latency_ms: float = Field(..., description="Server-side inference latency.")
    model_version: str = Field(..., description="Version of the loaded model.")