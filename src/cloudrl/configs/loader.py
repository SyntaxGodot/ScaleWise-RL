"""YAML loader with environment variable interpolation."""

from __future__ import annotations

import os
import re
from typing import Any

import yaml
from pydantic import BaseModel


_ENV_VAR_PATTERN = re.compile(r"\$\{([^}]+)\}")


def _interpolate_env_vars(value: Any) -> Any:
    """Recursively interpolate ${VAR} in strings."""
    if isinstance(value, str):
        def replacer(match: re.Match[str]) -> str:
            env_var = match.group(1)
            if env_var not in os.environ:
                raise ValueError(f"Environment variable '{env_var}' not set")
            return os.environ[env_var]
        return _ENV_VAR_PATTERN.sub(replacer, value)
    elif isinstance(value, dict):
        return {k: _interpolate_env_vars(v) for k, v in value.items()}
    elif isinstance(value, list):
        return [_interpolate_env_vars(v) for v in value]
    return value


def load_yaml_config(path: str, schema: type[BaseModel]) -> Any:
    """Load a YAML file and validate it against a Pydantic schema.
    
    Args:
        path: Path to the YAML file.
        schema: The Pydantic model to validate against.
        
    Returns:
        An instance of the validated schema.
    """
    with open(path, "r") as f:
        raw_data = yaml.safe_load(f)
        
    interpolated = _interpolate_env_vars(raw_data)
    return schema.model_validate(interpolated)