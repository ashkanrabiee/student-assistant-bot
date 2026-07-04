"""File handling utilities."""

import hashlib
import os
from pathlib import Path

from bot.config import get_settings


def get_user_dir(user_id: int) -> Path:
    """Get or create user-specific upload directory."""
    settings = get_settings()
    user_dir = settings.upload_path / str(user_id)
    user_dir.mkdir(parents=True, exist_ok=True)
    return user_dir


def save_file(user_id: int, file_name: str, content: bytes) -> str:
    """Save uploaded file and return the file path."""
    user_dir = get_user_dir(user_id)
    # Add hash prefix to avoid collisions
    file_hash = hashlib.md5(content).hexdigest()[:8]
    safe_name = f"{file_hash}_{file_name}"
    file_path = user_dir / safe_name
    file_path.write_bytes(content)
    return str(file_path)


def delete_file(file_path: str) -> bool:
    """Delete a file."""
    try:
        path = Path(file_path)
        if path.exists():
            path.unlink()
            return True
        return False
    except OSError:
        return False


def get_file_size_mb(file_path: str) -> float:
    """Get file size in megabytes."""
    return os.path.getsize(file_path) / (1024 * 1024)


def is_pdf(file_name: str) -> bool:
    """Check if file is a PDF."""
    return file_name.lower().endswith(".pdf")
