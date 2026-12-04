"""Seed manager for orchestrating deterministic RNG across components."""

from __future__ import annotations

import random
from dataclasses import dataclass

import numpy as np
import torch

from cloudrl.seeding.numpy_seed import set_numpy_seed
from cloudrl.seeding.torch_seed import set_torch_seed


@dataclass
class SeedManager:
    """Orchestrates deterministic seeds for all stochastic components.

    Usage:
        sm = SeedManager(base_seed=42)
        env = make_env(seed=sm.get_seed("env"))
        agent = make_agent(seed=sm.get_seed("agent"))
    """

    base_seed: int

    def __post_init__(self) -> None:
        """Validate the base seed."""
        if self.base_seed < 0:
            raise ValueError("base_seed must be non-negative")
        # Set global seeds immediately as a baseline
        self.set_global_seeds()

    def set_global_seeds(self) -> None:
        """Set the global Python, NumPy, and PyTorch seeds."""
        random.seed(self.base_seed)
        set_numpy_seed(self.base_seed)
        set_torch_seed(self.base_seed)

    def get_seed(self, component_name: str) -> int:
        """Derive a deterministic child seed for a specific component.

        This uses a stable hash (CRC32) so that the same component name
        always gets the same seed, regardless of the order of instantiation.

        Args:
            component_name: The name of the component (e.g., "env_0", "agent").

        Returns:
            A deterministic integer seed.
        """
        import zlib
        # Combine base seed and component string into a 32-bit integer
        seed_str = f"{self.base_seed}_{component_name}"
        return zlib.crc32(seed_str.encode("utf-8"))