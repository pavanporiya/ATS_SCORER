"""
Centralized logging configuration.

Call setup_logging() once at application startup to configure the
root logger with console + rotating file handlers.
"""

import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

from app.core.config import get_settings


def setup_logging() -> None:
    """Configure application-wide logging based on Settings.

    Sets up two handlers:
      - StreamHandler  → stdout (always)
      - RotatingFileHandler → LOG_FILE (auto-rotated at 5 MB, 3 backups)
    """
    settings = get_settings()

    # Ensure log directory exists
    log_path = Path(settings.LOG_FILE)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    # ── Formatter ────────────────────────────────────────────────
    formatter = logging.Formatter(
        fmt=settings.LOG_FORMAT,
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # ── Console Handler ──────────────────────────────────────────
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    # ── File Handler (rotating) ──────────────────────────────────
    file_handler = RotatingFileHandler(
        filename=str(log_path),
        maxBytes=5 * 1024 * 1024,  # 5 MB
        backupCount=3,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)

    # ── Root Logger ──────────────────────────────────────────────
    logging.basicConfig(
        level=settings.LOG_LEVEL.upper(),
        handlers=[console_handler, file_handler],
        force=True,  # Override any existing root config
    )

    # Quieten noisy third-party loggers
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)

    logger = logging.getLogger(__name__)
    logger.info(
        "Logging configured — level=%s, file=%s, app=%s",
        settings.LOG_LEVEL,
        settings.LOG_FILE,
        settings.APP_NAME,
    )
