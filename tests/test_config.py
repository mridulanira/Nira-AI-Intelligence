"""Tests for core configuration."""

from src.core.config import get_settings


def test_get_settings():
    """Test settings loading."""
    settings = get_settings()

    assert settings.app_name == "Association AI Intelligence Engine"
    assert settings.api_port == 8000
    assert settings.llm_model == "llama2"


def test_settings_project_root():
    """Test project root path."""
    settings = get_settings()
    root = settings.project_root

    assert root.exists()
    assert (root / "src").exists()


def test_settings_data_dir():
    """Test data directory creation."""
    settings = get_settings()
    data_dir = settings.data_dir

    assert data_dir.exists()
    assert data_dir.is_dir()
