"""Tests for PyTorch seeding."""

import torch
import pytest

from cloudrl.seeding.torch_seed import set_torch_seed


def test_torch_seed() -> None:
    set_torch_seed(10)
    val1 = torch.randn(1).item()
    
    set_torch_seed(10)
    val2 = torch.randn(1).item()
    
    assert val1 == val2


def test_negative_seed() -> None:
    with pytest.raises(ValueError):
        set_torch_seed(-1)