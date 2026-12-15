# === Stage 42: Журнал действий ===
# Project: CropRotation
import logging
import os


def _build_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)
        if not logger.propagate:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
    else:
        logger.setLevel(getattr(logging, os.environ.get("CROP_LOG_LEVEL", "DEBUG").upper(), logging.DEBUG))
    logger.propagate = False
    return logger


logger = _build_logger("croprotation")


def log_action(level: int, message: str) -> None:
    logger.log(level, message)


def log_info(message: str) -> None:
    log_action(logging.INFO, message)


def log_warning(message: str) -> None:
    log_action(logging.WARNING, message)


def log_error(message: str) -> None:
    log_action(logging.ERROR, message)


def log_debug(message: str) -> None:
    log_action(logging.DEBUG, message)
