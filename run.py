"""
Convenience script to start the FastAPI server.

Usage:
    python run.py
"""

import uvicorn

from app.core.config import get_settings


def main() -> None:
    """Run the application using uvicorn."""
    settings = get_settings()
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower(),
    )


if __name__ == "__main__":
    main()
