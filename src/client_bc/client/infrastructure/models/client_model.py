from sqlalchemy import Column, String, DateTime
from sqlalchemy.sql import func

from src.shared.infrastructure.database import Base


class ClientModel(Base):
    """SQLAlchemy model for clients table.

    Maps to the 'clients' table in the database.
    """
    __tablename__ = "clients"

    id = Column(String(26), primary_key=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(50), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
