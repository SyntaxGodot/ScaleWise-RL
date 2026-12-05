"""FastAPI application factory."""

from __future__ import annotations

import time
from contextlib import asynccontextmanager
from typing import AsyncIterator

import numpy as np
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import PlainTextResponse
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

from cloudrl.agents.dqn import DQNAgent
from cloudrl.observability.metrics import Counter, Histogram
from cloudrl.serving.schemas import PredictRequest, PredictResponse

# Metrics
REQUEST_COUNT = Counter("api_requests_total", "Total API requests", labels=["endpoint", "status"])
REQUEST_LATENCY = Histogram("api_request_latency_seconds", "API latency", labels=["endpoint"])

# Global state (mocked for this module)
class ModelRegistry:
    def __init__(self) -> None:
        self.agent: DQNAgent | None = None
        self.version = "v0.0.0"

    def load(self) -> None:
        # In a real app, load from MLflow or S3
        self.agent = DQNAgent(obs_dim=11, action_dim=3)
        self.agent.eval()
        self.version = "v1.0.0"

registry = ModelRegistry()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Startup and shutdown logic."""
    registry.load()
    yield
    # Cleanup (e.g., close DB connections)


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    registry.load()
    app = FastAPI(
        title="CloudRL Inference API",
        version="1.0.0",
        lifespan=lifespan
    )

    @app.get("/health", response_class=PlainTextResponse)
    async def health() -> str:
        """Liveness probe."""
        if registry.agent is None:
            raise HTTPException(status_code=503, detail="Model not loaded")
        return "OK"

    @app.get("/metrics")
    async def metrics() -> PlainTextResponse:
        """Prometheus metrics endpoint."""
        return PlainTextResponse(
            content=generate_latest().decode("utf-8"),
            media_type=CONTENT_TYPE_LATEST
        )

    @app.post("/predict", response_model=PredictResponse)
    async def predict(req: PredictRequest) -> PredictResponse:
        """Run inference for a single observation."""
        if registry.agent is None:
            raise HTTPException(status_code=503, detail="Model not loaded")
            
        start_time = time.perf_counter()
        
        try:
            obs = np.array(req.observation, dtype=np.float32)
            res = registry.agent.act(obs, deterministic=req.deterministic)
            
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            REQUEST_COUNT.inc(labels={"endpoint": "/predict", "status": "200"})
            REQUEST_LATENCY.observe(elapsed_ms / 1000.0, labels={"endpoint": "/predict"})
            
            return PredictResponse(
                action=int(res.action),
                log_prob=res.log_prob,
                value=res.value,
                latency_ms=elapsed_ms,
                model_version=registry.version
            )
        except Exception as e:
            REQUEST_COUNT.inc(labels={"endpoint": "/predict", "status": "500"})
            raise HTTPException(status_code=500, detail=str(e))

    return app