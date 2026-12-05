"""Tests for cloudrl.interfaces.explainer."""

from __future__ import annotations

from typing import Any

import numpy as np
import pytest

from cloudrl.interfaces.explainer import ExplainerABC, Explanation


def test_explanation_valid() -> None:
    e = Explanation(
        method="shap",
        action=1,
        feature_attributions=np.array([0.1, -0.2], dtype=np.float32),
        feature_names=["f0", "f1"],
        summary="x",
    )
    assert e.method == "shap"


def test_explanation_rejects_2d() -> None:
    with pytest.raises(ValueError):
        Explanation(
            method="m",
            action=0,
            feature_attributions=np.zeros((2, 2), dtype=np.float32),
            feature_names=["a", "b"],
            summary="x",
        )


def test_explanation_rejects_misaligned_names() -> None:
    with pytest.raises(ValueError):
        Explanation(
            method="m",
            action=0,
            feature_attributions=np.zeros(3, dtype=np.float32),
            feature_names=["a"],
            summary="x",
        )


class _Expl(ExplainerABC):
    @property
    def method_name(self) -> str:
        return "dummy"

    def explain(self, agent: Any, observation: np.ndarray, *, top_k: int = 10) -> Explanation:  # type: ignore[type-arg]
        return Explanation(
            method="dummy",
            action=0,
            feature_attributions=np.zeros(observation.shape[0], dtype=np.float32),
            feature_names=[f"f{i}" for i in range(observation.shape[0])],
            summary="zero",
        )


def test_explainer() -> None:
    e = _Expl()
    assert e.method_name == "dummy"
    ex = e.explain(None, np.zeros(4, dtype=np.float32))
    assert len(ex.feature_names) == 4


def test_abstract_cannot_instantiate() -> None:
    with pytest.raises(TypeError):
        ExplainerABC()  # type: ignore[abstract]
