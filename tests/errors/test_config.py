"""Tests for config errors."""

from cloudrl.errors.base import ErrorCode
from cloudrl.errors.config import ConfigError, ValidationError


def test_config_error() -> None:
    err = ConfigError("Bad yaml")
    assert err.code == ErrorCode.CONFIG
    assert isinstance(err, ConfigError)


def test_validation_error() -> None:
    err = ValidationError("Missing field")
    assert err.code == ErrorCode.VALIDATION
    # Should inherit from ConfigError
    assert isinstance(err, ConfigError)
