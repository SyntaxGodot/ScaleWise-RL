<div align="center">
  <h1>☁️ ScaleWise-RL</h1>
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

**🌍 Read this README in your language:** 
[🇫🇷 Français](#-français) · [🇪🇸 Español](#-español) · [🇩🇪 Deutsch](#-deutsch) · [🇨🇳 中文](#-中文) · [🇯🇵 日本語](#-日本語) · [🇷🇺 Русский](#-русский)

---

## 🇬🇧 English

**ScaleWise-RL** is a production-grade, open-source Reinforcement Learning platform designed for **autoscaling, job scheduling, and resource allocation** in cloud clusters and 5G networks. Traditional autoscalers rely on static thresholds and react *after* latency has already degraded. ScaleWise-RL uses **Constrained Reinforcement Learning (CRL)** to proactively optimize for cost and energy while mathematically guaranteeing SLA constraints (e.g., p95 latency < 200ms).

### 📖 Overview

- 🧠 **Constrained RL**: Built-in Lagrangian multipliers and shielding to enforce strict SLAs.
- 🏗️ **Hexagonal Architecture**: Strict separation of interfaces, domains, and infrastructure.
- 📊 **Realistic Simulator**: Discrete-event simulation including DVFS power models, queueing latency, and 5G network slicing.
- 📦 **Real Workloads**: Native loaders for Google Cluster Trace and Azure Public Dataset.
- 🚀 **Production Serving**: High-throughput FastAPI inference with Prometheus metrics.
- 🧪 **100% Tested**: Fully typed (`mypy --strict`) with >89% test coverage.

### 🏗️ Architecture

ScaleWise-RL is built on a **Hexagonal (Ports and Adapters) Architecture**. Core business logic is completely decoupled from external frameworks, databases, and hardware.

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

### 🔄 Data Flow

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

### 🚀 Quickstart

ScaleWise-RL uses [`uv`](https://github.com/astral-sh/uv) for blazing-fast dependency management.

```bash
# 1. Clone the repository
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL

# 2. Install dependencies
uv sync

# 3. Run the tests
uv run pytest tests/ -q

# 4. Train an agent (PPO)
uv run python scripts/train.py --config configs/training/ppo_default.yaml

# 5. Serve the model via FastAPI
uv run python scripts/serve.py
```

Query the API:
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"observation": [0.5, 0.5, 0.5, 1.0, 1.0, 1.0, 0.0]}'
```

### 📂 Project Structure

```text
ScaleWise-RL/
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

### 🛠️ Technology Stack

| Category | Technology |
|----------|------------|
| **Core** | Python 3.11, PyTorch 2.1 |
| **RL/Simulation** | Custom DQN/PPO, SimPy (discrete event) |
| **Data** | Pandas, Parquet, Google/Azure Traces |
| **Serving** | FastAPI, Uvicorn, Pydantic v2 |
| **Observability** | Prometheus, Grafana, OpenTelemetry |
| **Infrastructure** | Docker, Docker Compose, GitHub Actions |
| **Quality** | pytest, mypy (strict), ruff, pre-commit |

### 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details on our code of conduct, and the process for submitting pull requests.

---

<details>
<summary><b>🇫🇷 Français (Cliquez pour lire)</b></summary>
<br>

**ScaleWise-RL** est une plateforme d'Apprentissage par Renforcement (RL) open-source de qualité industrielle pour l'autoscaling, l'ordonnancement des tâches et l'allocation de ressources dans les clusters cloud et les réseaux 5G. Elle utilise le **RL Contraint** pour minimiser les coûts et l'énergie tout en garantissant strictement les SLA (par exemple, latence p95 < 200ms).

### 🏗️ Architecture

```mermaid
graph TD
    subgraph "Couche Application"
        TRN[Boucle d'entraînement]
        SRV[API de serving]
    end
    subgraph "Couche Domaine"
        SIM[Simulateur]
        ENV[Environnements]
        AGT[Agents DQN / PPO]
    end
    subgraph "Couche Contrat"
        IFACE[cloudrl.interfaces]
    end
    
    TRN --> IFACE
    SRV --> IFACE
    SIM -.-> IFACE
    ENV -.-> IFACE
    AGT -.-> IFACE
```

### 🚀 Démarrage rapide

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

</details>

---

<details>
<summary><b>🇪🇸 Español (Haga clic para leer)</b></summary>
<br>

**ScaleWise-RL** es una plataforma de Aprendizaje por Refuerzo (RL) de código abierto y nivel de producción para el autoescalado, la programación de trabajos y la asignación de recursos en clústeres en la nube y redes 5G. Utiliza **RL Restringido** para minimizar el coste y la energía mientras garantiza estrictamente los SLA (por ejemplo, latencia p95 < 200ms).

### 🏗️ Arquitectura

```mermaid
graph TD
    subgraph "Capa de Aplicación"
        TRN[Bucle de Entrenamiento]
        SRV[API de Servicio]
    end
    subgraph "Capa de Dominio"
        SIM[Simulador]
        ENV[Entornos]
        AGT[Agentes DQN / PPO]
    end
    subgraph "Capa de Contrato"
        IFACE[cloudrl.interfaces]
    end
    
    TRN --> IFACE
    SRV --> IFACE
    SIM -.-> IFACE
    ENV -.-> IFACE
    AGT -.-> IFACE
```

### 🚀 Inicio Rápido

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

</details>

---

<details>
<summary><b>🇩🇪 Deutsch (Klicken zum Lesen)</b></summary>
<br>

**ScaleWise-RL** ist eine produktionsreife Open-Source-Plattform für Bestärkendes Lernen (RL) für Autoscaling, Job-Scheduling und Ressourcenzuweisung in Cloud-Clustern und 5G-Netzen. Es verwendet **Constraint-basiertes RL**, um Kosten und Energie zu minimieren und gleichzeitig SLAs (z. B. p95-Latenz < 200ms) streng zu garantieren.

### 🏗️ Architektur

```mermaid
graph TD
    subgraph "Anwendungsschicht"
        TRN[Trainingsschleife]
        SRV[Serving-API]
    end
    subgraph "Domänenschicht"
        SIM[Simulator]
        ENV[Umgebungen]
        AGT[DQN / PPO Agenten]
    end
    subgraph "Vertragsschicht"
        IFACE[cloudrl.interfaces]
    end
    
    TRN --> IFACE
    SRV --> IFACE
    SIM -.-> IFACE
    ENV -.-> IFACE
    AGT -.-> IFACE
```

### 🚀 Schnellstart

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

</details>

---

<details>
<summary><b>🇨🇳 中文 (点击阅读)</b></summary>
<br>

**ScaleWise-RL** 是一个生产级的开源强化学习 (RL) 平台，用于云集群和 5G 网络中的自动扩缩容、作业调度和资源分配。它使用**约束强化学习**来最小化成本和能耗，同时严格保证 SLA（例如，p95 延迟 < 200ms）。

### 🏗️ 架构

```mermaid
graph TD
    subgraph "应用层"
        TRN[训练循环]
        SRV[服务 API]
    end
    subgraph "领域层"
        SIM[模拟器]
        ENV[环境]
        AGT[DQN / PPO 智能体]
    end
    subgraph "契约层"
        IFACE[cloudrl.interfaces]
    end
    
    TRN --> IFACE
    SRV --> IFACE
    SIM -.-> IFACE
    ENV -.-> IFACE
    AGT -.-> IFACE
```

### 🚀 快速开始

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

</details>

---

<details>
<summary><b>🇯🇵 日本語 (クリックして読む)</b></summary>
<br>

**ScaleWise-RL** は、クラウドクラスターおよび 5G ネットワークにおけるオートスケーリング、ジョブスケジューリング、リソース割り当てのための、実運用グレードのオープンソース強化学習 (RL) プラットフォームです。**制約付き RL** を使用して、SLA (例: p95 レイテンシ < 200ms) を厳密に保証しながら、コストとエネルギーを最小限に抑えます。

### 🏗️ アーキテクチャ

```mermaid
graph TD
    subgraph "アプリケーション層"
        TRN[トレーニングループ]
        SRV[サービング API]
    end
    subgraph "ドメイン層"
        SIM[シミュレーター]
        ENV[環境]
        AGT[DQN / PPO エージェント]
    end
    subgraph "契約層"
        IFACE[cloudrl.interfaces]
    end
    
    TRN --> IFACE
    SRV --> IFACE
    SIM -.-> IFACE
    ENV -.-> IFACE
    AGT -.-> IFACE
```

### 🚀 クイックスタート

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

</details>

---

<details>
<summary><b>🇷🇺 Русский (Нажмите, чтобы прочитать)</b></summary>
<br>

**ScaleWise-RL** — это готовая к производству платформа обучения с подкреплением (RL) с открытым исходным кодом, предназначенная для автоматического масштабирования, планирования заданий и распределения ресурсов в облачных кластерах и сетях 5G. Она использует **RL с ограничениями** для минимизации затрат и энергии при строгом соблюдении SLA (например, задержка p95 < 200 мс).

### 🏗️ Архитектура

```mermaid
graph TD
    subgraph "Уровень приложений"
        TRN[Цикл обучения]
        SRV[API обслуживания]
    end
    subgraph "Уровень домена"
        SIM[Симулятор]
        ENV[Среды]
        AGT[Агенты DQN / PPO]
    end
    subgraph "Уровень контрактов"
        IFACE[cloudrl.interfaces]
    end
    
    TRN --> IFACE
    SRV --> IFACE
    SIM -.-> IFACE
    ENV -.-> IFACE
    AGT -.-> IFACE
```

### 🚀 Быстрый старт

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

</details>

---

## 📄 License

Distributed under the Apache 2.0 License. See `LICENSE` for more information.

<div align="center">
  <i>Built with ❤️ for the Open Source Cloud & ML Community.</i>
</div>