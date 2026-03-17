"""Initialize data directory and create sample documents."""

import os
from pathlib import Path

from src.core.config import get_settings


def init_project():
    """Initialize project directories and create sample files."""
    settings = get_settings()

    # Create necessary directories
    dirs = [
        settings.data_dir,
        settings.pdf_dir,
        settings.data_dir / "logs",
        settings.data_dir / "chromadb",
    ]

    for directory in dirs:
        directory.mkdir(parents=True, exist_ok=True)
        print(f"✓ Created directory: {directory}")

    # Create .env if it doesn't exist
    env_path = settings.project_root / ".env"
    if not env_path.exists():
        example_path = settings.project_root / ".env.example"
        if example_path.exists():
            import shutil
            shutil.copy(example_path, env_path)
            print(f"✓ Created .env from .env.example")

    print("\n✓ Project initialization complete!")
    print(f"✓ Data directory: {settings.data_dir}")
    print(f"✓ PDF directory: {settings.pdf_dir}")


if __name__ == "__main__":
    init_project()
