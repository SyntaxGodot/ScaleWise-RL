<div align="center">
  <h1>☁️ CloudRL</h1>
  <p><strong>Constrained & Multi-Agent Reinforcement Learning for Cloud Autoscaling</strong></p>

  <p>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/ci.yml"><img src="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
    <a href="https://codecov.io/gh/SyntaxGodot/ScaleWise-RL"><img src="https://codecov.io/gh/SyntaxGodot/ScaleWise-RL/branch/main/graph/badge.svg" alt="Coverage"></a>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-blue" alt="License"></a>
    <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.11%2B-blue" alt="Python 3.11+"></a>
    <a href="https://github.com/astral-sh/ruff"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json" alt="Ruff"></a>
    <a href="https://mypy-lang.blogspot.com/"><img src="https://img.shields.io/badge/mypy-strict-blue" alt="mypy strict"></a>
  </p>
</div>

---

## 📖 Overview

**CloudRL** is a production-grade, open-source Reinforcement Learning platform designed for **autoscaling, job scheduling, and resource allocation** in cloud clusters and 5G networks. 

Traditional autoscalers (like Kubernetes HPA) rely on static thresholds and react *after* latency has already degraded. CloudRL uses **Constrained Reinforcement Learning (CRL)** to proactively optimize for cost and energy while mathematically guaranteeing SLA constraints (e.g., p95 latency < 200ms).

## ✨ Key Features

- 🧠 **Constrained RL**: Built-in Lagrangian multipliers and shielding to enforce strict SLAs.
- 🏗️ **Hexagonal Architecture**: Strict separation of interfaces, domains, and infrastructure.
- 📊 **Realistic Simulator**: Discrete-event simulation including DVFS power models, queueing latency, and 5G network slicing.
- 📦 **Real Workloads**: Native loaders for Google Cluster Trace and Azure Public Dataset.
- 🚀 **Production Serving**: High-throughput FastAPI inference with Prometheus metrics.
- 🧪 **100% Tested**: Fully typed (`mypy --strict`) with >85% test coverage.

---

## 🏗️ Architecture

CloudRL is built on a **Hexagonal (Ports and Adapters) Architecture**. Core business logic is completely decoupled from external frameworks, databases, and hardware.

```mermaid
graph TD
    subgraph "Application Layer (Services)"
        TRN[Training Loop]
        EVAL[Evaluation]
        SRV[Serving API]
        DASH[React Dashboard]
    end

    subgraph "Domain Layer (Adapters)"
        SIM[Cluster Simulator]
        ENV[Gym Environments]
        AGT[DQN / PPO Agents]
        CST[Lagrangian Constraints]
        WL[Trace Loaders]
    end

    subgraph "Contract Layer (Ports)"
        IFACE[cloudrl.interfaces]
        CFG[Pydantic Configs]
    end

    subgraph "Platform Layer (Cross-Cutting)"
        LOG[Structured Logging]
        ERR[Typed Errors]
        SEED[Deterministic Seeding]
        OBS[Prometheus Metrics]
    end

    TRN --> IFACE
    EVAL --> IFACE
    SRV --> IFACE
    
    SIM -.-> IFACE
    ENV -.-> IFACE
    AGT -.-> IFACE
    CST -.-> IFACE
    WL -.-> IFACE

    IFACE --> LOG
    IFACE --> ERR
    IFACE --> SEED
    IFACE --> OBS

    SRV --> DASH
```

---

## 🔄 Data Flow

Here is how a single step of training or inference flows through the system:

```mermaid
sequenceDiagram
    autonumber
    participant T as Trainer / Serving
    participant E as Environment
    participant S as Simulator
    participant A as RL Agent
    participant C as Constraint

    T->>E: reset()
    E->>S: reset()
    S-->>E: ClusterState
    E-->>T: Observation

    loop Every Step
        T->>A: act(observation)
        A-->>T: Action (e.g., Scale Up)
        
        T->>E: step(action)
        E->>S: step(action)
        S-->>E: Updated State + Power + Latency
        E-->>T: Observation, Reward, Cost
        
        T->>C: evaluate(cost)
        C-->>T: Penalty (Lambda)
        
        T->>A: update(batch)
        Note over A: Agent updates weights<br/>using modified reward (R - λC)
    end
```

---

## 🚀 Quickstart

### 1. Installation

CloudRL uses [`uv`](https://github.com/astral-sh/uv) for blazing-fast dependency management.

```bash
# Clone the repository
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL

# Install dependencies
uv sync
```

### 2. Run the Tests

Verify your installation by running the test suite:

```bash
uv run pytest tests/ -q
```

### 3. Train an Agent

Train a PPO agent to minimize cost while respecting SLAs:

```bash
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

### 4. Serve the Model

Start the production FastAPI inference server:

```bash
uv run uvicorn cloudrl.serving.app:create_app --factory --port 8000
```

Query the API:
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"observation": [0.5, 0.5, 0.5, 1.0, 1.0, 1.0, 0.0]}'
```

---

## 📂 Project Structure

```text
cloudrl/
├── .github/                 # CI/CD workflows, issue templates, CODEOWNERS
├── configs/                 # YAML configurations for envs, agents, training
├── infra/                   # Docker, Helm, Terraform, Prometheus configs
├── notebooks/               # Jupyter notebooks for EDA and analysis
├── src/cloudrl/             # Main Python package
│   ├── interfaces/          # (Ports) Abstract Base Classes
│   ├── simulator/           # (Adapter) Physics and topology
│   ├── envs/                # (Adapter) Gymnasium wrappers
│   ├── agents/              # (Adapter) DQN, PPO, SAC
│   ├── constraints/         # (Adapter) Lagrangian safety
│   ├── training/            # (Service) Training loops
│   ├── serving/             # (Service) FastAPI backend
│   ├── logging/             # (Platform) Structured logging
│   └── ...                  # (Platform) Errors, seeding, utils
├── tests/                   # Unit, integration, and performance tests
├── pyproject.toml           # Dependencies and tool configs
└── README.md
```

---

## 🛠️ Technology Stack

| Category | Technology |
|----------|------------|
| **Core** | Python 3.11, PyTorch 2.1 |
| **RL/Simulation** | Custom DQN/PPO, SimPy (discrete event) |
| **Data** | Pandas, Parquet, Google/Azure Traces |
| **Serving** | FastAPI, Uvicorn, Pydantic v2 |
| **Observability** | Prometheus, Grafana, OpenTelemetry |
| **Infrastructure** | Docker, Docker Compose, GitHub Actions |
| **Quality** | pytest, mypy (strict), ruff, pre-commit |

---

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details on our code of conduct, and the process for submitting pull requests.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'feat: add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the Apache 2.0 License. See `LICENSE` for more information.

---

<div align="center">
  <i>Built with ❤️ for the Open Source Cloud & ML Community.</i>
</div>