"""Math helpers for safe division and statistical smoothing."""

from __future__ import annotations

from typing import Sequence

import numpy as np


def safe_div(numerator: float, denominator: float, default: float = 0.0) -> float:
    """Divide two numbers, returning a default if the denominator is zero.
    
    Args:
        numerator: The top of the fraction.
        denominator: The bottom of the fraction.
        default: Value to return if denominator is 0.
        
    Returns:
        The divided value or default.
    """
    if denominator == 0:
        return default
    return numerator / denominator


def ema(values: Sequence[float], alpha: float = 0.1) -> float:
    """Calculate the Exponential Moving Average of a sequence.
    
    Args:
        values: The sequence of numbers.
        alpha: The smoothing factor (0 < alpha <= 1).
        
    Returns:
        The final EMA value.
    """
    if not values:
        raise ValueError("Cannot calculate EMA of empty sequence")
    if not 0 < alpha <= 1:
        raise ValueError("alpha must be in (0, 1]")
        
    current_ema = values[0]
    for val in values[1:]:
        current_ema = (val * alpha) + (current_ema * (1 - alpha))
    return current_ema


def percentile(values: Sequence[float], p: float) -> float:
    """Calculate the p-th percentile of a sequence.
    
    Args:
        values: The sequence of numbers.
        p: The percentile to calculate (0 <= p <= 100).
        
    Returns:
        The percentile value.
    """
    if not 0 <= p <= 100:
        raise ValueError("percentile must be between 0 and 100")
    return float(np.percentile(values, p))