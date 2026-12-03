"""Configuration models for the logging subsystem."""

from __future__ import annotations

from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field


class LogLevel(str, Enum):
    """Standard logging levels."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogFormat(str, Enum):
    """Output format styles."""

    JSON = "json"
    CONSOLE = "console"


class LoggingConfig(BaseModel):
    """Configuration for the CloudRL logging subsystem.

    Attributes:
        level: Minimum log level to emit.
        format: Output format (JSON for production, console for dev).
        include_timestamp: Whether to include ISO-8601 timestamps.
        redact_secrets: Whether to run filters that strip secrets/PII.
        sample_rate: Fraction of DEBUG/INFO logs to emit (1.0 = all).
        service_name: Name of the service emitting logs (for aggregation).
    """

    level: LogLevel = Field(default=LogLevel.INFO, description="Minimum log level")
    format: LogFormat = Field(default=LogFormat.JSON, description="Output format")
    include_timestamp: bool = Field(default=True, description="Include timestamps")
    redact_secrets: bool = Field(default=True, description="Redact secrets/PII")
    sample_rate: float = Field(default=1.0, ge=0.0, le=1.0, description="Log sampling rate")
    service_name: str = Field(default="cloudrl", description="Service identifier")

    model_config = {"extra": "forbid"}