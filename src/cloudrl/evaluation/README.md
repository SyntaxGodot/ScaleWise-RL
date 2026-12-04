# `cloudrl.evaluation`

**Layer:** Application (Phase 4). **Depends on:** `numpy`.

This module provides the tools to rigorously evaluate RL agents.

## Features

- **MetricsCalculator**: Extracts episode-level metrics from raw step data.
- **Bootstrap CI**: Calculates 95% confidence intervals for RL returns (which are rarely normally distributed).

## Usage

```python
from cloudrl.evaluation import bootstrap_ci

# Assuming `agent_returns` is a list of 50 episode returns
lower, upper = bootstrap_ci(agent_returns)
print(f"95% CI: [{lower:.2f}, {upper:.2f}]")