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

class MetricsTracker:
    def __init__(self):
        self.total_queries = 0
        self.tool_usage = {}
    
    def log_query(self):
        self.total_queries += 1
        
    def log_tool_usage(self, tool_name: str):
        self.tool_usage[tool_name] = self.tool_usage.get(tool_name, 0) + 1

    def get_summary(self) -> str:
        summary = f"\n📢 Session Metrics:\n- Total Queries: {self.total_queries}\n- Tool Usage: {self.tool_usage}"
        return summary
