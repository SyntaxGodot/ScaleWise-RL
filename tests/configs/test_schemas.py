
import pytest
from pydantic import ValidationError

from cloudrl.configs.env import EnvConfig, ObservationConfig, SLAConfig
from cloudrl.configs.agent import AgentConfig, NetworkConfig, AgentType


def test_valid_env_config() -> None:
    config = EnvConfig(
        name="test_env",
        observation=ObservationConfig(),
        sla=SLAConfig()
    )
    assert config.name == "test_env"


def test_invalid_env_config() -> None:
    with pytest.raises(ValidationError):
        EnvConfig(
            name="test_env",
            observation=ObservationConfig(),
            sla=SLAConfig(p95_latency_ms=-10)  # Must be > 0
        )


def test_agent_config() -> None:
    config = AgentConfig(
        type=AgentType.PPO,
        network=NetworkConfig()
    )
    assert config.learning_rate == 3e-4