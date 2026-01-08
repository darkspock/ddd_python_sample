from sqlalchemy import Column, String, DateTime, Text, Date, Time
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from src.shared.infrastructure.database import Base


class BookingModel(Base):
    """SQLAlchemy model for bookings table."""
    __tablename__ = "bookings"

    id = Column(String(26), primary_key=True)
    client_id = Column(String(26), nullable=False, index=True)
    restaurant_id = Column(String(26), nullable=False, index=True)
    date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)
    party_size = Column(String(10), nullable=False)
    status = Column(String(20), nullable=False, index=True)
    special_requests = Column(Text, nullable=True)
    confirmed_at = Column(DateTime, nullable=True)
    cancelled_at = Column(DateTime, nullable=True)
    cancellation_reason = Column(Text, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    no_show_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    # Relationship to products
    products = relationship(
        "BookingProductModel",
        back_populates="booking",
        cascade="all, delete-orphan"
    )
