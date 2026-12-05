"""Context variable propagation for request and run IDs.

Uses `contextvars` so that async tasks and threads inherit the same context
without explicit threading of parameters through every function call.
"""

from __future__ import annotations

import uuid
from collections.abc import Mapping
from contextvars import ContextVar
from typing import Any

_run_id: ContextVar[str | None] = ContextVar("run_id", default=None)
_episode_id: ContextVar[int | None] = ContextVar("episode_id", default=None)
_step_id: ContextVar[int | None] = ContextVar("step_id", default=None)


def generate_run_id() -> str:
    """Generate a new unique run ID."""
    return str(uuid.uuid4())


def set_run_context(
    run_id: str | None = None,
    episode_id: int | None = None,
    step_id: int | None = None,
) -> None:
    """Set the current execution context.

    Args:
        run_id: The training or evaluation run identifier.
        episode_id: The current episode number.
        step_id: The current step within the episode.
    """
    if run_id is not None:
        _run_id.set(run_id)
    if episode_id is not None:
        _episode_id.set(episode_id)
    if step_id is not None:
        _step_id.set(step_id)


def clear_run_context() -> None:
    """Clear all context variables (e.g., at the end of a run)."""
    _run_id.set(None)
    _episode_id.set(None)
    _step_id.set(None)


def get_context() -> Mapping[str, Any]:
    """Get the current context as a dictionary.

    Returns:
        A mapping of active context keys to their values.
    """
    ctx: dict[str, Any] = {}
    if (r := _run_id.get()) is not None:
        ctx["run_id"] = r
    if (e := _episode_id.get()) is not None:
        ctx["episode_id"] = e
    if (s := _step_id.get()) is not None:
        ctx["step_id"] = s
    return ctx
