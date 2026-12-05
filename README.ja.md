<div align="center">
  <h1>☁️ ScaleWise-RL</h1>
  <p><strong>クラウドオートスケーリングのための制約付き・マルチエージェント強化学習プラットフォーム</strong></p>
  <p><em>厳格な SLA を数学的に保証しながら、クラウドリソースのコストと消費電力を先見的に最小化します。</em></p>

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

**🌍 言語:**
[🇬🇧 English](README.md) · [🇫🇷 Français](README.fr.md) · [🇪🇸 Español](README.es.md) · [🇩🇪 Deutsch](README.de.md) · [🇨🇳 中文](README.zh.md) · **🇯🇵 日本語** · [🇷🇺 Русский](README.ru.md)

---

## 📖 概要

**ScaleWise-RL** (`cloudrl`) は、クラウドクラスターおよび 5G ネットワークにおける**オートスケーリング、ジョブスケジューリング、リソース割り当て**のためのオープンソース強化学習 (RL) プラットフォームです。**制約付きマルコフ決定過程 (CMDP)** として定式化し、SLA（p95 レイテンシ &lt; 200 ms、可用性 &ge; 99.9%）を遵守しながらコストと電力を最小化します。

## 🏗️ アーキテクチャ

```mermaid
graph TD
    subgraph "アプリケーション層"
        TRN[トレーニングループ]
        EVAL[評価]
        SRV[FastAPI サービング]
    end
    subgraph "ドメイン層"
        SIM[シミュレーター]
        ENV[Gym 環境]
        AGT[DQN / PPO エージェント]
        CST[ラグランジュ制約]
        WL[ワークロードローダー]
    end
    subgraph "契約層"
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

## 📊 グラフ・曲線

```mermaid
xychart-beta
    title "24時間の日周負荷 vs. アクティブサーバー数"
    x-axis ["00h", "03h", "06h", "09h", "12h", "15h", "18h", "21h", "24h"]
    y-axis "正規化負荷 / サーバー数" 0 --> 12
    bar [2, 1, 3, 7, 10, 9, 8, 5, 2]
    line [2, 2, 4, 8, 10, 9, 8, 5, 3]
```

```mermaid
xychart-beta
    title "トレーニング経過に伴う p95 レイテンシ (ms) とコストの収束"
    x-axis ["0k", "10k", "20k", "30k", "40k", "50k", "60k", "70k", "80k"]
    y-axis "p95 レイテンシ (ms) / コスト" 0 --> 320
    bar [280, 250, 225, 205, 190, 175, 168, 162, 158]
    line [295, 260, 230, 198, 185, 172, 165, 160, 155]
```

## 🚀 クイックスタート

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
uv run ruff check .
uv run mypy src/
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

## 🐳 Docker スタック

```bash
docker compose -f docker-compose.yml up -d --build
```

## 🤝 コントリビューション・📄 ライセンス

[CONTRIBUTING.md](CONTRIBUTING.md) および [LICENSE](LICENSE)（Apache 2.0）をご覧ください。
