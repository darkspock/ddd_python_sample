from dataclasses import dataclass
from datetime import date, time, datetime

from ..exceptions import BookingInPastException, BookingOutsideHoursException


@dataclass(frozen=True)
class TimeSlot:
    """Value object representing a booking date and time.

    Encapsulates both the date and time of a reservation.
    Enforces business rules:
    - Cannot book in the past
    - Must be within restaurant hours (12:00 - 22:00)
    """
    date: date
    time: time

    OPENING_HOUR = 12
    CLOSING_HOUR = 22

    def __post_init__(self) -> None:
        if self.date is None:
            raise ValueError("TimeSlot date cannot be None")
        if self.time is None:
            raise ValueError("TimeSlot time cannot be None")

        # Business rule: Cannot book in the past
        booking_datetime = datetime.combine(self.date, self.time)
        if booking_datetime < datetime.now():
            raise BookingInPastException(
                date=self.date.isoformat(),
                time=self.time.strftime("%H:%M")
            )

        # Business rule: Must be within restaurant hours
        if self.time.hour < self.OPENING_HOUR or self.time.hour >= self.CLOSING_HOUR:
            raise BookingOutsideHoursException(
                time=self.time.strftime("%H:%M")
            )

    @classmethod
    def create(cls, booking_date: date, booking_time: time) -> "TimeSlot":
        """Create a TimeSlot from date and time."""
        return cls(date=booking_date, time=booking_time)

    @classmethod
    def from_datetime(cls, dt: datetime) -> "TimeSlot":
        """Create a TimeSlot from a datetime."""
        return cls(date=dt.date(), time=dt.time())

    @classmethod
    def from_strings(cls, date_str: str, time_str: str) -> "TimeSlot":
        """Create a TimeSlot from string representations.

        Args:
            date_str: Date in YYYY-MM-DD format.
            time_str: Time in HH:MM format.
        """
        booking_date = date.fromisoformat(date_str)
        booking_time = time.fromisoformat(time_str)
        return cls(date=booking_date, time=booking_time)

    def to_datetime(self) -> datetime:
        """Convert to datetime."""
        return datetime.combine(self.date, self.time)

    def date_string(self) -> str:
        """Get date as ISO format string."""
        return self.date.isoformat()

    def time_string(self) -> str:
        """Get time as string (HH:MM)."""
        return self.time.strftime("%H:%M")

    def __str__(self) -> str:
        return f"{self.date_string()} {self.time_string()}"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TimeSlot):
            return False
        return self.date == other.date and self.time == other.time

    def __hash__(self) -> int:
        return hash((self.date, self.time))

    def __lt__(self, other: "TimeSlot") -> bool:
        return self.to_datetime() < other.to_datetime()

    def __le__(self, other: "TimeSlot") -> bool:
        return self.to_datetime() <= other.to_datetime()

    def __gt__(self, other: "TimeSlot") -> bool:
        return self.to_datetime() > other.to_datetime()

    def __ge__(self, other: "TimeSlot") -> bool:
        return self.to_datetime() >= other.to_datetime()
