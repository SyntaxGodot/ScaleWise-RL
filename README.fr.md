<div align="center">
  <h1>☁️ ScaleWise-RL</h1>
  <p><strong>Apprentissage par Renforcement Contraint &amp; Multi-Agent pour l'Autoscaling Cloud</strong></p>
  <p><em>Minimisez de manière proactive les coûts et la consommation d'énergie tout en garantissant mathématiquement le respect des SLA.</em></p>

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
    <a href="#-aperçu">Aperçu</a> •
    <a href="#-architecture">Architecture</a> •
    <a href="#-graphiques--courbes">Graphiques &amp; Courbes</a> •
    <a href="#-démarrage-rapide">Démarrage rapide</a> •
    <a href="#-stack-docker">Docker</a> •
    <a href="#-structure-du-projet">Structure</a> •
    <a href="#-contribuer">Contribuer</a>
  </p>
</div>

---

**🌍 Langues :**
[🇬🇧 English](README.md) · **🇫🇷 Français** · [🇪🇸 Español](README.es.md) · [🇩🇪 Deutsch](README.de.md) · [🇨🇳 中文](README.zh.md) · [🇯🇵 日本語](README.ja.md) · [🇷🇺 Русский](README.ru.md)

---

## 📖 Aperçu

**ScaleWise-RL** (`cloudrl`) est une plateforme open-source d'Apprentissage par Renforcement de niveau production, conçue pour **l'autoscaling cloud, l'ordonnancement des tâches et l'allocation de ressources** dans les clusters cloud et les réseaux 5G.

Les autoscaleurs traditionnels basés sur des seuils statiques réagissent *après* la dégradation de la latence. ScaleWise-RL modélise l'autoscaling comme un **Processus de Décision Markovien Contraint (CMDP)** pour optimiser proactivement les coûts et l'énergie tout en maintenant les violations de SLA (latence p95 &lt; 200 ms, disponibilité &ge; 99,9 %) dans le budget autorisé.

| Capacité | Autoscaler à seuils statiques | ScaleWise-RL (RL Contraint) |
|---|---|---|
| **Moment de décision** | Réactif (après les pics CPU/latence) | Proactif (apprend les tendances de trafic) |
| **Garanties SLA** | Seuils statiques au mieux | Pénalité lagrangienne dynamique ($\lambda$) |
| **Coût &amp; Énergie** | Règles approximatives | Optimise conjointement coût serveur &amp; énergie DVFS |
| **Architecture** | Scripts fortement couplés | Architecture hexagonale Ports &amp; Adaptateurs (`cloudrl.interfaces`) |

### ✨ Fonctionnalités clés

- **RL Contraint** : Mises à jour du multiplicateur de Lagrange (`LagrangianConstraint`) pour respecter strictement les budgets SLA.
- **Architecture Hexagonale** : Séparation nette entre les ports (`cloudrl.interfaces`), les adaptateurs métier et les services d'entraînement/serving.
- **Simulateur de cluster** : Modélise la mise à l'échelle des serveurs, l'utilisation, la consommation DVFS et les violations SLA.
- **Charges réelles &amp; synthétiques** : Chargeur Google Cluster Trace et générateurs Poisson / diurnes.
- **API d'inférence en production** : Service FastAPI avec métriques Prometheus (`/predict`, `/health`) et stack Docker Compose (Postgres, Redis, MLflow).
- **Qualité logicielle stricte** : Typé `mypy --strict`, formaté avec `ruff` et testé avec `pytest`.

---

## 🏗️ Architecture

```mermaid
graph TD
    subgraph "Couche Application (Services)"
        TRN[Boucle d'entraînement]
        EVAL[Évaluation]
        SRV[API FastAPI]
        DASH[Tableau de bord]
    end

    subgraph "Couche Domaine (Adaptateurs)"
        SIM[Simulateur de Cluster]
        ENV[Environnements Gym]
        AGT[Agents DQN / PPO]
        CST[Contraintes Lagrangiennes]
        WL[Chargeurs de Traces]
    end

    subgraph "Couche Contrat (Ports)"
        IFACE[cloudrl.interfaces]
        CFG[Configs Pydantic]
    end

    subgraph "Couche Plateforme"
        LOG[Logs Structurés]
        ERR[Erreurs Typées]
        SEED[Graines Déterministes]
        OBS[Métriques Prometheus]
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

### 🔄 Flux de données (Entraînement &amp; Inférence)

```mermaid
sequenceDiagram
    autonumber
    participant T as Entraîneur / Serving
    participant E as Environnement
    participant S as Simulateur
    participant A as Agent RL
    participant C as Contrainte

    T->>E: reset()
    E->>S: reset()
    S-->>E: ClusterState
    E-->>T: Observation

    loop Chaque étape
        T->>A: act(observation)
        A-->>T: Action (Réduire / Neutre / Augmenter)

        T->>E: step(action)
        E->>S: step(action)
        S-->>E: Nouvel état + Énergie + Latence
        E-->>T: Observation, Récompense, Coût

        T->>C: evaluate(cost)
        C-->>T: Pénalité (Lambda)

        T->>A: update(batch)
        Note over A: Mise à jour des poids<br/>avec récompense modifiée (R - λC)
    end
```

---

## 📊 Graphiques &amp; Courbes

> *Courbes illustratives montrant le comportement attendu de la charge diurne, de la convergence Lagrangienne et de la topologie de serving.*

### 1. Charge diurne vs. Capacité proactive (Cycle 24h)

```mermaid
xychart-beta
    title "Charge diurne 24h vs. Serveurs actifs"
    x-axis ["00h", "03h", "06h", "09h", "12h", "15h", "18h", "21h", "24h"]
    y-axis "Charge normalisée / Serveurs actifs" 0 --> 12
    bar [2, 1, 3, 7, 10, 9, 8, 5, 2]
    line [2, 2, 4, 8, 10, 9, 8, 5, 3]
```

### 2. Convergence du RL Contraint (Latence p95 &amp; Coût)

```mermaid
xychart-beta
    title "Latence p95 (ms) & Indice de coût au fil de l'entraînement"
    x-axis ["0k", "10k", "20k", "30k", "40k", "50k", "60k", "70k", "80k"]
    y-axis "Latence p95 (ms) / Coût" 0 --> 320
    bar [280, 250, 225, 205, 190, 175, 168, 162, 158]
    line [295, 260, 230, 198, 185, 172, 165, 160, 155]
```

### 3. Pipeline de Serving &amp; Observabilité

```mermaid
flowchart LR
    C[Client / Cluster] -->|POST /predict| API[Inférence FastAPI]
    API -->|Observation| POL[Politique PPO / DQN]
    POL -->|Action| API
    API -->|Métriques| PROM[Prometheus /metrics]
    API -->|Cache| RED[(Redis)]
    TRN[Entraîneur] -->|Logs &amp; Artefacts| MLF[MLflow Tracking]
    MLF -->|Stockage| PG[(PostgreSQL)]
```

---

## 🚀 Démarrage rapide

```bash
git clone https://github.com/SyntaxGodot/ScaleWise-RL.git
cd ScaleWise-RL
uv sync --all-extras
```

### Vérifications &amp; Tests

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy src/
uv run pytest tests/ -q
```

### Entraîner un agent

```bash
uv run python scripts/train.py --config configs/tranining/ppo_default.yaml --agent ppo
```

### Lancer l'API FastAPI

```bash
uv run python scripts/serve.py
```

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"observation": [0.5, 0.5, 0.5, 1.0, 1.0, 1.0, 0.0]}'
```

---

## 🐳 Stack Docker

```bash
docker compose -f docker-compose.yml up -d --build
```

| Service | Port | Description |
|---|---|---|
| `api` | `8000` | Service d'inférence FastAPI (`infra/docker/Dockerfile.serve`) |
| `mlflow` | `5000` | Serveur de suivi MLflow |
| `postgres` | `5432` | Base PostgreSQL 15 |
| `redis` | `6379` | Cache Redis 7 |

---

## 📂 Structure du projet

```text
ScaleWise-RL/
├── .github/                 # Workflows CI/CD, templates, CODEOWNERS
├── configs/                 # Configurations YAML pour agents & entraînement
├── docs/                    # Documentation MkDocs Material
├── infra/                   # Dockerfiles, Helm, Prometheus, Compose
├── notebooks/               # Notebooks Jupyter d'exploration
├── scripts/                 # Scripts CLI (train, serve, download_traces)
├── src/cloudrl/             # Package Python principal
├── tests/                   # Tests unitaires & d'intégration
├── docker-compose.yml       # Stack locale multi-services
├── mkdocs.yml               # Configuration MkDocs
└── pyproject.toml           # Dépendances, Ruff, Mypy et Pytest
```

---

## 🤝 Contribuer

Les contributions sont les bienvenues ! Consultez le [Guide de contribution](CONTRIBUTING.md) et le [Code de conduite](CODE_OF_CONDUCT.md).

---

## 📄 Licence

Distribué sous licence Apache 2.0. Voir [LICENSE](LICENSE) pour plus d'informations.

<div align="center">
  <sub>Conçu avec ❤️ pour la communauté Open Source Cloud &amp; ML.</sub>
</div>
