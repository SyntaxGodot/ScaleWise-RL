from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import numpy.typing as npt


@dataclass(frozen=True, slots=True)
class PredictRequest:
    """A single inference request.

    Attributes:
        observation: Flattened float32 observation vector.
        deterministic: If ``True``, return the mean/mode action.
        request_id: Client-supplied correlation ID (logged, not interpreted).
        model_version: Optional pinned model version; ``None`` = production.
    """

    observation: npt.NDArray[np.float32]
    deterministic: bool = True
    request_id: str = ""
    model_version: str | None = None

    def __post_init__(self) -> None:
        if self.observation.ndim != 1:
            raise ValueError("observation must be 1-D")
        if self.observation.dtype != np.float32:
            raise ValueError("observation must be float32")


@dataclass(frozen=True, slots=True)
class PredictResponse:
    """A single inference response.

    Attributes:
        action: The action as a Python-native value (list for arrays).
        log_prob: Optional log-probability.
        value: Optional value estimate.
        latency_ms: Server-side inference latency.
        model_version: Version that served the request.
        extras: Backend-specific extras (e.g. ``"lagrange"``).
    """

    action: Any
    log_prob: float | None
    value: float | None
    latency_ms: float
    model_version: str
    extras: Mapping[str, Any] = field(default_factory=dict)


class InferenceServiceABC(ABC):
    """A versioned, hot-swappable inference service."""

    @abstractmethod
    def load(self, model_version: str) -> None:
        """Load a specific model version into the serving process."""

    @abstractmethod
    def predict(self, request: PredictRequest) -> PredictResponse:
        """Run a single inference."""

    @abstractmethod
    def predict_batch(self, requests: Sequence[PredictRequest]) -> Sequence[PredictResponse]:
        """Run a batch inference (may be vectorised)."""

    @property
    @abstractmethod
    def active_version(self) -> str:
        """The version currently serving production traffic."""

    @abstractmethod
    def health(self) -> Mapping[str, Any]:
        """Return a JSON-serialisable health payload."""

    def shutdown(self) -> None:  # noqa: B027
        """Release GPU/CPU resources. Default is a no-op."""
