import os
from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# ================================
# Your Local Database Credentials
# ================================
DATABASE_HOST = "localhost"
DATABASE_PORT = "5432"
DATABASE_USER = "postgres"
DATABASE_PASS = "abc123"
DB_NAME = "test"   

# Encode password safely
encoded_pass = quote_plus(DATABASE_PASS)

# ================================
# PostgreSQL Connection URL
# ================================
SQLALCHEMY_DATABASE_URL = (
    f"postgresql://{DATABASE_USER}:{encoded_pass}@{DATABASE_HOST}:{DATABASE_PORT}/{DB_NAME}"
)

# ================================
# Create Engine
# ================================
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_size=10,
    max_overflow=5,
    pool_pre_ping=True
)

# ================================
# SessionLocal & Base
# ================================
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ================================
# Dependency for FastAPI
# ================================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
