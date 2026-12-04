"""Safe file I/O helpers."""

from __future__ import annotations

import json
import os
import tempfile
from typing import Any


def atomic_write_json(path: str, data: Any) -> None:
    """Write JSON data to a file atomically.
    
    This prevents data corruption if the process crashes mid-write.
    It writes to a temporary file, then moves it to the final destination.
    
    Args:
        path: Destination file path.
        data: JSON-serializable object.
    """
    dirname = os.path.dirname(path)
    if dirname:
        os.makedirs(dirname, exist_ok=True)
        
    fd, temp_path = tempfile.mkstemp(dir=dirname, text=True)
    try:
        with os.fdopen(fd, "w") as f:
            json.dump(data, f, indent=2)
        os.replace(temp_path, path)
    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise


def read_json(path: str) -> Any:
    """Read a JSON file.
    
    Args:
        path: Path to the file.
        
    Returns:
        The parsed JSON object.
    """
    with open(path, "r") as f:
        return json.load(f)