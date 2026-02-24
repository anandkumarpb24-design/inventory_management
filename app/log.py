import logging 
from logging.handlers import RotatingFileHandler,TimedRotatingFileHandler

#size based

logger=logging.getLogger("myapp")
logger.setLevel(logging.INFO)

handler = RotatingFileHandler(
    "app.log",
    maxBytes=1024*1024,
    backupCount=2
)

formatter=logging.Formatter(
    "%(asctime)s-%(levelname)s-%(message)s"
)

handler.setFormatter(formatter)
logger.addHandler(handler)

logger.info("App is Started")

