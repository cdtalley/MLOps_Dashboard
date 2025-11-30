"""File handling utilities."""

import os
from pathlib import Path
from typing import Optional


def ensure_directory(path: str) -> Path:
    """Ensure directory exists, create if not."""
    dir_path = Path(path)
    dir_path.mkdir(parents=True, exist_ok=True)
    return dir_path


def validate_file_path(file_path: str, extensions: Optional[list] = None) -> bool:
    """Validate that file exists and has correct extension."""
    path = Path(file_path)
    
    if not path.exists():
        return False
    
    if extensions:
        return path.suffix.lower() in [ext.lower() if ext.startswith('.') else f'.{ext.lower()}' for ext in extensions]
    
    return True


def get_file_size(file_path: str) -> int:
    """Get file size in bytes."""
    return Path(file_path).stat().st_size


def get_file_extension(file_path: str) -> str:
    """Get file extension."""
    return Path(file_path).suffix.lower()

