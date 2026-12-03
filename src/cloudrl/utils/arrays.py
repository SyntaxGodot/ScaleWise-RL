"""Helpers for safe array manipulation."""

from __future__ import annotations

import numpy as np
import numpy.typing as npt


def to_float32(arr: npt.ArrayLike) -> npt.NDArray[np.float32]:
    """Convert an array-like object to a contiguous float32 NumPy array.
    
    Args:
        arr: The input array or list.
        
    Returns:
        A contiguous float32 array.
    """
    return np.ascontiguousarray(arr, dtype=np.float32)


def ensure_shape(arr: npt.NDArray[np.generic], expected_shape: tuple[int, ...]) -> None:
    """Raise an error if the array does not have the expected shape.
    
    Args:
        arr: The array to check.
        expected_shape: The required shape.
        
    Raises:
        ValueError: If the shape does not match.
    """
    if arr.shape != expected_shape:
        raise ValueError(f"Expected shape {expected_shape}, got {arr.shape}")