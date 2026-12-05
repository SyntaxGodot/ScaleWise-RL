"""Tests for cloudrl.interfaces.agent."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

import numpy as np
import pytest
import torch

from cloudrl.interfaces.agent import ActResult, AgentABC, UpdateStats
from cloudrl.interfaces.types import AgentId


def test_act_result_defaults() -> None:
    r = ActResult(action=0)
    assert r.log_prob is None
    assert r.value is None
    assert r.extras == {}


def test_update_stats_extra() -> None:
    s = UpdateStats(policy_loss=1.0, value_loss=2.0, entropy=0.1, extra={"lam": 0.5})
    assert s.extra["lam"] == 0.5


class _DummyAgent(AgentABC):
    def __init__(self) -> None:
        self._id = AgentId("a0")

    @property
    def agent_id(self) -> AgentId:
        return self._id

    @property
    def rng_seed(self) -> int:
        return 0

    def act(self, observation: np.ndarray, *, deterministic: bool = False) -> ActResult:  # type: ignore[type-arg]
        return ActResult(action=0)

    def update(self, batch: Mapping[str, np.ndarray]) -> UpdateStats:  # type: ignore[type-arg]
        return UpdateStats(0.0, 0.0, 0.0)

    def state_dict(self) -> Mapping[str, Any]:
        return {}

    def load_state_dict(self, state: Mapping[str, Any]) -> None:
        return None

    def to(self, device: torch.device | str) -> AgentABC:
        return self


def test_dummy_agent_lifecycle() -> None:
    a = _DummyAgent()
    assert a.agent_id == "a0"
    assert a.rng_seed == 0
    res = a.act(np.zeros(4, dtype=np.float32))
    assert res.action == 0
    st = a.update({"obs": np.zeros((1, 4), dtype=np.float32)})
    assert isinstance(st, UpdateStats)
    assert a.state_dict() == {}
    a.load_state_dict({})
    assert a.to("cpu") is a
    a.train()
    a.eval()


def test_abstract_cannot_instantiate() -> None:
    with pytest.raises(TypeError):
        AgentABC()  # type: ignore[abstract]
