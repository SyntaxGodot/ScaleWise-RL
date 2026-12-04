# `cloudrl.serving`

**Layer:** Application (Phase 5). **Depends on:** `fastapi`, `uvicorn`, `prometheus-client`.

This module exposes the trained RL agents via a REST API.

## Endpoints

- `GET /health`: Returns 200 OK if the model is loaded.
- `GET /metrics`: Exposes Prometheus metrics.
- `POST /predict`: Accepts an observation vector and returns the selected action.

## Running Locally

```bash
uvicorn cloudrl.serving.app:create_app --factory --reload --port 8000