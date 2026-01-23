"""
Simple logging utility for SzarkWeb.
"""

import sys
from datetime import datetime
from typing import Optional


class SimpleLogger:
    """A minimalist logger that prints to console."""

    COLORS = {
        "DEBUG": "\033[36m",      # Cyan
        "INFO": "\033[32m",       # Green
        "WARNING": "\033[33m",    # Yellow
        "ERROR": "\033[31m",      # Red
        "RESET": "\033[0m",       # Reset
    }

    @staticmethod
    def log(level: str, message: str, tag: Optional[str] = None) -> None:
        """
        Log a message with a given level.

        Args:
            level: Log level (DEBUG, INFO, WARNING, ERROR)
            message: Message to log
            tag: Optional tag/module name
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        color = SimpleLogger.COLORS.get(level, SimpleLogger.COLORS["RESET"])
        reset = SimpleLogger.COLORS["RESET"]
        
        tag_str = f"[{tag}] " if tag else ""
        print(f"{color}[{timestamp}] {level} {tag_str}{message}{reset}", file=sys.stdout)

    @staticmethod
    def debug(message: str, tag: Optional[str] = None) -> None:
        """Log a debug message."""
        SimpleLogger.log("DEBUG", message, tag)

    @staticmethod
    def info(message: str, tag: Optional[str] = None) -> None:
        """Log an info message."""
        SimpleLogger.log("INFO", message, tag)

    @staticmethod
    def warning(message: str, tag: Optional[str] = None) -> None:
        """Log a warning message."""
        SimpleLogger.log("WARNING", message, tag)

    @staticmethod
    def error(message: str, tag: Optional[str] = None) -> None:
        """Log an error message."""
        SimpleLogger.log("ERROR", message, tag)


# Convenience aliases
log = SimpleLogger
