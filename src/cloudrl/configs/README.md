# `cloudrl.configs`

**Layer:** Contracts (Phase 1). **Depends on:** `pydantic`, `pyyaml`.

This module handles all YAML configuration loading and validation.

## Features

- **Strict Validation:** `extra="forbid"` ensures typos in YAML keys fail immediately.
- **Type Safety:** All configs are parsed into Pydantic v2 models, meaning you get IDE autocompletion and type checking.
- **Environment Interpolation:** YAML files can reference environment variables using `${VAR_NAME}` syntax, keeping secrets out of version control.

## Usage

```python
from cloudrl.configs import load_yaml_config, TrainingConfig

config = load_yaml_config("configs/training/ppo_default.yaml", TrainingConfig)
print(config.total_steps)