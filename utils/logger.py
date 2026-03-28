"""
Simple logging utility for the pipeline
"""

import sys
from datetime import datetime


def log(message: str, level: str = "INFO") -> None:
    """
    Simple logging function.
    
    Args:
        message: The message to log
        level: Log level (INFO, WARN, ERROR, DEBUG)
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{timestamp}] [{level}] {message}"
    print(log_message, file=sys.stdout)


def log_info(message: str) -> None:
    """Log info level message"""
    log(message, "INFO")


def log_warn(message: str) -> None:
    """Log warning level message"""
    log(message, "WARN")


def log_error(message: str) -> None:
    """Log error level message"""
    log(message, "ERROR")


def log_debug(message: str) -> None:
    """Log debug level message"""
    log(message, "DEBUG")
