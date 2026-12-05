"""Tests for serving errors."""

from cloudrl.errors.base import ErrorCode
from cloudrl.errors.serving import InferenceError, ModelNotFoundError


def test_inference_error() -> None:
    err = InferenceError("Backend crashed")
    assert err.code == ErrorCode.INFERENCE


def test_model_not_found() -> None:
    err = ModelNotFoundError("Version v42 missing")
    assert err.code == ErrorCode.MODEL_NOT_FOUND
    assert isinstance(err, InferenceError)
