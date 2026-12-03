# `cloudrl.errors`

**Layer:** Platform (Phase 1). **Depends on:** standard library.

This module provides the typed exception hierarchy for all CloudRL components.

## Design

1. **Stable Error Codes:** Every exception maps to a fixed `ErrorCode` enum. This allows Prometheus alerts (e.g., `error_count{code="CLOUD-1000"} > 10`) to work reliably.
2. **Contextual Details:** Every error accepts an optional `details` dictionary. When an error is caught at the API boundary, this dictionary is serialized into the JSON response to help with debugging.
3. **Semantic Subclassing:** Specific errors (e.g., `TopologyError`) inherit from domain errors (e.g., `SimulationError`), allowing you to catch broadly (`except SimulationError`) or narrowly.
4. **Retryability:** The `RetryableError` mixin explicitly signals to infrastructure layers (like Ray or Celery) that a task should be retried.

## Usage

```python
from cloudrl.errors import ConfigError, RetryableError

def load_config(path: str):
    if not os.path.exists(path):
        raise ConfigError(
            "Configuration file missing",
            details={"path": path}
        )

def fetch_from_s3(key: str):
    try:
        ...
    except S3Timeout:
        raise RetryableError("S3 timeout", retry_after_seconds=2.0)
