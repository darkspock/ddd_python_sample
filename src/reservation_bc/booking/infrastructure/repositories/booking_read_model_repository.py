from typing import Optional, List, Tuple
from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import func

from ...domain.read_models import BookingListItemRM
from ...domain.value_objects import RestaurantId, ClientId
from ...domain.interfaces import BookingReadModelRepositoryInterface
from ..models import BookingModel, BookingProductModel
from src.client_bc.client.infrastructure.models import ClientModel


class BookingReadModelRepository(BookingReadModelRepositoryInterface):
    """SQLAlchemy implementation for booking read models.

    Uses JOINs with Client table for denormalized queries.
    """

    def __init__(self, session: Session):
        self._session = session

    def find_paginated(
        self,
        restaurant_id: Optional[RestaurantId] = None,
        client_id: Optional[ClientId] = None,
        client_name: Optional[str] = None,
        status: Optional[str] = None,
        date_from: Optional[str] = None,
        date_to: Optional[str] = None,
        limit: int = 20,
        offset: int = 0
    ) -> Tuple[List[BookingListItemRM], int]:
        """Find bookings with filters and pagination."""

        # Base query with JOIN to clients
        query = self._session.query(
            BookingModel,
            ClientModel.name.label("client_name")
        ).join(
            ClientModel,
            BookingModel.client_id == ClientModel.id
        )

        # Apply filters
        if restaurant_id:
            query = query.filter(BookingModel.restaurant_id == restaurant_id.value)

        if client_id:
            query = query.filter(BookingModel.client_id == client_id.value)

        if client_name:
            query = query.filter(ClientModel.name.ilike(f"%{client_name}%"))

        if status:
            query = query.filter(BookingModel.status == status)

        if date_from:
            query = query.filter(BookingModel.date >= date.fromisoformat(date_from))

        if date_to:
            query = query.filter(BookingModel.date <= date.fromisoformat(date_to))

        # Get total count
        total = query.count()

        # Apply pagination and ordering
        query = query.order_by(BookingModel.created_at.desc())
        query = query.offset(offset).limit(limit)

        # Execute and map to read models
        results = query.all()
        items = []

        for booking, client_name_value in results:
            # Calculate total price from products
            total_price = self._calculate_total_price(booking.id)

            items.append(BookingListItemRM(
                id=booking.id,
                client_id=booking.client_id,
                client_name=client_name_value,
                restaurant_id=booking.restaurant_id,
                date=booking.date.isoformat(),
                time=booking.time.strftime("%H:%M"),
                party_size=int(booking.party_size),
                status=booking.status,
                total_price_cents=total_price,
                created_at=booking.created_at
            ))

        return items, total

    def _calculate_total_price(self, booking_id: str) -> int:
        """Calculate total price for a booking from its products."""
        result = self._session.query(
            func.sum(
                BookingProductModel.unit_price_cents * BookingProductModel.quantity
            )
        ).filter(
            BookingProductModel.booking_id == booking_id
        ).scalar()

        return result or 0
