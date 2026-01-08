from dataclasses import dataclass

from ..exceptions import InvalidPartySizeException


@dataclass(frozen=True)
class PartySize:
    """Value object representing the number of guests in a booking.

    Enforces business rules:
    - Minimum: 1 person
    - Maximum: 20 people (configurable for private events)
    """
    value: int

    MIN_SIZE = 1
    MAX_SIZE = 20

    def __post_init__(self) -> None:
        if self.value < self.MIN_SIZE:
            raise InvalidPartySizeException(
                f"Party size must be at least {self.MIN_SIZE}"
            )
        if self.value > self.MAX_SIZE:
            raise InvalidPartySizeException(
                f"Party size cannot exceed {self.MAX_SIZE}"
            )

    @classmethod
    def from_int(cls, value: int) -> "PartySize":
        """Create PartySize from integer."""
        return cls(value=value)

    def __int__(self) -> int:
        return self.value

    def __str__(self) -> str:
        return str(self.value)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PartySize):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        return hash(self.value)
