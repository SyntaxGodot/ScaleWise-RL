"""Tests for cloudrl.interfaces.trainer."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

import numpy as np
import pytest
import torch

from cloudrl.interfaces.agent import ActResult, AgentABC, UpdateStats
from cloudrl.interfaces.trainer import (
    TrainerABC,
    TrainingConfigProtocol,
    TrainResult,
)
from cloudrl.interfaces.types import AgentId


class _Cfg:
    total_steps = 10
    eval_interval = 5
    checkpoint_interval = 5
    seed = 0
    experiment_name = "test"


def test_training_config_protocol() -> None:
    assert isinstance(_Cfg(), TrainingConfigProtocol)


class _Agent(AgentABC):
    @property
    def agent_id(self) -> AgentId:
        return AgentId("a")

    @property
    def rng_seed(self) -> int:
        return 0

    def act(self, observation: np.ndarray, *, deterministic: bool = False) -> ActResult:  # type: ignore[type-arg]
        return ActResult(0)

    def update(self, batch: Mapping[str, np.ndarray]) -> UpdateStats:  # type: ignore[type-arg]
        return UpdateStats(0.0, 0.0, 0.0)

    def state_dict(self) -> Mapping[str, Any]:
        return {}

    def load_state_dict(self, state: Mapping[str, Any]) -> None:
        return None

    def to(self, device: torch.device | str) -> AgentABC:
        return self


class _Trainer(TrainerABC):
    def __init__(self) -> None:
        self._agent = _Agent()

    def setup(self) -> None:
        return None

    def run(self) -> TrainResult:
        return TrainResult(1, 1, 0.0, "/tmp/x.pt")

    def step(self) -> UpdateStats | None:
        return None

    def save_checkpoint(self, path: str) -> None:
        return None

    def load_checkpoint(self, path: str) -> None:
        return None

    @property
    def agent(self) -> AgentABC:
        return self._agent


def test_trainer_lifecycle() -> None:
    t = _Trainer()
    t.setup()
    r = t.run()
    assert r.total_steps == 1
    assert t.step() is None
    t.save_checkpoint("/tmp/x")
    t.load_checkpoint("/tmp/x")
    assert t.agent.agent_id == "a"
    t.teardown()
    assert t.metrics() == {}


def test_abstract_cannot_instantiate() -> None:
    with pytest.raises(TypeError):
        TrainerABC()  # type: ignore[abstract]
