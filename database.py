"""
database.py
-----------
Contains ONLY the MySQL connection setup:
- SQLAlchemy engine
- SessionLocal factory
- Base class for models
- get_db() dependency used by every route

Your teammate handling MySQL just needs to make sure the database
in DATABASE_URL exists. Tables are auto-created from models.py on
app startup (see main.py) — no manual migrations needed for the hackathon.
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()

# Example: mysql+pymysql://root:password@localhost:3306/esg_platform
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:password@localhost:3306/esg_platform"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,   # avoids "MySQL server has gone away" errors
    pool_recycle=3600,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """FastAPI dependency: yields a DB session and always closes it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
