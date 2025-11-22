from pydantic_settings import BaseSettings
from typing import List
import json
import os


class Settings(BaseSettings):
    # Database - defaults to SQLite for easy setup
    DATABASE_URL: str = "sqlite+aiosqlite:///./bereke_mentor.db"
    POSTGRES_USER: str = "bereke_user"
    POSTGRES_PASSWORD: str = "bereke_pass"
    POSTGRES_DB: str = "bereke_mentor"
    
    # JWT
    SECRET_KEY: str = "bereke-secret-key-change-in-production-use-strong-random-key"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # DeepSeek AI
    DEEPSEEK_API_KEY: str = "sk-b78cada5a61c42188e095daf0ce76c5f"
    DEEPSEEK_API_URL: str = "https://api.deepseek.com/v1/chat/completions"
    DEEPSEEK_MODEL: str = "deepseek-chat"
    
    # Redis (optional)
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # App
    ENVIRONMENT: str = "development"
    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:3001"  # Store as string, parse to list
    LOG_LEVEL: str = "INFO"
    
    def get_cors_origins(self) -> List[str]:
        """Parse CORS_ORIGINS from string with commas or JSON array"""
        cors_value = self.CORS_ORIGINS
        
        if not cors_value:
            return []
        
        # Try to parse as JSON first
        try:
            parsed = json.loads(cors_value)
            if isinstance(parsed, list):
                return [str(origin) for origin in parsed]
        except (json.JSONDecodeError, ValueError):
            pass
        
        # If not JSON, split by comma
        if ',' in cors_value:
            return [origin.strip() for origin in cors_value.split(',') if origin.strip()]
        elif cors_value.strip():
            return [cors_value.strip()]
        else:
            return []
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

