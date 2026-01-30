from loguru import logger
import os

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

logger.add(
    "logs/bot.log",
    format="{time} | {level} | {message}",
    level="INFO",
    rotation="1 MB"
)

def get_logger():
    return logger
