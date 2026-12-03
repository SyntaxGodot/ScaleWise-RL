"""Tests for RNG state snapshotting."""

import numpy as np
import torch

from cloudrl.seeding.snapshot import RNGState


def test_capture_and_restore() -> None:
    # 1. Advance RNGs to a random state
    np.random.rand(10)
    torch.randn(10)
    
    # 2. Capture
    state = RNGState.capture()
    
    # 3. Generate next numbers
    np_val1 = np.random.rand()
    torch_val1 = torch.randn(1).item()
    
    # 4. Restore
    RNGState.restore(state)
    
    # 5. Generate again. They must match exactly.
    np_val2 = np.random.rand()
    torch_val2 = torch.randn(1).item()
    
    assert np_val1 == np_val2
    assert torch_val1 == torch_val2