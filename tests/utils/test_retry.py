"""Tests for retry decorator."""

import pytest
from cloudrl.utils.retry import retry


def test_retry_success() -> None:
    attempts = 0
    
    @retry(max_attempts=3, delay=0.01)
    def flaky_func() -> str:
        nonlocal attempts
        attempts += 1
        if attempts < 2:
            raise ValueError("Transient error")
        return "success"
        
    result = flaky_func()
    assert result == "success"
    assert attempts == 2


def test_retry_failure() -> None:
    @retry(max_attempts=2, delay=0.01)
    def broken_func() -> None:
        raise ValueError("Always fails")
        
    with pytest.raises(ValueError):
        broken_func()