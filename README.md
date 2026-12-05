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

  <p>
    <b>Read this in:</b>
    <a href="#-english">English</a> ·
    <a href="#-français">Français</a> ·
    <a href="#-español">Español</a> ·
    <a href="#-deutsch">Deutsch</a> ·
    <a href="#-中文">中文</a> ·
    <a href="#-日本語">日本語</a>
  </p>
</div>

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

### 🚀 Quickstart

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/training/ppo_default.yaml
```

<details>
<summary><b>Click to expand full English README</b></summary>

### Key Features
- **Constrained RL**: Lagrangian multipliers enforce SLAs while minimizing cost.
- **Hexagonal Architecture**: Strict separation of interfaces, domains, and infrastructure.
- **Realistic Simulator**: DVFS power models, queueing latency, and 5G slicing.
- **Real Workloads**: Google Cluster Trace and Azure Public Dataset.
- **Production Serving**: FastAPI + Prometheus + MLflow.

### Tech Stack
Python 3.11, PyTorch 2.1, FastAPI, Pydantic v2, Docker, GitHub Actions, pytest, mypy, ruff.

### Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and review rules.

</details>

---

## 🇫🇷 Français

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

<details>
<summary><b>Cliquez pour afficher le README complet en français</b></summary>

### Fonctionnalités clés
- **RL Contraint** : Les multiplicateurs de Lagrange garantissent les SLA.
- **Architecture Hexagonale** : Séparation stricte des interfaces, domaines et infrastructure.
- **Simulateur réaliste** : Modèles de puissance DVFS, latence de file d'attente, slicing 5G.
- **Charges de travail réelles** : Traces Google et Azure.
- **Serving en production** : FastAPI + Prometheus + MLflow.

### Stack technique
Python 3.11, PyTorch 2.1, FastAPI, Pydantic v2, Docker, GitHub Actions, pytest, mypy, ruff.

### Contribution
Voir [CONTRIBUTING.md](CONTRIBUTING.md) pour les règles de configuration et de révision.

</details>

---

## 🇪🇸 Español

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

<details>
<summary><b>Haz clic para expandir el README completo en español</b></summary>

### Características clave
- **RL Restringido**: Los multiplicadores de Lagrange imponen los SLA.
- **Arquitectura Hexagonal**: Separación estricta de interfaces, dominios e infraestructura.
- **Simulador realista**: Modelos de energía DVFS, latencia de colas y segmentación 5G.
- **Cargas de trabajo reales**: Trazas de Google y Azure.
- **Servicio en producción**: FastAPI + Prometheus + MLflow.

### Stack tecnológico
Python 3.11, PyTorch 2.1, FastAPI, Pydantic v2, Docker, GitHub Actions, pytest, mypy, ruff.

### Contribución
Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para las reglas de configuración y revisión.

</details>

---

## 🇩🇪 Deutsch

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

<details>
<summary><b>Klicken Sie hier, um das vollständige deutsche README zu erweitern</b></summary>

### Hauptmerkmale
- **Constraint-basiertes RL**: Lagrange-Multiplikatoren erzwingen SLAs.
- **Hexagonale Architektur**: Strikte Trennung von Schnittstellen, Domänen und Infrastruktur.
- **Realistischer Simulator**: DVFS-Energiemodelle, Warteschlangenlatenz und 5G-Slicing.
- **Echte Workloads**: Google Cluster Trace und Azure Public Dataset.
- **Produktions-Serving**: FastAPI + Prometheus + MLflow.

### Technologie-Stack
Python 3.11, PyTorch 2.1, FastAPI, Pydantic v2, Docker, GitHub Actions, pytest, mypy, ruff.

### Mitwirken
Siehe [CONTRIBUTING.md](CONTRIBUTING.md) für Einrichtungs- und Überprüfungsregeln.

</details>

---

## 🇨🇳 中文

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

<details>
<summary><b>点击展开完整的中文 README</b></summary>

### 核心特性
- **约束强化学习**：拉格朗日乘子强制执行 SLA。
- **六边形架构**：接口、领域和基础设施严格分离。
- **逼真的模拟器**：DVFS 功耗模型、排队延迟和 5G 网络切片。
- **真实工作负载**：Google 集群跟踪和 Azure 公共数据集。
- **生产级服务**：FastAPI + Prometheus + MLflow。

### 技术栈
Python 3.11, PyTorch 2.1, FastAPI, Pydantic v2, Docker, GitHub Actions, pytest, mypy, ruff。

### 贡献
有关设置和审查规则，请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)。

</details>

---

## 🇯🇵 日本語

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

<details>
<summary><b>クリックして日本語の完全な README を展開</b></summary>

### 主な特徴
- **制約付き RL**: ラグランジュ乗数が SLA を強制します。
- **ヘキサゴナルアーキテクチャ**: インターフェース、ドメイン、インフラストラクチャの厳密な分離。
- **リアルなシミュレーター**: DVFS 電力モデル、待ち行列遅延、5G スライシング。
- **実際のワークロード**: Google クラスタトレースと Azure パブリックデータセット。
- **本番環境のサービング**: FastAPI + Prometheus + MLflow。

### テクノロジースタック
Python 3.11, PyTorch 2.1, FastAPI, Pydantic v2, Docker, GitHub Actions, pytest, mypy, ruff。

### 貢献
セットアップとレビューのルールについては、[CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。

</details>

---

## 📄 License

Distributed under the Apache 2.0 License. See `LICENSE` for more information.

<div align="center">
  <i>Built with ❤️ for the Open Source Cloud & ML Community.</i>
</div>