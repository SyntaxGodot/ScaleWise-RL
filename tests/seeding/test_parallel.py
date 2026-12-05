"""Tests for parallel worker seeding."""

import pytest

from cloudrl.seeding.parallel import get_worker_seed


def test_worker_seed() -> None:
    assert get_worker_seed(100, 0) == 100
    assert get_worker_seed(100, 1) == 101
    assert get_worker_seed(100, 5) == 105


def test_invalid_worker_seed() -> None:
    with pytest.raises(ValueError):
        get_worker_seed(-1, 0)
