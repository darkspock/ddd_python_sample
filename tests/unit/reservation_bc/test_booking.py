"""Unit tests for Booking entity."""
import pytest
from datetime import date, time

from src.reservation_bc.booking.domain.entities import Booking
from src.reservation_bc.booking.domain.value_objects import (
    BookingId, ClientId, RestaurantId, PartySize, TimeSlot
)
from src.reservation_bc.booking.domain.enums import BookingStatus, ProductType
from src.reservation_bc.booking.domain.events import (
    BookingCreatedEvent, BookingConfirmedEvent, BookingCancelledEvent
)
from src.reservation_bc.booking.domain.exceptions import (
    BookingCannotBeConfirmedException,
    BookingCannotBeCancelledException,
)


class TestBookingCreation:
    """Tests for Booking.create() factory method."""

    def test_create_booking_with_valid_data(self) -> None:
        """Should create a booking with PENDING status."""
        booking = Booking.create(
            id=BookingId.generate(),
            client_id=ClientId.from_string("01HQ1234567890ABCDEFGHIJKL"),
            restaurant_id=RestaurantId.generate(),
            time_slot=TimeSlot.from_strings("2027-03-15", "19:00"),
            party_size=PartySize.from_int(4)
        )

        assert booking.status == BookingStatus.PENDING
        assert booking.party_size.value == 4
        assert booking.has_events()

    def test_create_booking_records_event(self) -> None:
        """Should record BookingCreatedEvent."""
        booking = Booking.create(
            id=BookingId.generate(),
            client_id=ClientId.from_string("01HQ1234567890ABCDEFGHIJKL"),
            restaurant_id=RestaurantId.generate(),
            time_slot=TimeSlot.from_strings("2027-03-15", "19:00"),
            party_size=PartySize.from_int(4)
        )

        events = booking.release_events()
        assert len(events) == 1
        assert isinstance(events[0], BookingCreatedEvent)


class TestBookingConfirmation:
    """Tests for Booking.confirm() method."""

    def test_confirm_pending_booking(self) -> None:
        """Should confirm a pending booking."""
        booking = Booking.create(
            id=BookingId.generate(),
            client_id=ClientId.from_string("01HQ1234567890ABCDEFGHIJKL"),
            restaurant_id=RestaurantId.generate(),
            time_slot=TimeSlot.from_strings("2027-03-15", "19:00"),
            party_size=PartySize.from_int(4)
        )
        booking.release_events()  # Clear creation event

        booking.confirm()

        assert booking.status == BookingStatus.CONFIRMED
        assert booking.confirmed_at is not None
        events = booking.release_events()
        assert len(events) == 1
        assert isinstance(events[0], BookingConfirmedEvent)

    def test_cannot_confirm_cancelled_booking(self) -> None:
        """Should raise exception when confirming cancelled booking."""
        booking = Booking.create(
            id=BookingId.generate(),
            client_id=ClientId.from_string("01HQ1234567890ABCDEFGHIJKL"),
            restaurant_id=RestaurantId.generate(),
            time_slot=TimeSlot.from_strings("2027-03-15", "19:00"),
            party_size=PartySize.from_int(4)
        )
        booking.cancel()

        with pytest.raises(BookingCannotBeConfirmedException):
            booking.confirm()


class TestBookingCancellation:
    """Tests for Booking.cancel() method."""

    def test_cancel_pending_booking(self) -> None:
        """Should cancel a pending booking."""
        booking = Booking.create(
            id=BookingId.generate(),
            client_id=ClientId.from_string("01HQ1234567890ABCDEFGHIJKL"),
            restaurant_id=RestaurantId.generate(),
            time_slot=TimeSlot.from_strings("2027-03-15", "19:00"),
            party_size=PartySize.from_int(4)
        )
        booking.release_events()

        booking.cancel("Changed plans")

        assert booking.status == BookingStatus.CANCELLED
        assert booking.cancellation_reason == "Changed plans"
        events = booking.release_events()
        assert len(events) == 1
        assert isinstance(events[0], BookingCancelledEvent)

    def test_cannot_cancel_completed_booking(self) -> None:
        """Should raise exception when cancelling completed booking."""
        booking = Booking.create(
            id=BookingId.generate(),
            client_id=ClientId.from_string("01HQ1234567890ABCDEFGHIJKL"),
            restaurant_id=RestaurantId.generate(),
            time_slot=TimeSlot.from_strings("2027-03-15", "19:00"),
            party_size=PartySize.from_int(4)
        )
        booking.confirm()
        booking.complete()

        with pytest.raises(BookingCannotBeCancelledException):
            booking.cancel()


class TestBookingProducts:
    """Tests for booking products."""

    def test_add_product_to_booking(self) -> None:
        """Should add products and calculate total price."""
        booking = Booking.create(
            id=BookingId.generate(),
            client_id=ClientId.from_string("01HQ1234567890ABCDEFGHIJKL"),
            restaurant_id=RestaurantId.generate(),
            time_slot=TimeSlot.from_strings("2027-03-15", "19:00"),
            party_size=PartySize.from_int(4)
        )

        booking.add_product(ProductType.MENU, 4)
        booking.add_product(ProductType.BOTTLE_OF_WINE, 2)

        products = booking.get_products()
        assert len(products) == 2

        # Menu: 4 x $45.00 = $180.00 (18000 cents)
        # Wine: 2 x $35.00 = $70.00 (7000 cents)
        # Total: $250.00 (25000 cents)
        total = booking.get_total_price()
        assert total.amount_cents == 25000
