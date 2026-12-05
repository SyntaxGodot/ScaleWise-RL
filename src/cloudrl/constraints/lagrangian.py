"""Lagrangian constraint for safe RL."""

from __future__ import annotations

from typing import Any, Mapping

from cloudrl.interfaces.constraint import ConstraintABC, ConstraintSignal


class LagrangianConstraint(ConstraintABC):
    """Updates a Lagrange multiplier (lambda) based on constraint violations.
    
    If the agent violates the SLA, lambda increases (penalty grows).
    If the agent is safe, lambda decays back to zero.
    """

    def __init__(
        self,
        constraint_name: str = "sla_violation",
        budget: float = 0.0,
        lr_lambda: float = 0.01,
        lambda_init: float = 0.0,
    ) -> None:
        """Initialize the constraint.
        
        Args:
            constraint_name: The key in `info["cost"]` to monitor.
            budget: The maximum allowed average violation rate.
            lr_lambda: The learning rate for the multiplier.
            lambda_init: Initial multiplier value.
        """
        self.constraint_name = constraint_name
        self.budget = budget
        self.lr_lambda = lr_lambda
        
        self._lambda = lambda_init
        self._episode_cost = 0.0
        self._step_count = 0

    @property
    def name(self) -> str:
        return f"Lagrangian_{self.constraint_name}"

    @property
    def multipliers(self) -> Mapping[str, float]:
        return {self.constraint_name: self._lambda}

    def evaluate(self, per_constraint_cost: Mapping[str, float]) -> ConstraintSignal:
        """Apply the current multiplier to the step cost."""
        cost = per_constraint_cost.get(self.constraint_name, 0.0)
        self._episode_cost += cost
        self._step_count += 1
        
        # Penalty = lambda * cost
        penalty = self._lambda * cost
        
        return ConstraintSignal(
            penalty=penalty,
            multipliers={self.constraint_name: self._lambda},
            per_constraint_cost={self.constraint_name: cost},
            per_constraint_budget={self.constraint_name: self.budget},
            violation=cost > 0,
            severity=2 if cost > 0 else 0
        )

    def update(self, signal: ConstraintSignal) -> None:
        """Update lambda using dual gradient ascent."""
        # Calculate average cost over the episode
        avg_cost = self._episode_cost / max(1, self._step_count)
        
        # Gradient ascent on lambda
        # If avg_cost > budget, lambda increases
        grad = avg_cost - self.budget
        self._lambda = max(0.0, self._lambda + self.lr_lambda * grad)

    def reset(self) -> None:
        """Reset episode accumulators."""
        self._episode_cost = 0.0
        self._step_count = 0

    def state_dict(self) -> Mapping[str, object]:
        return {"lambda": self._lambda}

    def load_state_dict(self, state: Mapping[str, object]) -> None:
        self._lambda = float(state.get("lambda", 0.0))  # type: ignore[arg-type]  # type: ignore[arg-type]