"""Bridge to route metrics to MLflow."""

from __future__ import annotations

from typing import Any, Mapping


class MLflowMetricRouter:
    """Routes structured logs to MLflow for experiment tracking."""

    def __init__(self, enabled: bool = False) -> None:
        """Initialize the router.
        
        Args:
            enabled: Whether MLflow logging is active.
        """
        self.enabled = enabled
        if enabled:
            import mlflow
            self._mlflow = mlflow

    def log_metrics(self, metrics: Mapping[str, float], step: int | None = None) -> None:
        """Log a dictionary of metrics to the active MLflow run.
        
        Args:
            metrics: Dictionary of metric names to values.
            step: Optional step number (e.g., training episode).
        """
        if not self.enabled:
            return
        self._mlflow.log_metrics(metrics, step=step)