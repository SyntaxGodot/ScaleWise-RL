"""Timing and profiling helpers."""

from __future__ import annotations

import time
from contextlib import contextmanager
from typing import Iterator


@contextmanager
def timer() -> Iterator[dict[str, float]]:
    """Context manager to measure the execution time of a block.
    
    Usage:
        with timer() as t:
            do_work()
        print(t["elapsed"])
        
    Yields:
        A dictionary that will contain the key "elapsed" after exit.
    """
    result = {"elapsed": 0.0}
    start = time.perf_counter()
    try:
        yield result
    finally:
        result["elapsed"] = time.perf_counter() - start