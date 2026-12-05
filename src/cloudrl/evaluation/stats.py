"""Statistical testing for RL evaluation."""

from __future__ import annotations

from typing import Sequence

import numpy as np


def bootstrap_ci(
    data: Sequence[float], 
    n_resamples: int = 10000, 
    confidence_level: float = 0.95,
    seed: int = 42
) -> tuple[float, float]:
    """Calculate the bootstrap confidence interval for the mean."""
    if len(data) == 0:
        raise ValueError("Cannot calculate CI for empty data")
        
    rng = np.random.default_rng(seed)
    arr = np.array(data)
    means = np.zeros(n_resamples)
    
    for i in range(n_resamples):
        sample = rng.choice(arr, size=len(arr), replace=True)
        means[i] = np.mean(sample)
        
    alpha = 1.0 - confidence_level
    lower = float(np.percentile(means, 100 * (alpha / 2)))
    upper = float(np.percentile(means, 100 * (1 - alpha / 2)))
    
    return lower, upper
