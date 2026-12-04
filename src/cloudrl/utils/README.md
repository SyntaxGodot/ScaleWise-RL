# `cloudrl.utils`

**Layer:** Platform (Phase 1). **Depends on:** `numpy`.

Shared utility functions used across the CloudRL codebase. 

## Core Features

- **`arrays.py`**: Safe casting to `float32` and shape validation.
- **`math.py`**: Safe division, Exponential Moving Averages, and Percentiles.
- **`io.py`**: Atomic JSON writing (prevents corrupted checkpoints).
- **`timing.py`**: `@contextmanager` for measuring block execution time.
- **`retry.py`**: Decorator for gracefully handling transient failures.