from functools import lru_cache
from typing import Generator
from fastapi import Request
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from app.core.settings import settings

# 1. Setup the Synchronous Engine for MariaDB/MySQL
# Using pymysql as the driver for MariaDB compatibility
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,  # Checks if connection is alive before using it
    pool_recycle=3600    # Prevents "MySQL has gone away" errors by refreshing connections
)

# 2. Create a Session Factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@lru_cache
def get_settings():
    """
    Returns the application settings. 
    @lru_cache ensures the .env file is only read once for better performance.
    """
    return settings

def get_db() -> Generator[Session, None, None]:
    """
    Dependency that provides a database session to routes.
    The 'yield' ensures the session is automatically closed after the request is finished.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()