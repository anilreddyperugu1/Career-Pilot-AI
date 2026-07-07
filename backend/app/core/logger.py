import logging
from app.core.logger import logger

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("careerpilot")


logger.info("Resume uploaded")