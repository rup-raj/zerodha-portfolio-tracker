import datetime
import logging
import os

LOG_FILE = "logs/tracker.log"

def setup_logger():
    os.makedirs("logs", exist_ok=True)
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

def log_event(message, level="info"):
    setup_logger()
    if level == "error":
        logging.error(message)
    elif level == "warning":
        logging.warning(message)
    else:
        logging.info(message)

def get_today():
    return datetime.date.today().strftime("%Y-%m-%d")
