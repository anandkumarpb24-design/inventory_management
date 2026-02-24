import logging
import os
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler

LOG_DIR = "logs"

if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


logger = logging.getLogger("inventory_app")
logger.setLevel(logging.INFO)


file_handler = RotatingFileHandler(
    filename="logs/app.log",
    maxBytes=5 * 1024 * 1024,  # 5MB
    backupCount=5
)
file_handler.setFormatter(formatter)


time_handler = TimedRotatingFileHandler(
    filename="logs/app_Time.log",
    when="H",
    interval=1,
    backupCount=7
)
time_handler.setFormatter(formatter)


error_handler = RotatingFileHandler(
    filename="logs/error.log",
    maxBytes=2 * 1024 * 1024,
    backupCount=3
)
error_handler.setLevel(logging.ERROR)
error_handler.setFormatter(formatter)


console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)


logger.addHandler(file_handler)
logger.addHandler(time_handler)
logger.addHandler(error_handler)
logger.addHandler(console_handler)