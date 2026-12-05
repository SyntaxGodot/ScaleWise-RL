<div align="center">
  <h1>☁️ ScaleWise-RL</h1>
  <p><strong>Constrained & Multi-Agent Reinforcement Learning for Cloud Autoscaling</strong></p>

  <p>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/ci.yml"><img src="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
    <a href="https://codecov.io/gh/SyntaxGodot/ScaleWise-RL"><img src="https://codecov.io/gh/SyntaxGodot/ScaleWise-RL/branch/main/graph/badge.svg" alt="Coverage"></a>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-blue" alt="License"></a>
    <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.11%2B-blue" alt="Python 3.11+"></a>
  </p>
</div>

---

**Select Language / Choisir la langue / Seleccionar idioma / Sprache wählen / 选择语言 / 言語を選択:**

<details>
<summary><b>🇫🇷 Français (Cliquez pour afficher)</b></summary>
<br>

**ScaleWise-RL** est une plateforme d'Apprentissage par Renforcement (RL) open-source de qualité industrielle pour l'autoscaling, l'ordonnancement des tâches et l'allocation de ressources dans les clusters cloud et les réseaux 5G.

- **RL Contraint** : Les multiplicateurs de Lagrange garantissent les SLA (ex: latence p95 < 200ms).
- **Architecture Hexagonale** : Séparation stricte des interfaces et de l'infrastructure.
- **Simulateur réaliste** : Modèles de puissance DVFS, latence de file d'attente.
- **Serving en production** : FastAPI + Prometheus + MLflow.

```bash
# Démarrage rapide
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

</details>

<details>
<summary><b>🇪🇸 Español (Haga clic para expandir)</b></summary>
<br>

**ScaleWise-RL** es una plataforma de Aprendizaje por Refuerzo (RL) de código abierto y nivel de producción para el autoescalado, la programación de trabajos y la asignación de recursos en clústeres en la nube y redes 5G.

- **RL Restringido**: Los multiplicadores de Lagrange imponen los SLA.
- **Arquitectura Hexagonal**: Separación estricta de interfaces e infraestructura.
- **Simulador realista**: Modelos de energía DVFS y latencia de colas.
- **Servicio en producción**: FastAPI + Prometheus + MLflow.

```bash
# Inicio Rápido
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

</details>

<details>
<summary><b>🇩🇪 Deutsch (Klicken zum Erweitern)</b></summary>
<br>

**ScaleWise-RL** ist eine produktionsreife Open-Source-Plattform für Bestärkendes Lernen (RL) für Autoscaling, Job-Scheduling und Ressourcenzuweisung in Cloud-Clustern und 5G-Netzen.

- **Constraint-basiertes RL**: Lagrange-Multiplikatoren erzwingen SLAs.
- **Hexagonale Architektur**: Strikte Trennung von Schnittstellen und Infrastruktur.
- **Realistischer Simulator**: DVFS-Energiemodelle und Warteschlangenlatenz.
- **Produktions-Serving**: FastAPI + Prometheus + MLflow.

```bash
# Schnellstart
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

</details>

<details>
<summary><b>🇨🇳 中文 (点击展开)</b></summary>
<br>

**ScaleWise-RL** 是一个生产级的开源强化学习 (RL) 平台，用于云集群和 5G 网络中的自动扩缩容、作业调度和资源分配。

- **约束强化学习**：拉格朗日乘子强制执行 SLA。
- **六边形架构**：接口、领域和基础设施严格分离。
- **逼真的模拟器**：DVFS 功耗模型、排队延迟和 5G 网络切片。
- **生产级服务**：FastAPI + Prometheus + MLflow。

```bash
# 快速开始
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

</details>

<details>
<summary><b>🇯🇵 日本語 (クリックして展開)</b></summary>
<br>

**ScaleWise-RL** は、クラウドクラスターおよび 5G ネットワークにおけるオートスケーリング、ジョブスケジューリング、リソース割り当てのための、実運用グレードのオープンソース強化学習 (RL) プラットフォームです。

- **制約付き RL**: ラグランジュ乗数が SLA を強制します。
- **ヘキサゴナルアーキテクチャ**: インターフェースとインフラストラクチャの厳密な分離。
- **リアルなシミュレーター**: DVFS 電力モデルと待ち行列遅延。
- **本番環境のサービング**: FastAPI + Prometheus + MLflow。

```bash
# クイックスタート
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

</details>

---

## 🇬🇧 English

**ScaleWise-RL** is a production-grade, open-source Reinforcement Learning platform for autoscaling, job scheduling, and resource allocation in cloud clusters and 5G networks. It uses **Constrained RL** to minimize cost and energy while strictly guaranteeing SLA constraints (e.g., p95 latency < 200ms).

### 🏗️ Architecture

```mermaid
graph TD
    subgraph "Application Layer"
        TRN[Training Loop]
        SRV[Serving API]
    end
    subgraph "Domain Layer"
        SIM[Simulator]
        ENV[Environments]
        AGT[DQN / PPO Agents]
    end
    subgraph "Contract Layer"
        IFACE[cloudrl.interfaces]
    end
    
    TRN --> IFACE
    SRV --> IFACE
    SIM -.-> IFACE
    ENV -.-> IFACE
    AGT -.-> IFACE
```

### ✨ Key Features

- 🧠 **Constrained RL**: Lagrangian multipliers enforce SLAs while minimizing cost.
- 🏗️ **Hexagonal Architecture**: Strict separation of interfaces, domains, and infrastructure.
- 📊 **Realistic Simulator**: DVFS power models, queueing latency, and 5G slicing.
- 📦 **Real Workloads**: Google Cluster Trace and Azure Public Dataset.
- 🚀 **Production Serving**: FastAPI + Prometheus + MLflow.

### 🚀 Quickstart

```bash
# 1. Clone and Install
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync

# 2. Run Tests
uv run pytest tests/ -q

# 3. Train an Agent
uv run python scripts/train.py --config configs/training/ppo_default.yaml

# 4. Serve the Model
uv run python scripts/serve.py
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
│   └── ...                  # (Platform) Logging, errors, seeding, utils
├── tests/                   # Unit, integration, and performance tests
└── pyproject.toml           # Dependencies and tool configs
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

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

---

## 📄 License

Distributed under the Apache 2.0 License. See `LICENSE` for more information.

<div align="center">
  <i>Built with ❤️ for the Open Source Cloud & ML Community.</i>
</div>