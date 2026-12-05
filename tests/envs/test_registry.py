"""Tests for the env registry."""

import pytest

from cloudrl.envs.registry import make_env


def test_make_env() -> None:
    env = make_env("SmallCluster-v0")
    assert env.num_servers == 10


def test_invalid_env() -> None:
    with pytest.raises(ValueError):
        make_env("Unknown-v0")
