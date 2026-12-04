# CloudRL Dashboard

**Layer:** Edge (Phase 6). **Tech Stack:** React, TypeScript, Vite, TailwindCSS, Recharts.

This is the frontend for monitoring and interacting with CloudRL.

## Features

- **Live Cluster View**: Real-time CPU utilization and server status.
- **Training Runs**: Compare metrics (cost, SLA violations) across different experiments using MLflow API.
- **Inference Playground**: Input a state vector and see the agent's action.

## Getting Started

```bash
npm install
npm run dev