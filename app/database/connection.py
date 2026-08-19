from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# SQLite database configuration
DATABASE_URL = "sqlite:///./student.db"


engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)


# Database session configuration
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base class for SQLAlchemy models
Base = declarative_base()


# Provide a database session for each request
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()