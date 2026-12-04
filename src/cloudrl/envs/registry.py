"""Registry for creating environments from strings."""

from __future__ import annotations

from typing import Any

from cloudrl.envs.base import CloudEnv


def make_env(env_id: str, **kwargs: Any) -> CloudEnv:
    """Factory function to create environments by name.
    
    Args:
        env_id: The environment identifier (e.g., "SmallCluster-v0").
        **kwargs: Extra arguments passed to the environment constructor.
        
    Returns:
        An instance of CloudEnv.
        
    Raises:
        ValueError: If the env_id is unknown.
    """
    if env_id == "SmallCluster-v0":
        return CloudEnv(num_servers=10, max_steps=24, **kwargs)
    elif env_id == "MediumCluster-v0":
        return CloudEnv(num_servers=100, max_steps=48, **kwargs)
    elif env_id == "LargeCluster-v0":
        return CloudEnv(num_servers=1000, max_steps=168, **kwargs)
    else:
        raise ValueError(f"Unknown environment ID: {env_id}")