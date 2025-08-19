import logging
import sys

# Create a logger
logger = logging.getLogger('py_orm_app')
logger.setLevel(logging.INFO)

# Create a console handler that logs to stdout
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.INFO)

# Create a formatter
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
console_handler.setFormatter(formatter)

# Add the handler to the logger
logger.addHandler(console_handler)

# Function to get the logger
def get_logger():
    return logger