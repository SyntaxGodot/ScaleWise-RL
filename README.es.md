<div align="center">
  <h1>☁️ ScaleWise-RL</h1>
  <p><strong>Aprendizaje por Refuerzo Restringido y Multiagente para Autoescalado en la Nube</strong></p>
  <p><em>Minimiza proactivamente el coste y el consumo energético garantizando matemáticamente los SLA.</em></p>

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

  <p>
    <a href="#-descripción-general">Descripción</a> •
    <a href="#-arquitectura">Arquitectura</a> •
    <a href="#-gráficos-y-curvas">Gráficos y Curvas</a> •
    <a href="#-inicio-rápido">Inicio Rápido</a> •
    <a href="#-stack-docker">Docker</a> •
    <a href="#-estructura-del-proyecto">Estructura</a> •
    <a href="#-contribuir">Contribuir</a>
  </p>
</div>

---

**🌍 Idiomas:**
[🇬🇧 English](README.md) · [🇫🇷 Français](README.fr.md) · **🇪🇸 Español** · [🇩🇪 Deutsch](README.de.md) · [🇨🇳 中文](README.zh.md) · [🇯🇵 日本語](README.ja.md) · [🇷🇺 Русский](README.ru.md)

---

## 📖 Descripción general

**ScaleWise-RL** (`cloudrl`) es una plataforma de Aprendizaje por Refuerzo de código abierto para **autoescalado en la nube, planificación de trabajos y asignación de recursos** en clústeres cloud y redes 5G.

Los autoescaladores tradicionales basados en umbrales reaccionan *después* de que la latencia se degrade. ScaleWise-RL formula el autoescalado como un **CMDP (Constrained Markov Decision Process)** para optimizar coste y energía manteniendo los SLA (latencia p95 &lt; 200 ms, disponibilidad &ge; 99,9 %).

| Capacidad | Autoescalador por umbrales | ScaleWise-RL (RL Restringido) |
|---|---|---|
| **Momento de decisión** | Reactivo (tras picos de CPU/latencia) | Proactivo (aprende patrones de tráfico) |
| **Garantías SLA** | Umbrales estáticos | Penalización lagrangiana dinámica ($\lambda$) |
| **Coste y Energía** | Reglas simples | Optimiza coste de servidores y energía DVFS |
| **Arquitectura** | Scripts acoplados | Puertos y Adaptadores (`cloudrl.interfaces`) |

---

## 🏗️ Arquitectura

```mermaid
graph TD
    subgraph "Capa de Aplicación"
        TRN[Bucle de Entrenamiento]
        EVAL[Evaluación]
        SRV[API FastAPI]
        DASH[Panel]
    end
    subgraph "Capa de Dominio"
        SIM[Simulador]
        ENV[Entornos Gym]
        AGT[Agentes DQN / PPO]
        CST[Restricciones Lagrangianas]
        WL[Cargadores de Trazas]
    end
    subgraph "Capa de Contrato"
        IFACE[cloudrl.interfaces]
        CFG[Configs Pydantic]
    end
    TRN --> IFACE
    EVAL --> IFACE
    SRV --> IFACE
    SIM -.-> IFACE
    ENV -.-> IFACE
    AGT -.-> IFACE
    CST -.-> IFACE
    WL -.-> IFACE
    SRV --> DASH
```

---

## 📊 Gráficos y Curvas

### 1. Carga diurna vs. Escalado proactivo (Ciclo 24h)

```mermaid
xychart-beta
    title "Carga diurna 24h vs. Servidores activos"
    x-axis ["00h", "03h", "06h", "09h", "12h", "15h", "18h", "21h", "24h"]
    y-axis "Carga normalizada / Servidores activos" 0 --> 12
    bar [2, 1, 3, 7, 10, 9, 8, 5, 2]
    line [2, 2, 4, 8, 10, 9, 8, 5, 3]
```

### 2. Convergencia de RL Restringido (Latencia p95 y Coste)

```mermaid
xychart-beta
    title "Latencia p95 (ms) e Índice de coste durante el entrenamiento"
    x-axis ["0k", "10k", "20k", "30k", "40k", "50k", "60k", "70k", "80k"]
    y-axis "Latencia p95 (ms) / Coste" 0 --> 320
    bar [280, 250, 225, 205, 190, 175, 168, 162, 158]
    line [295, 260, 230, 198, 185, 172, 165, 160, 155]
```

### 3. Pipeline de Servicio y Observabilidad

```mermaid
flowchart LR
    C[Cliente / Clúster] -->|POST /predict| API[Inferencia FastAPI]
    API -->|Observación| POL[Política PPO / DQN]
    POL -->|Acción| API
    API -->|Métricas| PROM[Prometheus /metrics]
    API -->|Caché| RED[(Redis)]
    TRN[Entrenador] -->|Logs y Artefactos| MLF[MLflow]
    MLF -->|Almacenamiento| PG[(PostgreSQL)]
```

---

## 🚀 Inicio rápido

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
uv run ruff check .
uv run mypy src/
uv run pytest tests/ -q
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

## 🐳 Stack Docker

```bash
docker compose -f docker-compose.yml up -d --build
```

## 📂 Estructura del proyecto

Consulta el árbol completo en [README.md](README.md#-project-structure).

## 🤝 Contribuir

Lee la [Guía de Contribución](CONTRIBUTING.md) y el [Código de Conducta](CODE_OF_CONDUCT.md).

## 📄 Licencia

Licencia Apache 2.0. Consulta [LICENSE](LICENSE).
