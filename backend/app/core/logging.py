import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from app.core.config import settings

# Logs directory
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)


def create_logger(name: str, filename: str) -> logging.Logger:
    logger = logging.getLogger(name)

    # Prevent duplicate handlers on reload
    if logger.handlers:
        return logger

    logger.setLevel(settings.log_level)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler = RotatingFileHandler(
        LOG_DIR / filename,
        maxBytes=5 * 1024 * 1024,  # 5 MB
        backupCount=3,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


app_logger = create_logger("app", "app.log")
api_logger = create_logger("api", "api.log")
error_logger = create_logger("error", "errors.log")
ingestion_logger = create_logger("ingestion", "ingestion.log")
retrieval_logger = create_logger("retrieval", "retrieval.log")