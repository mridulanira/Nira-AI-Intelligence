"""Utility functions for the Intelligence Engine."""

import hashlib
from pathlib import Path
from typing import List


def hash_file(file_path: Path) -> str:
    """Calculate SHA256 hash of a file.

    Args:
        file_path (Path): Path to file.

    Returns:
        str: Hex digest of file hash.
    """
    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)

    return sha256_hash.hexdigest()


def clean_text(text: str) -> str:
    """Clean and normalize text content.

    Args:
        text (str): Raw text.

    Returns:
        str: Cleaned text.
    """
    # Remove extra whitespace
    text = " ".join(text.split())

    # Remove special characters that might cause issues
    text = text.replace("\x00", "")

    return text.strip()


def chunk_list(items: List, chunk_size: int) -> List[List]:
    """Split a list into chunks of specified size.

    Args:
        items (List): List to chunk.
        chunk_size (int): Size of each chunk.

    Returns:
        List[List]: List of chunks.
    """
    return [items[i : i + chunk_size] for i in range(0, len(items), chunk_size)]
