# CloudRL (ScaleWise-RL)

**Constrained & Multi-Agent Reinforcement Learning for Cloud Autoscaling**

ScaleWise-RL is a Reinforcement Learning platform for autoscaling, job scheduling, and resource allocation in cloud clusters and 5G networks. It uses Constrained Reinforcement Learning (CRL) to optimize cost and energy while enforcing SLA targets (such as p95 latency and availability).

## Key Features

- **Constrained RL**: Lagrangian multipliers and safety constraints to enforce SLAs.
- **Hexagonal Architecture**: Clean separation between `cloudrl.interfaces`, domain adapters, and services.
- **Discrete-Event Simulator**: Cluster simulation with DVFS power models and queueing latency.
- **Real & Synthetic Workloads**: Support for Google Cluster Trace, Poisson, and diurnal workloads.
- **Production Serving**: FastAPI inference service with Prometheus metrics.
