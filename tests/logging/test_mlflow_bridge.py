"""Tests for MLflow routing."""

from cloudrl.logging.mlflow_bridge import MLflowMetricRouter


def test_mlflow_disabled() -> None:
    # Should silently no-op
    router = MLflowMetricRouter(enabled=False)
    router.log_metrics({"loss": 0.5})
