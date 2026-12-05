"""Tests for YAML loader."""
from typing import Any
import os
import pytest
from cloudrl.configs.loader import load_yaml_config
from cloudrl.configs.base import BaseConfig


class DummyConfig(BaseConfig):
    name: str
    port: Any


def test_load_yaml(tmp_path: str) -> None:
    file_path = os.path.join(tmp_path, "test.yaml")
    with open(file_path, "w") as f:
        f.write("name: test_service\nport: 8080\n")
        
    config = load_yaml_config(file_path, DummyConfig)
    assert config.name == "test_service"
    assert str(config.port) == '8080'


def test_env_interpolation(tmp_path: str, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MY_PORT", "9090")
    file_path = os.path.join(tmp_path, "test.yaml")
    with open(file_path, "w") as f:
        f.write("name: test\nport: ${MY_PORT}\n")
        
    config = load_yaml_config(file_path, DummyConfig)
    assert str(config.port) == '9090'


def test_missing_env_var(tmp_path: str) -> None:
    file_path = os.path.join(tmp_path, "test.yaml")
    with open(file_path, "w") as f:
        f.write("name: test\nport: ${MISSING_VAR}\n")
        
    with pytest.raises(ValueError, match="Environment variable 'MISSING_VAR' not set"):
        load_yaml_config(file_path, DummyConfig)