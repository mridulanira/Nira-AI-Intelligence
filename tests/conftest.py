"""Test configuration and fixtures."""

import pytest
from pathlib import Path


@pytest.fixture
def test_pdf_path() -> Path:
    """Provide path to test PDF.

    Returns:
        Path: Path to test PDF file.
    """
    return Path(__file__).parent / "fixtures" / "sample.pdf"


@pytest.fixture
def test_data_dir() -> Path:
    """Provide test data directory.

    Returns:
        Path: Test data directory path.
    """
    return Path(__file__).parent / "fixtures"
