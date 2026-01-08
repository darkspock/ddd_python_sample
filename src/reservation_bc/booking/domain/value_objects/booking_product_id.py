from dataclasses import dataclass
import ulid


@dataclass(frozen=True)
class BookingProductId:
    """Value object for booking product line item identifier."""
    value: str

    def __post_init__(self) -> None:
        if not self.value:
            raise ValueError("BookingProductId cannot be empty")
        if len(self.value) != 26:
            raise ValueError("BookingProductId must be a valid ULID (26 characters)")

    @classmethod
    def generate(cls) -> "BookingProductId":
        """Generate a new BookingProductId."""
        return cls(value=str(ulid.ULID()))

    @classmethod
    def from_string(cls, value: str) -> "BookingProductId":
        """Create BookingProductId from string."""
        return cls(value=value)

    def __str__(self) -> str:
        return self.value

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BookingProductId):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        return hash(self.value)
