"""Tests for cloudrl.interfaces.environment."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, SupportsFloat

import numpy as np
import pytest

from cloudrl.interfaces.environment import CloudEnvABC
from cloudrl.interfaces.types import RNG, ActionSpaceKind


class _DummyEnv(CloudEnvABC):
    def __init__(self) -> None:
        self._rng = RNG(np.random.default_rng(0), 0)

    def reset(
        self,
        *,
        seed: int | None = None,
        options: Mapping[str, Any] | None = None,
    ) -> tuple[np.ndarray, Mapping[str, Any]]:  # type: ignore[type-arg]
        return np.zeros(3, dtype=np.float32), {"episode_id": 0}

    def step(
        self,
        action: int | np.ndarray,  # type: ignore[type-arg]
    ) -> tuple[np.ndarray, SupportsFloat, bool, bool, Mapping[str, Any]]:  # type: ignore[type-arg]
        return np.zeros(3, dtype=np.float32), 1.0, False, False, {"cost": {"lat": 0.0}}

    def action_space_kind(self) -> ActionSpaceKind:
        return ActionSpaceKind.DISCRETE

    def observation_space_shape(self) -> tuple[int, ...]:
        return (3,)

    def rng(self) -> RNG:
        return self._rng

    @property
    def unwrapped_simulator_id(self) -> str:
        return "dummy"


def test_env_contract_roundtrip() -> None:
    env = _DummyEnv()
    obs, info = env.reset(seed=42)
    assert obs.shape == (3,)
    assert "episode_id" in info
    out = env.step(0)
    obs2, reward, term, trunc, info2 = out
    assert reward == 1.0
    assert not term and not trunc
    assert "cost" in info2
    assert env.action_space_kind() is ActionSpaceKind.DISCRETE
    assert env.observation_space_shape() == (3,)
    assert isinstance(env.rng(), RNG)
    assert env.unwrapped_simulator_id == "dummy"
    env.close()


def test_abstract_cannot_instantiate() -> None:
    with pytest.raises(TypeError):
        CloudEnvABC()  # type: ignore[abstract]
