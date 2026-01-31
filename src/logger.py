import logging
import sys

def setup_logger(name="chatbot"):
    """Configures and returns a logger instance."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Check if handlers already exist to avoid duplicate logs
    if not logger.handlers:
        # File handler
        file_handler = logging.FileHandler("chat.log")
        file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)

        # Stream handler (optional, for debugging, maybe keep it minimal for CLI output)
        # stream_handler = logging.StreamHandler(sys.stdout)
        # stream_handler.setFormatter(file_formatter)
        # logger.addHandler(stream_handler)
    
    return logger
