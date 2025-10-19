import logging

def setup_logger():
    logger = logging.getLogger("API_Test_Logger")
    logger.setLevel(logging.INFO)
    handler = logging.FileHandler("api_test.log")
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger

logger = setup_logger()
