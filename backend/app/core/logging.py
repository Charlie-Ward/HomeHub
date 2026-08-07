import logging
import sys
from datetime import datetime

from app.core.settings import settings


def setup_logging():

    logPath = f'../logs/homehub_{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}.log'

    logging.basicConfig(

        level=settings.LOG_LEVEL,

        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
        ),

        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(logPath),
        ]
    )