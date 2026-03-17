import json
import logging
from pathlib import Path

from config import DATA_DIR, LOGS_DIR, HIGHSCORE_FILE, LOG_FILE


def ensure_directories():
    """Создание папок data и logs, если их нет"""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    LOGS_DIR.mkdir(parents=True, exist_ok=True)


def setup_logger():
    """Настройка логирования в файл"""
    ensure_directories()

    logger = logging.getLogger("snake_game")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


def load_highscore():
    """Загрузка рекорда из JSON"""
    ensure_directories()

    if not HIGHSCORE_FILE.exists():
        save_highscore(0)
        return 0

    try:
        with open(HIGHSCORE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return int(data.get("highscore", 0))
    except (json.JSONDecodeError, OSError, ValueError):
        save_highscore(0)
        return 0


def save_highscore(score):
    """Сохранение рекорда в JSON"""
    ensure_directories()

    data = {"highscore": int(score)}
    with open(HIGHSCORE_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)