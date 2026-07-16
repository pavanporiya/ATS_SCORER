"""
Logging configuration for the application.

Call setup_logging() once at application startup to configure the
root logger with a consistent format and the level defined in Settings.
"""

import logging
import sys

from app.core.config import get_settings


def setup_logging() -> None:
    """Configure application-wide logging based on Settings."""
    settings = get_settings()

    # Root logger configuration
    logging.basicConfig(
        level=settings.LOG_LEVEL.upper(),
        format=settings.LOG_FORMAT,
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.StreamHandler(sys.stdout),
        ],
        force=True,  # Override any existing root config
    )

    # Quieten noisy third-party loggers
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    logging.getLogger("sqlalchemy.engine").setLevel(
        logging.DEBUG if settings.DEBUG else logging.WARNING
    )

    logger = logging.getLogger(__name__)
    logger.info(
        "Logging configured — level=%s, app=%s",
        settings.LOG_LEVEL,
        settings.APP_NAME,
    )
