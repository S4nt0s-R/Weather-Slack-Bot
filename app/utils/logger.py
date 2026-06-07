"""
This contains the setup_logger function that configures the logging for the application.
"""
import logging
import os
from logging.handlers import TimedRotatingFileHandler

def setup_logger():
    if not os.path.exists("./app/logs"):
        os.makedirs("./app/logs")
        
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)
    
    # Create TimedRotatingFileHandler - rotates daily at midnight
    handler = TimedRotatingFileHandler(
            filename="./app/logs/app.log",
            when="midnight",
            interval=1,
            backupCount=30,
            utc=True
        )
    
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    
    return logger