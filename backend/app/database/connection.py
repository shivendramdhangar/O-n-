
import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Project root: O-n-github/
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Local development database by default.
# Production can provide DATABASE_URL through environment variables.
DEFAULT_DATABASE_PATH = PROJECT_ROOT / "backend" / "briefready.db"

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"sqlite:///{DEFAULT_DATABASE_PATH.as_posix()}",
)

# SQLite needs this setting for FastAPI's request handling.
connect_args = {}

if DATABASE_URL.startswith("sqlite"):
    connect_args["check_same_thread"] = False

# Create the database engine.
engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args,
    pool_pre_ping=True,
)

# Base class for all database models.
class Base(DeclarativeBase):
    pass


# Each request gets its own database session.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
)


def get_db():
    """Provide a database session and always close it afterwards."""
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
