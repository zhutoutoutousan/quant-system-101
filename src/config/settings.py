"""
Application settings configuration using Pydantic.
"""

import os
from typing import List, Optional
from pydantic import BaseSettings, Field, validator


class Settings(BaseSettings):
    """Application settings with environment variable support."""
    
    # Application Configuration
    app_name: str = Field(default="TradingSystem", env="APP_NAME")
    app_version: str = Field(default="1.0.0", env="APP_VERSION")
    debug: bool = Field(default=False, env="DEBUG")
    log_level: str = Field(default="INFO", env="LOG_LEVEL")
    environment: str = Field(default="production", env="ENVIRONMENT")
    
    # Security Configuration
    secret_key: str = Field(..., env="SECRET_KEY")
    jwt_secret_key: str = Field(..., env="JWT_SECRET_KEY")
    jwt_algorithm: str = Field(default="HS256", env="JWT_ALGORITHM")
    jwt_expiration_hours: int = Field(default=24, env="JWT_EXPIRATION_HOURS")
    
    # MT5 Configuration
    mt5_login: Optional[int] = Field(default=None, env="MT5_LOGIN")
    mt5_password: Optional[str] = Field(default=None, env="MT5_PASSWORD")
    mt5_server: Optional[str] = Field(default=None, env="MT5_SERVER")
    mt5_timeout: int = Field(default=60000, env="MT5_TIMEOUT")
    mt5_retry_attempts: int = Field(default=3, env="MT5_RETRY_ATTEMPTS")
    
    # Database Configuration
    database_url: str = Field(..., env="DATABASE_URL")
    postgres_db: str = Field(default="trading_db", env="POSTGRES_DB")
    postgres_user: str = Field(default="trading_user", env="POSTGRES_USER")
    postgres_password: str = Field(default="trading_pass", env="POSTGRES_PASSWORD")
    postgres_host: str = Field(default="localhost", env="POSTGRES_HOST")
    postgres_port: int = Field(default=5432, env="POSTGRES_PORT")
    
    # Redis Configuration
    redis_url: str = Field(default="redis://localhost:6379", env="REDIS_URL")
    redis_host: str = Field(default="localhost", env="REDIS_HOST")
    redis_port: int = Field(default=6379, env="REDIS_PORT")
    redis_db: int = Field(default=0, env="REDIS_DB")
    redis_password: Optional[str] = Field(default=None, env="REDIS_PASSWORD")
    
    # Kafka Configuration
    kafka_brokers: str = Field(default="localhost:9092", env="KAFKA_BROKERS")
    kafka_topic_market_data: str = Field(default="market_data", env="KAFKA_TOPIC_MARKET_DATA")
    kafka_topic_news: str = Field(default="news_data", env="KAFKA_TOPIC_NEWS")
    kafka_topic_signals: str = Field(default="trading_signals", env="KAFKA_TOPIC_SIGNALS")
    kafka_topic_orders: str = Field(default="order_execution", env="KAFKA_TOPIC_ORDERS")
    
    # API Keys
    alpha_vantage_api_key: Optional[str] = Field(default=None, env="ALPHA_VANTAGE_API_KEY")
    news_api_key: Optional[str] = Field(default=None, env="NEWS_API_KEY")
    yahoo_finance_api_key: Optional[str] = Field(default=None, env="YAHOO_FINANCE_API_KEY")
    quandl_api_key: Optional[str] = Field(default=None, env="QUANDL_API_KEY")
    fred_api_key: Optional[str] = Field(default=None, env="FRED_API_KEY")
    
    # Trading Configuration
    default_account_balance: float = Field(default=100000.0, env="DEFAULT_ACCOUNT_BALANCE")
    max_position_size: float = Field(default=0.02, env="MAX_POSITION_SIZE")
    max_daily_drawdown: float = Field(default=0.05, env="MAX_DAILY_DRAWDOWN")
    risk_per_trade: float = Field(default=0.01, env="RISK_PER_TRADE")
    default_leverage: int = Field(default=1, env="DEFAULT_LEVERAGE")
    
    # Technical Analysis Configuration
    default_timeframe: str = Field(default="1H", env="DEFAULT_TIMEFRAME")
    default_indicators: List[str] = Field(default=["RSI", "MACD", "BB"], env="DEFAULT_INDICATORS")
    pattern_recognition_enabled: bool = Field(default=True, env="PATTERN_RECOGNITION_ENABLED")
    ml_enhanced_analysis: bool = Field(default=True, env="ML_ENHANCED_ANALYSIS")
    
    # Backtesting Configuration
    backtest_start_date: str = Field(default="2023-01-01", env="BACKTEST_START_DATE")
    backtest_end_date: str = Field(default="2023-12-31", env="BACKTEST_END_DATE")
    backtest_initial_capital: float = Field(default=100000.0, env="BACKTEST_INITIAL_CAPITAL")
    backtest_commission: float = Field(default=0.001, env="BACKTEST_COMMISSION")
    backtest_slippage: float = Field(default=0.0001, env="BACKTEST_SLIPPAGE")
    
    # News Analysis Configuration
    news_sentiment_enabled: bool = Field(default=True, env="NEWS_SENTIMENT_ENABLED")
    news_update_interval: int = Field(default=300, env="NEWS_UPDATE_INTERVAL")
    sentiment_threshold: float = Field(default=0.1, env="SENTIMENT_THRESHOLD")
    news_impact_duration: int = Field(default=3600, env="NEWS_IMPACT_DURATION")
    
    # Monitoring Configuration
    prometheus_enabled: bool = Field(default=True, env="PROMETHEUS_ENABLED")
    grafana_enabled: bool = Field(default=True, env="GRAFANA_ENABLED")
    metrics_port: int = Field(default=9090, env="METRICS_PORT")
    grafana_port: int = Field(default=3000, env="GRAFANA_PORT")
    
    # Logging Configuration
    log_file_path: str = Field(default="./logs/trading_system.log", env="LOG_FILE_PATH")
    log_max_size: str = Field(default="100MB", env="LOG_MAX_SIZE")
    log_backup_count: int = Field(default=5, env="LOG_BACKUP_COUNT")
    log_format: str = Field(default="json", env="LOG_FORMAT")
    
    # Performance Configuration
    max_concurrent_strategies: int = Field(default=100, env="MAX_CONCURRENT_STRATEGIES")
    max_concurrent_orders: int = Field(default=1000, env="MAX_CONCURRENT_ORDERS")
    data_cache_ttl: int = Field(default=300, env="DATA_CACHE_TTL")
    model_cache_ttl: int = Field(default=3600, env="MODEL_CACHE_TTL")
    
    # Development Configuration
    jupyter_token: str = Field(default="trading123", env="JUPYTER_TOKEN")
    jupyter_port: int = Field(default=8888, env="JUPYTER_PORT")
    flower_port: int = Field(default=5555, env="FLOWER_PORT")
    
    # External Services
    elasticsearch_url: str = Field(default="http://localhost:9200", env="ELASTICSEARCH_URL")
    kibana_url: str = Field(default="http://localhost:5601", env="KIBANA_URL")
    prometheus_url: str = Field(default="http://localhost:9090", env="PROMETHEUS_URL")
    grafana_url: str = Field(default="http://localhost:3000", env="GRAFANA_URL")
    
    # Notification Configuration
    email_enabled: bool = Field(default=False, env="EMAIL_ENABLED")
    email_host: str = Field(default="smtp.gmail.com", env="EMAIL_HOST")
    email_port: int = Field(default=587, env="EMAIL_PORT")
    email_user: Optional[str] = Field(default=None, env="EMAIL_USER")
    email_password: Optional[str] = Field(default=None, env="EMAIL_PASSWORD")
    
    slack_webhook_url: Optional[str] = Field(default=None, env="SLACK_WEBHOOK_URL")
    telegram_bot_token: Optional[str] = Field(default=None, env="TELEGRAM_BOT_TOKEN")
    telegram_chat_id: Optional[str] = Field(default=None, env="TELEGRAM_CHAT_ID")
    
    # Advanced Configuration
    model_path: str = Field(default="./models", env="MODEL_PATH")
    trained_models_dir: str = Field(default="./models/trained", env="TRAINED_MODELS_DIR")
    feature_store_path: str = Field(default="./data/features", env="FEATURE_STORE_PATH")
    
    data_dir: str = Field(default="./data", env="DATA_DIR")
    historical_data_path: str = Field(default="./data/historical", env="HISTORICAL_DATA_PATH")
    real_time_data_path: str = Field(default="./data/realtime", env="REAL_TIME_DATA_PATH")
    backtest_results_path: str = Field(default="./data/backtest_results", env="BACKTEST_RESULTS_PATH")
    
    cache_enabled: bool = Field(default=True, env="CACHE_ENABLED")
    cache_ttl: int = Field(default=300, env="CACHE_TTL")
    cache_max_size: int = Field(default=1000, env="CACHE_MAX_SIZE")
    
    rate_limit_enabled: bool = Field(default=True, env="RATE_LIMIT_ENABLED")
    rate_limit_requests: int = Field(default=100, env="RATE_LIMIT_REQUESTS")
    rate_limit_window: int = Field(default=60, env="RATE_LIMIT_WINDOW")
    
    @validator("default_indicators", pre=True)
    def parse_default_indicators(cls, v):
        """Parse default indicators from string to list."""
        if isinstance(v, str):
            return [indicator.strip() for indicator in v.split(",")]
        return v
    
    @validator("log_level")
    def validate_log_level(cls, v):
        """Validate log level."""
        valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if v.upper() not in valid_levels:
            raise ValueError(f"Log level must be one of {valid_levels}")
        return v.upper()
    
    @validator("environment")
    def validate_environment(cls, v):
        """Validate environment."""
        valid_environments = ["development", "staging", "production"]
        if v.lower() not in valid_environments:
            raise ValueError(f"Environment must be one of {valid_environments}")
        return v.lower()
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
