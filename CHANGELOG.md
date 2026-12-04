# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2024-05-24

### Added
- Phase 1: Contract layer (`interfaces`), structured logging, typed errors, deterministic seeding, observability, and Pydantic configs.
- Phase 2: Workload generators (Poisson, Diurnal), core physics simulator (power models), and Gymnasium environment wrappers.
- Phase 3: DQN and PPO agents, Experience Replay buffer, training loop, threshold baselines, and Lagrangian constraints.
- Phase 4: Metrics calculator and bootstrap confidence interval statistics.
- Phase 5: FastAPI serving layer with Prometheus metrics.
- Phase 6: Docker Compose stack (Postgres, MLflow, Prometheus, Grafana), CI/CD pipeline.