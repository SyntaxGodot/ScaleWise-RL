"""Tests for retryable errors."""

from cloudrl.errors.base import ErrorCode
from cloudrl.errors.retry import RetryableError


def test_retryable_error() -> None:
    err = RetryableError("Rate limited", retry_after_seconds=5.0)
    assert err.code == ErrorCode.RETRYABLE
    assert err.retry_after_seconds == 5.0
