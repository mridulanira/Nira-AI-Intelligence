"""Logging configuration using loguru."""

import sys
from pathlib import Path

from loguru import logger

from src.core.config import get_settings


def setup_logger() -> None:
    """Configure loguru logger with file and console output."""
    settings = get_settings()

    # Remove default handler
    logger.remove()

    # Add console handler
    logger.add(
        sink=sys.stderr,
        format="<level>{time:YYYY-MM-DD HH:mm:ss}</level> | <level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
        "<level>{message}</level>",
        level=settings.log_level,
        colorize=True,
    )

    # Add file handler
    log_dir = settings.data_dir / "logs"
    log_dir.mkdir(exist_ok=True)

    logger.add(
        sink=str(log_dir / "association_ai.log"),
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        level=settings.log_level,
        rotation="500 MB",
        retention="10 days",
    )

    logger.info(f"Logger initialized - Level: {settings.log_level}")


def get_logger():
    """Get configured logger instance.

    Returns:
        Logger: The loguru logger instance.
    """
    return logger
