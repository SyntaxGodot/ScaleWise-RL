# `cloudrl.baselines`

**Layer:** Domain (Phase 3). **Depends on:** `numpy`.

This module contains non-RL heuristics used as comparison points for the RL agents.

## Available Baselines

- **ThresholdAutoscaler**: Scales up if average CPU > 80%, scales down if < 30%.