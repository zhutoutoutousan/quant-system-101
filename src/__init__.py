"""
AI-Agent Powered Trading System

A high-performance, institutional-grade quantitative trading system
powered by multiple AI agents with real-time market data processing,
advanced technical analysis, comprehensive backtesting, and MT5 integration.
"""

__version__ = "1.0.0"
__author__ = "Trading System Team"
__email__ = "team@tradingsystem.com"

from .config import settings
from .utils.logging import setup_logging

# Setup logging on import
setup_logging()

__all__ = [
    "settings",
    "setup_logging",
]
