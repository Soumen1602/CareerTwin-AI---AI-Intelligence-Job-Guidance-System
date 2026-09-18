# -*- coding: utf-8 -*-
"""
Database Session Module — CareerTwinAI
SQLAlchemy engine configuration and session dependency for SQLite/PostgreSQL.
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_PATH = os.path.join("database", "careertwin.db")
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{DB_PATH}")

# SQLite specific connect_args
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args,
    echo=False
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def init_db():
    """Create all database tables if they do not exist."""
    os.makedirs("database", exist_ok=True)
    from backend.database.models import User, AnalysisHistory  # noqa: F401
    Base.metadata.create_all(bind=engine)


def get_db():
    """Dependency yield for database session handling."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
