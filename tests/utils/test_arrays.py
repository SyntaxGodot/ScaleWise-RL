"""Tests for array utilities."""

import numpy as np
import pytest

from cloudrl.utils.arrays import to_float32, ensure_shape


def test_to_float32() -> None:
    arr = to_float32([1, 2, 3])
    assert arr.dtype == np.float32
    assert arr.shape == (3,)


def test_ensure_shape() -> None:
    arr = np.zeros((2, 3))
    ensure_shape(arr, (2, 3))  # Should not raise

    with pytest.raises(ValueError):
        ensure_shape(arr, (3, 2))