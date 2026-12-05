"""Tests for cloudrl.interfaces.serving."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

import numpy as np
import pytest

from cloudrl.interfaces.serving import (
    InferenceServiceABC,
    PredictRequest,
    PredictResponse,
)


def test_predict_request_valid() -> None:
    r = PredictRequest(observation=np.zeros(4, dtype=np.float32))
    assert r.deterministic is True


def test_predict_request_rejects_2d() -> None:
    with pytest.raises(ValueError):
        PredictRequest(observation=np.zeros((2, 2), dtype=np.float32))


def test_predict_request_rejects_non_float32() -> None:
    with pytest.raises(ValueError):
        PredictRequest(observation=np.zeros(4, dtype=np.float64))


def test_predict_response_valid() -> None:
    r = PredictResponse(
        action=[0, 1],
        log_prob=None,
        value=0.5,
        latency_ms=1.2,
        model_version="v1",
    )
    assert r.model_version == "v1"


class _Svc(InferenceServiceABC):
    def __init__(self) -> None:
        self._v = "v0"

    def load(self, model_version: str) -> None:
        self._v = model_version

    def predict(self, request: PredictRequest) -> PredictResponse:
        return PredictResponse(
            action=0,
            log_prob=None,
            value=None,
            latency_ms=0.1,
            model_version=self._v,
        )

    def predict_batch(self, requests: Sequence[PredictRequest]) -> Sequence[PredictResponse]:
        return [self.predict(r) for r in requests]

    @property
    def active_version(self) -> str:
        return self._v

    def health(self) -> Mapping[str, Any]:
        return {"status": "ok", "version": self._v}


def test_inference_service() -> None:
    s = _Svc()
    assert s.active_version == "v0"
    s.load("v2")
    assert s.active_version == "v2"
    req = PredictRequest(observation=np.zeros(4, dtype=np.float32))
    resp = s.predict(req)
    assert resp.model_version == "v2"
    batch = s.predict_batch([req, req])
    assert len(batch) == 2
    assert s.health()["status"] == "ok"
    s.shutdown()


def test_abstract_cannot_instantiate() -> None:
    with pytest.raises(TypeError):
        InferenceServiceABC()  # type: ignore[abstract]
