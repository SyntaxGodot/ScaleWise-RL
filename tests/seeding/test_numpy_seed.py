"""Tests for NumPy seeding."""

import numpy as np
import pytest

from cloudrl.seeding.numpy_seed import set_numpy_seed


def test_numpy_seed() -> None:
    set_numpy_seed(10)
    val1 = np.random.rand()
    
    set_numpy_seed(10)
    val2 = np.random.rand()
    
    assert val1 == val2


def test_negative_seed() -> None:
    with pytest.raises(ValueError):
        set_numpy_seed(-1)