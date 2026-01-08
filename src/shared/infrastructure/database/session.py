from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from typing import Generator

# Database URL - override with environment variable in production
DATABASE_URL = "sqlite:///./booking_system.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Only for SQLite
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_session() -> Generator[Session, None, None]:
    """Dependency injection for database sessions.

    Yields a session and ensures it's closed after use.
    Usage with FastAPI:
        session: Session = Depends(get_session)
    """
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
