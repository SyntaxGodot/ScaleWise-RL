"""Metrics calculation for cloud environments."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np


@dataclass(frozen=True, slots=True)
class EpisodeMetrics:
    """Metrics collected from a single episode."""
    
    total_reward: float
    total_cost_usd: float
    total_energy_wh: float
    total_violations: int
    avg_utilization: float


class MetricsCalculator:
    """Aggregates step-level info into episode-level metrics."""

    @staticmethod
    def compute_episode_metrics(
        rewards: Sequence[float],
        costs: Sequence[float],
        energies: Sequence[float],
        violations: Sequence[int],
        utilizations: Sequence[float]
    ) -> EpisodeMetrics:
        """Calculate metrics for a single episode.
        
        Args:
            rewards: List of rewards per step.
            costs: List of dollar costs per step.
            energies: List of energy consumption (Wh) per step.
            violations: List of binary SLA violation flags per step.
            utilizations: List of average CPU utilization per step.
            
        Returns:
            An EpisodeMetrics object.
        """
        if not rewards:
            raise ValueError("Cannot compute metrics for empty episode")
            
        return EpisodeMetrics(
            total_reward=float(np.sum(rewards)),
            total_cost_usd=float(np.sum(costs)),
            total_energy_wh=float(np.sum(energies)),
            total_violations=int(np.sum(violations)),
            avg_utilization=float(np.mean(utilizations))
        )

    @staticmethod
    def aggregate_episodes(episodes: Sequence[EpisodeMetrics]) -> dict[str, float]:
        """Aggregate metrics across multiple episodes.
        
        Args:
            episodes: List of EpisodeMetrics.
            
        Returns:
            Dictionary of mean metrics.
        """
        if not episodes:
            return {}
            
        return {
            "mean_reward": float(np.mean([e.total_reward for e in episodes])),
            "mean_cost": float(np.mean([e.total_cost_usd for e in episodes])),
            "mean_energy": float(np.mean([e.total_energy_wh for e in episodes])),
            "mean_violations": float(np.mean([e.total_violations for e in episodes])),
            "mean_utilization": float(np.mean([e.avg_utilization for e in episodes])),
        }