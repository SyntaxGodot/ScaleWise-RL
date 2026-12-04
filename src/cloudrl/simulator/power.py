"""DVFS (Dynamic Voltage and Frequency Scaling) power models."""

from __future__ import annotations


def calculate_power(utilization: float, idle_watts: float = 100.0, max_watts: float = 400.0) -> float:
    """Calculate instantaneous power draw based on CPU utilization.
    
    Uses a linear model commonly used in cloud energy research:
    P(u) = P_idle + (P_max - P_idle) * u
    
    Args:
        utilization: CPU utilization fraction (0.0 to 1.0).
        idle_watts: Power draw at 0% utilization.
        max_watts: Power draw at 100% utilization.
        
    Returns:
        Power draw in Watts.
    """
    if not 0.0 <= utilization <= 1.0:
        raise ValueError("utilization must be between 0 and 1")
    
    return idle_watts + (max_watts - idle_watts) * utilization