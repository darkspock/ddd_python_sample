from dataclasses import dataclass
import ulid


@dataclass(frozen=True)
class RestaurantId:
    """Value object for restaurant identifier."""
    value: str

    def __post_init__(self) -> None:
        if not self.value:
            raise ValueError("RestaurantId cannot be empty")
        if len(self.value) != 26:
            raise ValueError("RestaurantId must be a valid ULID (26 characters)")

    @classmethod
    def generate(cls) -> "RestaurantId":
        """Generate a new RestaurantId."""
        return cls(value=str(ulid.ULID()))

    @classmethod
    def from_string(cls, value: str) -> "RestaurantId":
        """Create RestaurantId from string."""
        return cls(value=value)

    def __str__(self) -> str:
        return self.value

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, RestaurantId):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        return hash(self.value)
