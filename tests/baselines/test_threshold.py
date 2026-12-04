"""Tests for the threshold autoscaler."""

import numpy as np
from cloudrl.baselines.threshold import ThresholdAutoscaler


def test_threshold_scale_up() -> None:
    scaler = ThresholdAutoscaler(upper_threshold=0.8)
    
    # 5 servers: CPU util = 0.9, all active, time=0
    obs = np.array([0.9, 0.9, 0.9, 0.9, 0.9, 
                    1.0, 1.0, 1.0, 1.0, 1.0, 
                    0.0], dtype=np.float32)
                    
    assert scaler.act(obs) == 2  # Scale up


def test_threshold_scale_down() -> None:
    scaler = ThresholdAutoscaler(lower_threshold=0.3)
    
    # 5 servers: CPU util = 0.1
    obs = np.array([0.1, 0.1, 0.1, 0.1, 0.1, 
                    1.0, 1.0, 1.0, 1.0, 1.0, 
                    0.0], dtype=np.float32)
                    
    assert scaler.act(obs) == 0  # Scale down