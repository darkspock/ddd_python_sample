from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship

from src.shared.infrastructure.database import Base


class BookingProductModel(Base):
    """SQLAlchemy model for booking_products table."""
    __tablename__ = "booking_products"

    id = Column(String(26), primary_key=True)
    booking_id = Column(
        String(26),
        ForeignKey("bookings.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    product_type = Column(String(50), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price_cents = Column(Integer, nullable=False)

    # Relationship to booking
    booking = relationship("BookingModel", back_populates="products")
