"""Utilities for seeding NumPy."""

from __future__ import annotations

import numpy as np


def set_numpy_seed(seed: int) -> None:
    """Set the global NumPy random seed.

    Args:
        seed: The integer seed.
    """
    if seed < 0:
        raise ValueError("seed must be non-negative")
    np.random.seed(seed)
