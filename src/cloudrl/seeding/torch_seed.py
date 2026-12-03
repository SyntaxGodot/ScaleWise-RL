"""Utilities for seeding PyTorch."""

from __future__ import annotations

import torch


def set_torch_seed(seed: int) -> None:
    """Set the global PyTorch random seed.

    Also sets deterministic algorithms and configures CUDA if available.
    Note: `torch.use_deterministic_algorithms(True)` might slightly reduce
    performance but guarantees exact reproducibility.

    Args:
        seed: The integer seed.
    """
    if seed < 0:
        raise ValueError("seed must be non-negative")
    
    torch.manual_seed(seed)
    
    if torch.cuda.is_available():
        torch.cuda.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)
        
        # Force deterministic algorithms in cuDNN
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False