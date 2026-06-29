# we can use print statements, but logging helps in understanding the severity
import logging

#custome logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("User logged in")

logging.basicConfig(level=logging.INFO)
logging.debug("Debug message")
logging.info("Program started")
logging.warning("Low disk space")
logging.error("File not found")
logging.critical("System failure")

#we can also log an exception
logging.basicConfig(level=logging.INFO)

try:
    x = 10 / 0
except ZeroDivisionError:
    logging.exception("An error occurred")