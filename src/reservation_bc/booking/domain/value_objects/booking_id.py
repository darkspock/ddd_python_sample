from dataclasses import dataclass
import ulid


@dataclass(frozen=True)
class BookingId:
    """Value object for unique booking identifier."""
    value: str

    def __post_init__(self) -> None:
        if not self.value:
            raise ValueError("BookingId cannot be empty")
        if len(self.value) != 26:
            raise ValueError("BookingId must be a valid ULID (26 characters)")

    @classmethod
    def generate(cls) -> "BookingId":
        """Generate a new BookingId."""
        return cls(value=str(ulid.ULID()))

    @classmethod
    def from_string(cls, value: str) -> "BookingId":
        """Create BookingId from string."""
        return cls(value=value)

    def __str__(self) -> str:
        return self.value

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BookingId):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        return hash(self.value)
