"""Tests for timing utilities."""

import time
from cloudrl.utils.timing import timer


def test_timer() -> None:
    with timer() as t:
        time.sleep(0.05)
    
    assert "elapsed" in t
    assert t["elapsed"] >= 0.05