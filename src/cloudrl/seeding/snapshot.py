"""State snapshots for exact RNG resume."""

from __future__ import annotations

from typing import Any

import numpy as np
import torch


class RNGState:
    """Captures and restores the exact state of all RNGs.
    
    Used in checkpointing to ensure that resuming a training run
    generates the *exact* same trajectories as if it had never stopped.
    """

    @staticmethod
    def capture() -> dict[str, Any]:
        """Capture the current state of Python, NumPy, and PyTorch RNGs.
        
        Returns:
            A dictionary of RNG states.
        """
        import random
        return {
            "python": random.getstate(),
            "numpy": np.random.get_state(),
            "torch": torch.get_rng_state(),
            "cuda": torch.cuda.get_rng_state_all() if torch.cuda.is_available() else [],
        }

    @staticmethod
    def restore(state: dict[str, Any]) -> None:
        """Restore RNG states from a snapshot.
        
        Args:
            state: The dictionary produced by `capture()`.
        """
        import random
        random.setstate(state["python"])
        np.random.set_state(state["numpy"])
        torch.set_rng_state(state["torch"])
        
        if torch.cuda.is_available() and state.get("cuda"):
            torch.cuda.set_rng_state_all(state["cuda"])