"""Tests for cloudrl.interfaces.baseline."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

import numpy as np
import pytest

from cloudrl.interfaces.baseline import BaselinePolicyABC


class _Threshold(BaselinePolicyABC):
    @property
    def name(self) -> str:
        return "threshold"

    def reset(self) -> None:
        return None

    def act(self, observation: np.ndarray) -> int:  # type: ignore[type-arg]
        return int(observation.mean() > 0.5)

    def config(self) -> Mapping[str, Any]:
        return {"threshold": 0.5}


def test_threshold_baseline() -> None:
    b = _Threshold()
    assert b.name == "threshold"
    b.reset()
    assert b.act(np.array([0.0, 0.0], dtype=np.float32)) == 0
    assert b.act(np.array([1.0, 1.0], dtype=np.float32)) == 1
    assert b.config()["threshold"] == 0.5
    assert b.state_dict() == {}


def test_abstract_cannot_instantiate() -> None:
    with pytest.raises(TypeError):
        BaselinePolicyABC()  # type: ignore[abstract]
