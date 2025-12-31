"""Configuration management for Security Signal Lab."""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings."""
    
    # Application
    app_name: str = "Security Signal Lab"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_prefix: str = "/api/v1"
    
    # Database
    database_url: str = "sqlite:///./security_signals.db"
    
    # Security
    secret_key: Optional[str] = None
    allowed_origins: list[str] = ["*"]
    
    # ML/Analysis
    risk_threshold_low: float = 30.0
    risk_threshold_medium: float = 60.0
    risk_threshold_high: float = 80.0
    
    # Logging
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


settings = Settings()
