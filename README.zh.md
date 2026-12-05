<div align="center">
  <h1>☁️ ScaleWise-RL</h1>
  <p><strong>面向云自动扩缩容的约束与多智能体强化学习平台</strong></p>
  <p><em>在数学上严格保障 SLA 的同时，主动最小化云资源成本与能耗。</em></p>

  <p>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/ci.yml"><img src="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/security.yml"><img src="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/security.yml/badge.svg" alt="Security"></a>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/docs.yml"><img src="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/docs.yml/badge.svg" alt="Docs"></a>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/actions/workflows/ci.yml"><img src="https://img.shields.io/badge/coverage-89%25-brightgreen" alt="Coverage"></a>
    <a href="https://github.com/SyntaxGodot/ScaleWise-RL/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-blue" alt="License"></a>
    <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.11%2B-blue" alt="Python 3.11+"></a>
    <a href="https://github.com/astral-sh/ruff"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json" alt="Ruff"></a>
    <a href="https://mypy-lang.blogspot.com/"><img src="https://img.shields.io/badge/mypy-strict-blue" alt="mypy strict"></a>
  </p>
</div>

---

**🌍 语言选择:**
[🇬🇧 English](README.md) · [🇫🇷 Français](README.fr.md) · [🇪🇸 Español](README.es.md) · [🇩🇪 Deutsch](README.de.md) · **🇨🇳 中文** · [🇯🇵 日本語](README.ja.md) · [🇷🇺 Русский](README.ru.md)

---

## 📖 概述

**ScaleWise-RL** (`cloudrl`) 是一个生产级的开源强化学习平台，专为云集群与 5G 网络中的**自动扩缩容、作业调度和资源分配**而设计。系统将扩缩容建模为**约束马尔可夫决策过程 (CMDP)**，在满足 SLA 预算（例如 p95 延迟 &lt; 200 ms、可用性 &ge; 99.9%）的前提下，主动优化成本与能耗。

## 🏗️ 架构设计

```mermaid
graph TD
    subgraph "应用层"
        TRN[训练循环]
        EVAL[评估]
        SRV[FastAPI 服务]
    end
    subgraph "领域层"
        SIM[集群模拟器]
        ENV[Gym 环境]
        AGT[DQN / PPO 智能体]
        CST[拉格朗日约束]
        WL[负载加载器]
    end
    subgraph "契约层"
        IFACE[cloudrl.interfaces]
    end
    TRN --> IFACE
    EVAL --> IFACE
    SRV --> IFACE
    SIM -.-> IFACE
    ENV -.-> IFACE
    AGT -.-> IFACE
    CST -.-> IFACE
    WL -.-> IFACE
```

## 📊 图表与曲线

```mermaid
xychart-beta
    title "24 小时昼夜负载 vs. 活跃服务器数量"
    x-axis ["00h", "03h", "06h", "09h", "12h", "15h", "18h", "21h", "24h"]
    y-axis "归一化负载 / 活跃服务器" 0 --> 12
    bar [2, 1, 3, 7, 10, 9, 8, 5, 2]
    line [2, 2, 4, 8, 10, 9, 8, 5, 3]
```

```mermaid
xychart-beta
    title "训练过程中的 p95 延迟 (ms) 与成本指数收敛曲线"
    x-axis ["0k", "10k", "20k", "30k", "40k", "50k", "60k", "70k", "80k"]
    y-axis "p95 延迟 (ms) / 成本" 0 --> 320
    bar [280, 250, 225, 205, 190, 175, 168, 162, 158]
    line [295, 260, 230, 198, 185, 172, 165, 160, 155]
```

## 🚀 快速开始

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
uv run ruff check .
uv run mypy src/
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

## 🐳 Docker 部署

```bash
docker compose -f docker-compose.yml up -d --build
```

## 🤝 贡献与 📄 许可证

请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [LICENSE](LICENSE) (Apache 2.0)。
