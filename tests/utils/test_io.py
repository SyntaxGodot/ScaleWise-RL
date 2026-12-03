"""Tests for IO utilities."""

import os
import json
from cloudrl.utils.io import atomic_write_json, read_json


def test_atomic_write_and_read(tmp_path: str) -> None:
    # tmp_path is a pytest fixture providing a temporary directory
    file_path = os.path.join(tmp_path, "test.json")
    data = {"key": "value"}
    
    atomic_write_json(file_path, data)
    assert os.path.exists(file_path)
    
    read_data = read_json(file_path)
    assert read_data == data