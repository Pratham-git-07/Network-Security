import logging
import os
from datetime import datetime
from pathlib import Path

log_dir = Path(__file__).resolve().parents[2] / 'logs'
log_dir.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    handlers = [
        logging.FileHandler(log_dir.joinpath(datetime.now().strftime("%d-%m-%Y.log"))),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger('Network Security Logger')