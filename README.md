# CloudRL

![CI](https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-Apache--2.0-blue)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)

**CloudRL** is a production-grade, open-source Reinforcement Learning platform for autoscaling, job scheduling, and resource allocation in cloud clusters and 5G networks. It uses constrained and multi-agent RL to minimize cost and energy while strictly respecting latency SLAs.

## Key Features

- **Constrained RL**: Lagrangian multipliers enforce SLAs (p95 latency < 200ms) while minimizing cost.
- **Realistic Simulator**: Discrete-event simulation of servers, power draw (DVFS), and network queues.
- **Real Workloads**: Loaders for Google Cluster Trace and Azure Public Dataset.
- **Production Serving**: FastAPI backend with Prometheus metrics and MLflow tracking.
- **Fully Typed**: 100% `mypy --strict` coverage.

## Quickstart

```bash
# 1. Install dependencies
uv sync

# 2. Run tests
uv run pytest tests/ -q

# 3. Train an agent
uv run python scripts/train.py --config configs/training/ppo_default.yaml

# 4. Serve the model
uv run uvicorn cloudrl.serving.app:create_app --factory --port 8000