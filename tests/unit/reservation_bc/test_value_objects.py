"""Unit tests for Reservation BC value objects."""
import pytest
from datetime import date, time

from src.reservation_bc.booking.domain.value_objects import (
    BookingId, PartySize, Money, TimeSlot
)
from src.reservation_bc.booking.domain.exceptions import InvalidPartySizeException


class TestBookingId:
    """Tests for BookingId value object."""

    def test_generate_creates_valid_ulid(self) -> None:
        """Should generate a valid 26-character ULID."""
        booking_id = BookingId.generate()
        assert len(booking_id.value) == 26

    def test_from_string_creates_id(self) -> None:
        """Should create BookingId from valid string."""
        booking_id = BookingId.from_string("01HQ1234567890ABCDEFGHIJKL")
        assert booking_id.value == "01HQ1234567890ABCDEFGHIJKL"

    def test_invalid_length_raises_error(self) -> None:
        """Should raise ValueError for invalid ULID length."""
        with pytest.raises(ValueError):
            BookingId.from_string("invalid")

    def test_equality(self) -> None:
        """Should be equal when values match."""
        id1 = BookingId.from_string("01HQ1234567890ABCDEFGHIJKL")
        id2 = BookingId.from_string("01HQ1234567890ABCDEFGHIJKL")
        assert id1 == id2


class TestPartySize:
    """Tests for PartySize value object."""

    def test_valid_party_size(self) -> None:
        """Should create party size with valid values."""
        party_size = PartySize.from_int(4)
        assert party_size.value == 4

    def test_minimum_party_size(self) -> None:
        """Should accept minimum party size of 1."""
        party_size = PartySize.from_int(1)
        assert party_size.value == 1

    def test_maximum_party_size(self) -> None:
        """Should accept maximum party size of 20."""
        party_size = PartySize.from_int(20)
        assert party_size.value == 20

    def test_below_minimum_raises_error(self) -> None:
        """Should raise error for party size below minimum."""
        with pytest.raises(InvalidPartySizeException):
            PartySize.from_int(0)

    def test_above_maximum_raises_error(self) -> None:
        """Should raise error for party size above maximum."""
        with pytest.raises(InvalidPartySizeException):
            PartySize.from_int(21)


class TestMoney:
    """Tests for Money value object."""

    def test_from_cents(self) -> None:
        """Should create money from cents."""
        money = Money.from_cents(1999)
        assert money.amount_cents == 1999
        assert money.to_decimal() == 19.99

    def test_from_decimal(self) -> None:
        """Should create money from decimal."""
        money = Money.from_decimal(19.99)
        assert money.amount_cents == 1999

    def test_add_money(self) -> None:
        """Should add two money values."""
        m1 = Money.from_cents(1000)
        m2 = Money.from_cents(500)
        result = m1.add(m2)
        assert result.amount_cents == 1500

    def test_multiply_money(self) -> None:
        """Should multiply money by quantity."""
        money = Money.from_cents(1000)
        result = money.multiply(3)
        assert result.amount_cents == 3000

    def test_format_money(self) -> None:
        """Should format as currency string."""
        money = Money.from_cents(1999)
        assert money.format() == "$19.99"

    def test_negative_raises_error(self) -> None:
        """Should raise error for negative amount."""
        with pytest.raises(ValueError):
            Money.from_cents(-100)


class TestTimeSlot:
    """Tests for TimeSlot value object."""

    def test_from_strings(self) -> None:
        """Should create time slot from strings."""
        slot = TimeSlot.from_strings("2027-03-15", "19:00")
        assert slot.date == date(2027, 3, 15)
        assert slot.time == time(19, 0)

    def test_date_string(self) -> None:
        """Should return date as ISO string."""
        slot = TimeSlot.from_strings("2027-03-15", "19:00")
        assert slot.date_string() == "2027-03-15"

    def test_time_string(self) -> None:
        """Should return time as HH:MM string."""
        slot = TimeSlot.from_strings("2027-03-15", "19:00")
        assert slot.time_string() == "19:00"

    def test_comparison(self) -> None:
        """Should compare time slots correctly."""
        slot1 = TimeSlot.from_strings("2027-03-15", "19:00")
        slot2 = TimeSlot.from_strings("2027-03-15", "20:00")
        assert slot1 < slot2
