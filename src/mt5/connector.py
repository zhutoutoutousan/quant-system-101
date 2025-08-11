"""
MetaTrader 5 connector for establishing connection and managing operations.
"""

import time
from typing import Optional, Dict, Any, List
from datetime import datetime, timedelta

import MetaTrader5 as mt5
import pandas as pd

from ..config import settings
from ..utils.logging import get_trading_logger

logger = get_trading_logger(__name__)


class MT5Connector:
    """
    MetaTrader 5 connector for trading operations.
    
    This class handles connection to MT5 terminal, data retrieval,
    order management, and account information.
    """
    
    def __init__(self):
        """Initialize MT5 connector."""
        self.connected = False
        self.account_info = None
        self.terminal_info = None
        self.logger = logger
        
    def connect(self, 
                login: Optional[int] = None,
                password: Optional[str] = None,
                server: Optional[str] = None,
                timeout: Optional[int] = None) -> bool:
        """
        Connect to MetaTrader 5 terminal.
        
        Args:
            login: MT5 account login
            password: MT5 account password
            server: MT5 server address
            timeout: Connection timeout in milliseconds
            
        Returns:
            True if connection successful, False otherwise
        """
        try:
            # Use settings if not provided
            login = login or settings.mt5_login
            password = password or settings.mt5_password
            server = server or settings.mt5_server
            timeout = timeout or settings.mt5_timeout
            
            if not all([login, password, server]):
                self.logger.system_error(
                    "Missing MT5 credentials",
                    "MT5Connector",
                    login=login,
                    server=server
                )
                return False
            
            # Initialize MT5
            if not mt5.initialize():
                self.logger.system_error(
                    f"MT5 initialization failed: {mt5.last_error()}",
                    "MT5Connector"
                )
                return False
            
            # Login to MT5
            if not mt5.login(login=login, password=password, server=server, timeout=timeout):
                self.logger.system_error(
                    f"MT5 login failed: {mt5.last_error()}",
                    "MT5Connector",
                    login=login,
                    server=server
                )
                return False
            
            # Get account and terminal info
            self.account_info = mt5.account_info()
            self.terminal_info = mt5.terminal_info()
            
            if not self.account_info or not self.terminal_info:
                self.logger.system_error(
                    "Failed to get account or terminal info",
                    "MT5Connector"
                )
                return False
            
            self.connected = True
            
            self.logger.logger.info(
                "Successfully connected to MT5",
                login=login,
                server=server,
                balance=self.account_info.balance,
                equity=self.account_info.equity
            )
            
            return True
            
        except Exception as e:
            self.logger.system_error(
                f"MT5 connection error: {str(e)}",
                "MT5Connector"
            )
            return False
    
    def disconnect(self) -> None:
        """Disconnect from MT5 terminal."""
        if self.connected:
            mt5.shutdown()
            self.connected = False
            self.account_info = None
            self.terminal_info = None
            self.logger.logger.info("Disconnected from MT5")
    
    def is_connected(self) -> bool:
        """Check if connected to MT5."""
        return self.connected and mt5.terminal_info() is not None
    
    def get_account_info(self) -> Optional[Dict[str, Any]]:
        """
        Get account information.
        
        Returns:
            Dictionary with account information or None if not connected
        """
        if not self.is_connected():
            return None
        
        try:
            account = mt5.account_info()
            if account:
                return {
                    'login': account.login,
                    'balance': account.balance,
                    'equity': account.equity,
                    'margin': account.margin,
                    'margin_free': account.margin_free,
                    'profit': account.profit,
                    'currency': account.currency,
                    'leverage': account.leverage,
                    'company': account.company,
                    'server': account.server,
                }
        except Exception as e:
            self.logger.system_error(
                f"Failed to get account info: {str(e)}",
                "MT5Connector"
            )
        
        return None
    
    def get_symbols(self) -> List[str]:
        """
        Get list of available symbols.
        
        Returns:
            List of symbol names
        """
        if not self.is_connected():
            return []
        
        try:
            symbols = mt5.symbols_get()
            return [symbol.name for symbol in symbols] if symbols else []
        except Exception as e:
            self.logger.system_error(
                f"Failed to get symbols: {str(e)}",
                "MT5Connector"
            )
            return []
    
    def get_symbol_info(self, symbol: str) -> Optional[Dict[str, Any]]:
        """
        Get symbol information.
        
        Args:
            symbol: Symbol name (e.g., 'EURUSD')
            
        Returns:
            Dictionary with symbol information or None if not found
        """
        if not self.is_connected():
            return None
        
        try:
            symbol_info = mt5.symbol_info(symbol)
            if symbol_info:
                return {
                    'name': symbol_info.name,
                    'bid': symbol_info.bid,
                    'ask': symbol_info.ask,
                    'point': symbol_info.point,
                    'digits': symbol_info.digits,
                    'spread': symbol_info.spread,
                    'trade_contract_size': symbol_info.trade_contract_size,
                    'volume_min': symbol_info.volume_min,
                    'volume_max': symbol_info.volume_max,
                    'volume_step': symbol_info.volume_step,
                    'swap_long': symbol_info.swap_long,
                    'swap_short': symbol_info.swap_short,
                    'margin_initial': symbol_info.margin_initial,
                    'margin_maintenance': symbol_info.margin_maintenance,
                }
        except Exception as e:
            self.logger.system_error(
                f"Failed to get symbol info for {symbol}: {str(e)}",
                "MT5Connector"
            )
        
        return None
    
    def get_historical_data(self, 
                          symbol: str,
                          timeframe: str,
                          start_date: datetime,
                          end_date: datetime,
                          count: Optional[int] = None) -> Optional[pd.DataFrame]:
        """
        Get historical price data.
        
        Args:
            symbol: Symbol name
            timeframe: Timeframe (e.g., '1H', '1D', '1M')
            start_date: Start date
            end_date: End date
            count: Number of bars to retrieve (if specified, overrides dates)
            
        Returns:
            DataFrame with OHLCV data or None if failed
        """
        if not self.is_connected():
            return None
        
        try:
            # Convert timeframe string to MT5 timeframe
            mt5_timeframe = self._convert_timeframe(timeframe)
            
            if count:
                # Get last N bars
                rates = mt5.copy_rates_from_pos(symbol, mt5_timeframe, 0, count)
            else:
                # Get bars within date range
                rates = mt5.copy_rates_range(symbol, mt5_timeframe, start_date, end_date)
            
            if rates is not None and len(rates) > 0:
                df = pd.DataFrame(rates)
                df['time'] = pd.to_datetime(df['time'], unit='s')
                df.set_index('time', inplace=True)
                return df
            else:
                self.logger.logger.warning(
                    "No historical data retrieved",
                    symbol=symbol,
                    timeframe=timeframe,
                    start_date=start_date,
                    end_date=end_date
                )
                
        except Exception as e:
            self.logger.system_error(
                f"Failed to get historical data for {symbol}: {str(e)}",
                "MT5Connector"
            )
        
        return None
    
    def get_current_price(self, symbol: str) -> Optional[Dict[str, float]]:
        """
        Get current bid/ask price for symbol.
        
        Args:
            symbol: Symbol name
            
        Returns:
            Dictionary with bid and ask prices or None if failed
        """
        if not self.is_connected():
            return None
        
        try:
            symbol_info = mt5.symbol_info_tick(symbol)
            if symbol_info:
                return {
                    'bid': symbol_info.bid,
                    'ask': symbol_info.ask,
                    'last': symbol_info.last,
                    'volume': symbol_info.volume,
                    'time': datetime.fromtimestamp(symbol_info.time),
                }
        except Exception as e:
            self.logger.system_error(
                f"Failed to get current price for {symbol}: {str(e)}",
                "MT5Connector"
            )
        
        return None
    
    def _convert_timeframe(self, timeframe: str) -> int:
        """
        Convert timeframe string to MT5 timeframe constant.
        
        Args:
            timeframe: Timeframe string (e.g., '1M', '5M', '15M', '30M', '1H', '4H', '1D')
            
        Returns:
            MT5 timeframe constant
        """
        timeframe_map = {
            '1M': mt5.TIMEFRAME_M1,
            '5M': mt5.TIMEFRAME_M5,
            '15M': mt5.TIMEFRAME_M15,
            '30M': mt5.TIMEFRAME_M30,
            '1H': mt5.TIMEFRAME_H1,
            '4H': mt5.TIMEFRAME_H4,
            '1D': mt5.TIMEFRAME_D1,
            '1W': mt5.TIMEFRAME_W1,
            '1MN': mt5.TIMEFRAME_MN1,
        }
        
        return timeframe_map.get(timeframe.upper(), mt5.TIMEFRAME_H1)
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.disconnect()
    
    def __del__(self):
        """Destructor to ensure proper cleanup."""
        self.disconnect()
