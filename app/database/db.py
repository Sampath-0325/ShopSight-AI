"""
Database Configuration & Session Management
ShopSight AI
"""

import os
from contextlib import contextmanager

from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base

load_dotenv()

# ==========================================================
# DATABASE CONFIGURATION
# ==========================================================

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///shopsight.db"
)

# ==========================================================
# ENGINE
# ==========================================================

engine = create_engine(
    DATABASE_URL,

    echo=False,

    future=True,

    pool_pre_ping=True,

    pool_recycle=3600,

    connect_args={
        "check_same_thread": False
    } if DATABASE_URL.startswith("sqlite")
    else {}
)

# ==========================================================
# SESSION FACTORY
# ==========================================================

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False
)

# ==========================================================
# BASE MODEL
# ==========================================================

Base = declarative_base()

# ==========================================================
# DATABASE SESSION DEPENDENCY
# ==========================================================


def get_db():
    """
    FastAPI dependency
    """

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# ==========================================================
# CONTEXT MANAGER
# ==========================================================

@contextmanager
def db_session():
    """
    Safe database session.
    """

    db = SessionLocal()

    try:

        yield db

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()


# ==========================================================
# DATABASE HEALTH CHECK
# ==========================================================

def check_database_health():
    """
    Verify database connectivity.
    """

    try:

        with engine.connect() as connection:

            connection.execute(text("SELECT 1"))

        return True

    except Exception:

        return False


# ==========================================================
# CREATE TABLES
# ==========================================================

def create_tables():
    """
    Create all tables.
    """

    from app.database.models import Base

    Base.metadata.create_all(bind=engine)

    print("Tables created successfully.")


# ==========================================================
# DROP TABLES
# ==========================================================

def drop_tables():
    """
    Development only.
    """

    from app.database.models import Base

    Base.metadata.drop_all(bind=engine)

    print("Tables dropped successfully.")


# ==========================================================
# RESET DATABASE
# ==========================================================

def reset_database():
    """
    Completely recreate database.
    """

    drop_tables()

    create_tables()

    print("Database reset completed.")


# ==========================================================
# DATABASE STATISTICS
# ==========================================================

def database_info():
    """
    Return DB information.
    """

    return {
        "database_url": DATABASE_URL,
        "engine": str(engine.url),
        "healthy": check_database_health()
    }


# ==========================================================
# STARTUP INITIALIZATION
# ==========================================================

def initialize_database():
    """
    Called when application starts.
    """

    create_tables()

    print("Database initialized.")


# ==========================================================
# LOCAL TEST
# ==========================================================

if __name__ == "__main__":

    initialize_database()

    print(database_info())
