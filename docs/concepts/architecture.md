# Architecture

ScaleWise-RL follows a **Hexagonal (Ports and Adapters) Architecture**, decoupling core domain logic from external frameworks and infrastructure.

```mermaid
graph TD
    subgraph "Application Layer"
        TRN[Training Loop]
        EVAL[Evaluation]
        SRV[Serving API]
    end

    subgraph "Domain Layer"
        SIM[Cluster Simulator]
        ENV[Gym Environments]
        AGT[DQN / PPO Agents]
        CST[Lagrangian Constraints]
        WL[Workload Loaders]
    end

    subgraph "Contract Layer"
        IFACE[cloudrl.interfaces]
        CFG[Pydantic Configs]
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
