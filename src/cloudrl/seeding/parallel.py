"""Deterministic seeding for parallel workers (e.g., DataLoader)."""

from __future__ import annotations

import torch


def get_worker_seed(base_seed: int, worker_id: int) -> int:
    """Derive a deterministic seed for a specific worker.

    Args:
        base_seed: The master seed from the SeedManager.
        worker_id: The ID of the worker (0-indexed).

    Returns:
        A unique seed for the worker.
    """
    if base_seed < 0 or worker_id < 0:
        raise ValueError("Seeds and worker IDs must be non-negative")
    
    # Simple offset strategy: worker 0 gets base_seed, worker 1 gets base_seed+1
    # This guarantees no overlap as long as worker_id < 2**31 - base_seed
    return base_seed + worker_id


def worker_init_fn(worker_id: int) -> None:
    """Initialization function for PyTorch DataLoader workers.
    
    Usage:
        loader = DataLoader(..., worker_init_fn=worker_init_fn)
    """
    # Get the base seed initialized by PyTorch for this worker process
    import random
    import numpy as np
    
    seed = torch.initial_seed() % 2**32
    np.random.seed(seed)
    random.seed(seed)