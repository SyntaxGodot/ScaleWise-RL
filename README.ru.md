<div align="center">
  <h1>☁️ ScaleWise-RL</h1>
  <p><strong>Обучение с подкреплением с ограничениями и мультиагентным управлением для автомасштабирования в облаке</strong></p>
  <p><em>Проактивно минимизируйте затраты и энергопотребление при математическом соблюдении строгих SLA.</em></p>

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

**🌍 Языки:**
[🇬🇧 English](README.md) · [🇫🇷 Français](README.fr.md) · [🇪🇸 Español](README.es.md) · [🇩🇪 Deutsch](README.de.md) · [🇨🇳 中文](README.zh.md) · [🇯🇵 日本語](README.ja.md) · **🇷🇺 Русский**

---

## 📖 Обзор

**ScaleWise-RL** (`cloudrl`) — это платформа обучения с подкреплением с открытым исходным кодом для **автомасштабирования, планирования задач и распределения ресурсов** в облачных кластерах и сетях 5G. Задача формулируется как **CMDP (Constrained Markov Decision Process)** для оптимизации стоимости и энергии при строгом соблюдении SLA (задержка p95 &lt; 200 мс, доступность &ge; 99,9%).

## 🏗️ Архитектура

```mermaid
graph TD
    subgraph "Уровень приложений"
        TRN[Цикл обучения]
        EVAL[Оценка]
        SRV[API FastAPI]
    end
    subgraph "Уровень домена"
        SIM[Симулятор]
        ENV[Среды Gym]
        AGT[Агенты DQN / PPO]
        CST[Ограничения Лагранжа]
        WL[Загрузчики нагрузок]
    end
    subgraph "Уровень контрактов"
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

## 📊 Графики и кривые

```mermaid
xychart-beta
    title "Суточная нагрузка (24ч) vs. Активные серверы"
    x-axis ["00h", "03h", "06h", "09h", "12h", "15h", "18h", "21h", "24h"]
    y-axis "Нормализованная нагрузка / Серверы" 0 --> 12
    bar [2, 1, 3, 7, 10, 9, 8, 5, 2]
    line [2, 2, 4, 8, 10, 9, 8, 5, 3]
```

```mermaid
xychart-beta
    title "Задержка p95 (мс) и индекс стоимости в процессе обучения"
    x-axis ["0k", "10k", "20k", "30k", "40k", "50k", "60k", "70k", "80k"]
    y-axis "Задержка p95 (мс) / Стоимость" 0 --> 320
    bar [280, 250, 225, 205, 190, 175, 168, 162, 158]
    line [295, 260, 230, 198, 185, 172, 165, 160, 155]
```

## 🚀 Быстрый старт

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
uv run ruff check .
uv run mypy src/
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

## 🐳 Docker-стек

```bash
docker compose -f docker-compose.yml up -d --build
```

## 🤝 Участие и 📄 Лицензия

См. [CONTRIBUTING.md](CONTRIBUTING.md) и [LICENSE](LICENSE) (Apache 2.0).
