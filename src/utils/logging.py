"""
Logging configuration for the trading system.
"""

import logging
import logging.handlers
import os
import sys
from pathlib import Path
from typing import Optional

import structlog
from pythonjsonlogger import jsonlogger

from ..config import settings


def setup_logging(
    log_level: Optional[str] = None,
    log_file: Optional[str] = None,
    log_format: Optional[str] = None,
) -> None:
    """
    Setup structured logging for the trading system.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Path to log file
        log_format: Log format (json, text)
    """
    # Use settings if not provided
    log_level = log_level or settings.log_level
    log_file = log_file or settings.log_file_path
    log_format = log_format or settings.log_format
    
    # Create logs directory if it doesn't exist
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Configure structlog
    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer() if log_format == "json" else structlog.dev.ConsoleRenderer(),
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )
    
    # Configure standard library logging
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=getattr(logging, log_level.upper()),
    )
    
    # Add file handler if log file is specified
    if log_file:
        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=100 * 1024 * 1024,  # 100MB
            backupCount=settings.log_backup_count,
        )
        
        if log_format == "json":
            formatter = jsonlogger.JsonFormatter(
                fmt="%(timestamp)s %(level)s %(name)s %(message)s"
            )
        else:
            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )
        
        file_handler.setFormatter(formatter)
        
        # Get the root logger and add the file handler
        root_logger = logging.getLogger()
        root_logger.addHandler(file_handler)
    
    # Set specific log levels for noisy libraries
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("requests").setLevel(logging.WARNING)
    logging.getLogger("kafka").setLevel(logging.WARNING)
    logging.getLogger("elasticsearch").setLevel(logging.WARNING)
    logging.getLogger("matplotlib").setLevel(logging.WARNING)
    logging.getLogger("numba").setLevel(logging.WARNING)


def get_logger(name: str) -> structlog.BoundLogger:
    """
    Get a structured logger instance.
    
    Args:
        name: Logger name (usually __name__)
        
    Returns:
        Structured logger instance
    """
    return structlog.get_logger(name)


# Create default logger for the module
logger = get_logger(__name__)


class TradingLogger:
    """Specialized logger for trading operations."""
    
    def __init__(self, name: str):
        self.logger = get_logger(name)
    
    def trade_signal(self, symbol: str, signal: str, confidence: float, **kwargs):
        """Log trading signal."""
        self.logger.info(
            "Trading signal generated",
            symbol=symbol,
            signal=signal,
            confidence=confidence,
            **kwargs
        )
    
    def order_executed(self, symbol: str, side: str, quantity: float, price: float, **kwargs):
        """Log order execution."""
        self.logger.info(
            "Order executed",
            symbol=symbol,
            side=side,
            quantity=quantity,
            price=price,
            **kwargs
        )
    
    def position_opened(self, symbol: str, side: str, quantity: float, entry_price: float, **kwargs):
        """Log position opening."""
        self.logger.info(
            "Position opened",
            symbol=symbol,
            side=side,
            quantity=quantity,
            entry_price=entry_price,
            **kwargs
        )
    
    def position_closed(self, symbol: str, pnl: float, duration: str, **kwargs):
        """Log position closing."""
        self.logger.info(
            "Position closed",
            symbol=symbol,
            pnl=pnl,
            duration=duration,
            **kwargs
        )
    
    def risk_alert(self, alert_type: str, message: str, **kwargs):
        """Log risk alerts."""
        self.logger.warning(
            "Risk alert",
            alert_type=alert_type,
            message=message,
            **kwargs
        )
    
    def system_error(self, error: str, component: str, **kwargs):
        """Log system errors."""
        self.logger.error(
            "System error",
            error=error,
            component=component,
            **kwargs
        )
    
    def performance_metric(self, metric_name: str, value: float, **kwargs):
        """Log performance metrics."""
        self.logger.info(
            "Performance metric",
            metric_name=metric_name,
            value=value,
            **kwargs
        )


def get_trading_logger(name: str) -> TradingLogger:
    """
    Get a specialized trading logger.
    
    Args:
        name: Logger name
        
    Returns:
        TradingLogger instance
    """
    return TradingLogger(name)
