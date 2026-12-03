"""Tests for context propagation."""

from cloudrl.logging.context import (
    set_run_context, clear_run_context, get_context, generate_run_id
)


def test_set_and_get_context() -> None:
    clear_run_context()
    assert get_context() == {}

    set_run_context(run_id="test-run", episode_id=5)
    ctx = get_context()
    assert ctx["run_id"] == "test-run"
    assert ctx["episode_id"] == 5
    assert "step_id" not in ctx

    clear_run_context()
    assert get_context() == {}


def test_generate_run_id() -> None:
    id1 = generate_run_id()
    id2 = generate_run_id()
    assert id1 != id2
    assert len(id1) == 36  # UUID4 length