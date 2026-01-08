from dataclasses import dataclass
import ulid


@dataclass(frozen=True)
class ClientId:
    """Value object representing a unique client identifier.

    Uses ULID format for globally unique, time-sortable IDs.
    """
    value: str

    def __post_init__(self) -> None:
        if not self.value:
            raise ValueError("ClientId cannot be empty")
        if len(self.value) != 26:
            raise ValueError("ClientId must be a valid ULID (26 characters)")

    @classmethod
    def generate(cls) -> "ClientId":
        """Generate a new ClientId."""
        return cls(value=str(ulid.ULID()))

    @classmethod
    def from_string(cls, value: str) -> "ClientId":
        """Create ClientId from string."""
        return cls(value=value)

    def __str__(self) -> str:
        return self.value

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ClientId):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        return hash(self.value)
