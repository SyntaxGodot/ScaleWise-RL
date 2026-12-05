<div align="center">
  <h1>☁️ ScaleWise-RL</h1>
  <p><strong>Constrained &amp; Multi-Agent Reinforcement Learning for Cloud Autoscaling</strong></p>
  <p><em>Proactively minimize cloud cost and energy consumption while mathematically enforcing strict SLA guarantees.</em></p>

  <p>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/ci.yml"><img src="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/security.yml"><img src="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/security.yml/badge.svg" alt="Security"></a>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/docs.yml"><img src="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/docs.yml/badge.svg" alt="Docs"></a>
    <a href="https://codecov.io/gh/SyntaxGodot/ScaleWise-RL"><img src="https://codecov.io/gh/SyntaxGodot/ScaleWise-RL/branch/main/graph/badge.svg" alt="Coverage"></a>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-blue" alt="License"></a>
    <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.11%2B-blue" alt="Python 3.11+"></a>
    <a href="https://github.com/astral-sh/ruff"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json" alt="Ruff"></a>
    <a href="https://mypy-lang.blogspot.com/"><img src="https://img.shields.io/badge/mypy-strict-blue" alt="mypy strict"></a>
  </p>

  <p>
    <a href="#-overview">Overview</a> •
    <a href="#-architecture">Architecture</a> •
    <a href="#-quickstart">Quickstart</a> •
    <a href="#-docker-stack">Docker</a> •
    <a href="#-project-structure">Structure</a> •
    <a href="#-contributing">Contributing</a>
  </p>
</div>

---

**🌍 Translations:**
[🇫🇷 Français](#fr) · [🇪🇸 Español](#es) · [🇩🇪 Deutsch](#de) · [🇨🇳 中文](#zh) · [🇯🇵 日本語](#ja) · [🇷🇺 Русский](#ru)

---

## 📖 Overview

**ScaleWise-RL** (`cloudrl`) is a production-grade, open-source Reinforcement Learning platform built for **cloud autoscaling, job scheduling, and resource allocation** in cloud clusters and 5G networks.

Traditional threshold-based autoscalers react *after* latency has already degraded. ScaleWise-RL formulates autoscaling as a **Constrained Markov Decision Process (CMDP)** to proactively optimize cost and energy while keeping SLA violations (e.g., p95 latency &lt; 200 ms, availability &ge; 99.9%) within budget.

| Capability | Traditional Threshold Autoscaler | ScaleWise-RL (Constrained RL) |
|---|---|---|
| **Decision Timing** | Reactive (scales after CPU/latency spikes) | Proactive (learns traffic patterns &amp; dynamics) |
| **SLA Guarantees** | Best-effort static thresholds | Dynamic Lagrangian penalty ($\lambda$) enforcement |
| **Cost &amp; Energy** | Coarse rules | Jointly optimizes server cost &amp; DVFS power |
| **Architecture** | Tightly coupled scripts | Hexagonal Ports &amp; Adapters (`cloudrl.interfaces`) |

### ✨ Key Features

- **Constrained RL**: Lagrangian multiplier updates (`LagrangianConstraint`) to enforce strict SLA budgets.
- **Hexagonal Architecture**: Clean separation between contract ports (`cloudrl.interfaces`), domain adapters, and serving/training services.
- **Discrete-Time Cluster Simulator**: Models server scaling, utilization, DVFS power consumption, and SLA violation tracking.
- **Real &amp; Synthetic Workloads**: Loaders for Google Cluster Trace alongside Poisson and diurnal synthetic workload generators.
- **Production Inference API**: FastAPI serving layer with Prometheus metrics (`/predict`, `/health`) and Docker Compose stack (Postgres, Redis, MLflow).
- **Strict Engineering Quality**: 100% `mypy --strict` typed, formatted and linted with `ruff`, and verified with `pytest`.

---

## 🏗️ Architecture

ScaleWise-RL is structured around a **Hexagonal (Ports and Adapters) Architecture**, keeping core domain logic decoupled from frameworks, storage, and infrastructure.

```mermaid
graph TD
    subgraph "Application Layer (Services)"
        TRN[Training Loop]
        EVAL[Evaluation]
        SRV[FastAPI Serving]
        DASH[Dashboard]
    end

    subgraph "Domain Layer (Adapters)"
        SIM[Cluster Simulator]
        ENV[Gym Environments]
        AGT[DQN / PPO Agents]
        CST[Lagrangian Constraints]
        WL[Workload Loaders]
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

### 🔄 Training &amp; Inference Data Flow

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
        A-->>T: Action (Scale Down / No-op / Scale Up)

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

ScaleWise-RL uses [`uv`](https://docs.astral.sh/uv/) for fast, reproducible Python dependency management.

### 1. Clone &amp; Install

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
```

### 2. Run Quality Checks &amp; Tests

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy src/
uv run pytest tests/ -q
```

### 3. Train an Agent

```bash
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

### 4. Serve Predictions via FastAPI

```bash
uv run python scripts/serve.py
```

Send a sample prediction request:

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"observation": [0.5, 0.5, 0.5, 1.0, 1.0, 1.0, 0.0]}'
```

---

## 🐳 Docker Stack

Spin up the full local stack (PostgreSQL, Redis, MLflow, and the FastAPI serving API):

```bash
docker compose -f docker-compose.yml up -d --build
```

| Service | Port | Description |
|---|---|---|
| `api` | `8000` | FastAPI inference service (`infra/docker/Dockerfile.serve`) |
| `mlflow` | `5000` | MLflow tracking server |
| `postgres` | `5432` | PostgreSQL 15 backend store |
| `redis` | `6379` | Redis 7 cache/state store |

---

## 📂 Project Structure

```text
ScaleWise-RL/
├── .github/                 # CI/CD workflows, issue templates, CODEOWNERS
├── configs/                 # YAML configurations for agents & training
├── docs/                    # MkDocs Material documentation source
├── infra/                   # Dockerfiles, Helm charts, Prometheus, Compose
├── notebooks/               # Jupyter notebooks for trace exploration
├── scripts/                 # CLI entrypoints (train, serve, download_traces)
├── src/cloudrl/             # Main Python package
│   ├── interfaces/          # (Ports) Abstract Base Classes & domain types
│   ├── simulator/           # (Adapter) Cluster state, engine & power model
│   ├── envs/                # (Adapter) Gymnasium-style environments
│   ├── agents/              # (Adapter) DQN & PPO agents
│   ├── constraints/         # (Adapter) Lagrangian SLA constraints
│   ├── workloads/           # (Adapter) Google trace & synthetic workloads
│   ├── training/            # (Service) Replay buffer & training loop
│   ├── serving/             # (Service) FastAPI app & schemas
│   ├── logging/             # (Platform) Structured logging & MLflow bridge
│   └── observability/       # (Platform) Prometheus metrics
├── tests/                   # Unit & integration tests
├── docker-compose.yml       # Local multi-service stack
├── mkdocs.yml               # Documentation configuration
└── pyproject.toml           # Dependencies, Ruff, Mypy, and Pytest config
```

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| **Core** | Python 3.11+, PyTorch 2.1+, NumPy |
| **Configuration** | Pydantic v2, PyYAML |
| **Serving** | FastAPI, Uvicorn, HTTPX |
| **Observability** | Prometheus Client, Structlog, MLflow |
| **Infrastructure** | Docker, Docker Compose, Helm, GitHub Actions |
| **Quality &amp; Docs** | `uv`, `pytest`, `mypy --strict`, `ruff`, MkDocs Material |

---

## 🤝 Contributing

Contributions are welcome! Please read the [Contributing Guide](CONTRIBUTING.md) and [Code of Conduct](CODE_OF_CONDUCT.md) before opening a pull request.

---

<a id="fr"></a>
<details>
<summary><b>🇫🇷 Français (Cliquez pour lire)</b></summary>
<br>

**ScaleWise-RL** est une plateforme d'Apprentissage par Renforcement (RL) open-source pour l'autoscaling, l'ordonnancement des tâches et l'allocation de ressources dans les clusters cloud et les réseaux 5G. Elle utilise le **RL Contraint** pour minimiser les coûts et l'énergie tout en garantissant strictement les SLA (latence p95 &lt; 200 ms).

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

</details>

<a id="es"></a>
<details>
<summary><b>🇪🇸 Español (Haga clic para leer)</b></summary>
<br>

**ScaleWise-RL** es una plataforma de Aprendizaje por Refuerzo (RL) de código abierto para el autoescalado, la programación de trabajos y la asignación de recursos en clústeres en la nube y redes 5G. Utiliza **RL Restringido** para minimizar el coste y la energía garantizando estrictamente los SLA (latencia p95 &lt; 200 ms).

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

</details>

<a id="de"></a>
<details>
<summary><b>🇩🇪 Deutsch (Klicken zum Lesen)</b></summary>
<br>

**ScaleWise-RL** ist eine Open-Source-Plattform für Bestärkendes Lernen (RL) für Autoscaling, Job-Scheduling und Ressourcenzuweisung in Cloud-Clustern und 5G-Netzen. Sie nutzt **Constraint-basiertes RL**, um Kosten und Energie zu minimieren und gleichzeitig SLAs (p95-Latenz &lt; 200 ms) einzuhalten.

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

</details>

<a id="zh"></a>
<details>
<summary><b>🇨🇳 中文 (点击阅读)</b></summary>
<br>

**ScaleWise-RL** 是一个开源强化学习 (RL) 平台，用于云集群和 5G 网络中的自动扩缩容、作业调度和资源分配。它使用**约束强化学习**在严格保证 SLA（如 p95 延迟 &lt; 200 ms）的同时最小化成本和能耗。

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

</details>

<a id="ja"></a>
<details>
<summary><b>🇯🇵 日本語 (クリックして読む)</b></summary>
<br>

**ScaleWise-RL** は、クラウドクラスターおよび 5G ネットワークにおけるオートスケーリング、ジョブスケジューリング、リソース割り当てのためのオープンソース強化学習 (RL) プラットフォームです。**制約付き RL** により SLA（p95 レイテンシ &lt; 200 ms）を保証しながらコストと電力を最小化します。

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

</details>

<a id="ru"></a>
<details>
<summary><b>🇷🇺 Русский (Нажмите, чтобы прочитать)</b></summary>
<br>

**ScaleWise-RL** — это платформа обучения с подкреплением (RL) с открытым исходным кодом для автоматического масштабирования, планирования задач и распределения ресурсов в облачных кластерах и сетях 5G. Она использует **RL с ограничениями** для минимизации затрат и энергии при строгом соблюдении SLA (задержка p95 &lt; 200 мс).

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

</details>

---

## 📄 License

Distributed under the Apache 2.0 License. See [LICENSE](LICENSE) for more information.

<div align="center">
  <sub>Built with ❤️ for the Open Source Cloud &amp; ML Community.</sub>
</div>
