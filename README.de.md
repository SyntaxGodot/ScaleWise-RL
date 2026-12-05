<div align="center">
  <h1>☁️ ScaleWise-RL</h1>
  <p><strong>Constraint-basiertes &amp; Multi-Agent Reinforcement Learning für Cloud-Autoscaling</strong></p>
  <p><em>Minimiert proaktiv Cloud-Kosten und Energieverbrauch bei mathematischer Einhaltung strenger SLAs.</em></p>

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

**🌍 Sprachen:**
[🇬🇧 English](README.md) · [🇫🇷 Français](README.fr.md) · [🇪🇸 Español](README.es.md) · **🇩🇪 Deutsch** · [🇨🇳 中文](README.zh.md) · [🇯🇵 日本語](README.ja.md) · [🇷🇺 Русский](README.ru.md)

---

## 📖 Überblick

**ScaleWise-RL** (`cloudrl`) ist eine produktionsreife Open-Source-RL-Plattform für **Cloud-Autoscaling, Job-Scheduling und Ressourcenzuweisung** in Cloud-Clustern und 5G-Netzen. Es formuliert Autoscaling als **Constrained Markov Decision Process (CMDP)**, um Kosten und Energie zu senken und SLAs (p95-Latenz &lt; 200 ms, Verfügbarkeit &ge; 99,9 %) einzuhalten.

## 🏗️ Architektur

```mermaid
graph TD
    subgraph "Anwendungsschicht"
        TRN[Trainingsschleife]
        EVAL[Evaluation]
        SRV[FastAPI Serving]
    end
    subgraph "Domänenschicht"
        SIM[Simulator]
        ENV[Gym-Umgebungen]
        AGT[DQN / PPO Agenten]
        CST[Lagrange-Constraints]
        WL[Workload-Loader]
    end
    subgraph "Vertragsschicht"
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

## 📊 Diagramme &amp; Kurven

```mermaid
xychart-beta
    title "24h Tageslast vs. Aktive Serverkapazität"
    x-axis ["00h", "03h", "06h", "09h", "12h", "15h", "18h", "21h", "24h"]
    y-axis "Last / Aktive Server" 0 --> 12
    bar [2, 1, 3, 7, 10, 9, 8, 5, 2]
    line [2, 2, 4, 8, 10, 9, 8, 5, 3]
```

```mermaid
xychart-beta
    title "p95-Latenz (ms) & Kostenindex im Training"
    x-axis ["0k", "10k", "20k", "30k", "40k", "50k", "60k", "70k", "80k"]
    y-axis "p95-Latenz (ms) / Kosten" 0 --> 320
    bar [280, 250, 225, 205, 190, 175, 168, 162, 158]
    line [295, 260, 230, 198, 185, 172, 165, 160, 155]
```

## 🚀 Schnellstart

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
uv run ruff check .
uv run mypy src/
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

## 🐳 Docker-Stack

```bash
docker compose -f docker-compose.yml up -d --build
```

## 🤝 Mitwirken &amp; 📄 Lizenz

Siehe [CONTRIBUTING.md](CONTRIBUTING.md) und [LICENSE](LICENSE) (Apache 2.0).
