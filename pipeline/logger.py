"""Configure rotating pipeline execution logs."""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


def setup_logger(log_dir="logs"):
    log_dir = Path(log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("market_pipeline")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = RotatingFileHandler(
        log_dir / "pipeline.log",
        maxBytes=1048576,
        backupCount=3,
        encoding="utf-8"
    )

    console_handler = logging.StreamHandler()

    for handler in [file_handler, console_handler]:
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
