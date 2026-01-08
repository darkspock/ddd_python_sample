from typing import Optional, List
from sqlalchemy.orm import Session

from ...domain.entities import Booking, BookingProduct
from ...domain.value_objects import (
    BookingId, BookingProductId, ClientId, RestaurantId,
    PartySize, TimeSlot, Money
)
from ...domain.enums import BookingStatus, ProductType
from ...domain.interfaces import BookingRepositoryInterface
from ...domain.exceptions import BookingNotFoundException
from ..models import BookingModel, BookingProductModel


class BookingRepository(BookingRepositoryInterface):
    """SQLAlchemy implementation of BookingRepositoryInterface."""

    def __init__(self, session: Session):
        self._session = session

    def save(self, booking: Booking) -> None:
        """Save a booking (create or update)."""
        model = self._session.query(BookingModel).filter(
            BookingModel.id == booking.id.value
        ).first()

        if model:
            # Update existing
            model.client_id = booking.client_id.value
            model.restaurant_id = booking.restaurant_id.value
            model.date = booking.time_slot.date
            model.time = booking.time_slot.time
            model.party_size = str(booking.party_size.value)
            model.status = booking.status.value
            model.special_requests = booking.special_requests
            model.confirmed_at = booking.confirmed_at
            model.cancelled_at = booking.cancelled_at
            model.cancellation_reason = booking.cancellation_reason
            model.completed_at = booking.completed_at
            model.no_show_at = booking.no_show_at

            # Update products - delete and recreate
            self._session.query(BookingProductModel).filter(
                BookingProductModel.booking_id == booking.id.value
            ).delete()
            for product in booking.products:
                model.products.append(self._product_to_model(product))
        else:
            # Create new
            model = self._to_model(booking)
            self._session.add(model)

        self._session.commit()

    def find_by_id(self, id: BookingId) -> Optional[Booking]:
        """Find a booking by ID."""
        model = self._session.query(BookingModel).filter(
            BookingModel.id == id.value
        ).first()

        return self._to_entity(model) if model else None

    def get_by_id(self, id: BookingId) -> Booking:
        """Get a booking by ID or raise exception."""
        booking = self.find_by_id(id)
        if booking is None:
            raise BookingNotFoundException(id.value)
        return booking

    def find_by_restaurant_id(self, restaurant_id: RestaurantId) -> List[Booking]:
        """Find all bookings for a restaurant."""
        models = self._session.query(BookingModel).filter(
            BookingModel.restaurant_id == restaurant_id.value
        ).all()

        return [self._to_entity(m) for m in models]

    def _to_entity(self, model: BookingModel) -> Booking:
        """Convert SQLAlchemy model to domain entity."""
        products = [
            self._product_to_entity(p, BookingId.from_string(model.id))
            for p in model.products
        ]

        return Booking.reconstitute(
            id=BookingId.from_string(model.id),
            client_id=ClientId.from_string(model.client_id),
            restaurant_id=RestaurantId.from_string(model.restaurant_id),
            time_slot=TimeSlot.create(model.date, model.time),
            party_size=PartySize.from_int(int(model.party_size)),
            status=BookingStatus(model.status),
            special_requests=model.special_requests,
            confirmed_at=model.confirmed_at,
            cancelled_at=model.cancelled_at,
            cancellation_reason=model.cancellation_reason,
            completed_at=model.completed_at,
            no_show_at=model.no_show_at,
            products=products,
            created_at=model.created_at
        )

    def _product_to_entity(
        self,
        model: BookingProductModel,
        booking_id: BookingId
    ) -> BookingProduct:
        """Convert product model to entity."""
        return BookingProduct.reconstitute(
            id=BookingProductId.from_string(model.id),
            booking_id=booking_id,
            product_type=ProductType(model.product_type),
            quantity=model.quantity,
            unit_price=Money.from_cents(model.unit_price_cents)
        )

    def _to_model(self, entity: Booking) -> BookingModel:
        """Convert domain entity to SQLAlchemy model."""
        model = BookingModel(
            id=entity.id.value,
            client_id=entity.client_id.value,
            restaurant_id=entity.restaurant_id.value,
            date=entity.time_slot.date,
            time=entity.time_slot.time,
            party_size=str(entity.party_size.value),
            status=entity.status.value,
            special_requests=entity.special_requests,
            confirmed_at=entity.confirmed_at,
            cancelled_at=entity.cancelled_at,
            cancellation_reason=entity.cancellation_reason,
            completed_at=entity.completed_at,
            no_show_at=entity.no_show_at,
            created_at=entity.created_at
        )

        for product in entity.products:
            model.products.append(self._product_to_model(product))

        return model

    def _product_to_model(self, entity: BookingProduct) -> BookingProductModel:
        """Convert product entity to model."""
        return BookingProductModel(
            id=entity.id.value,
            booking_id=entity.booking_id.value,
            product_type=entity.product_type.value,
            quantity=entity.quantity,
            unit_price_cents=entity.unit_price.amount_cents
        )
