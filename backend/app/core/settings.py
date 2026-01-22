import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    class Config:
        # This tells Pydantic to look for a file named .env in the root
        env_file = ".env"
        env_file_encoding = 'utf-8'

settings = Settings()