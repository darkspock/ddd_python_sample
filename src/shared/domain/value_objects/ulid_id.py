from dataclasses import dataclass
from typing import TypeVar, Type
import ulid

T = TypeVar("T", bound="UlidId")


@dataclass(frozen=True)
class UlidId:
    """Base class for ULID-based identifiers.

    ULID (Universally Unique Lexicographically Sortable Identifier) provides:
    - 26 character string representation
    - Time-ordered (sortable by creation time)
    - URL-safe characters
    """
    value: str

    def __post_init__(self) -> None:
        if not self.value:
            raise ValueError(f"{self.__class__.__name__} cannot be empty")
        if len(self.value) != 26:
            raise ValueError(f"{self.__class__.__name__} must be 26 characters (ULID)")

    @classmethod
    def generate(cls: Type[T]) -> T:
        """Generate a new ULID identifier."""
        return cls(value=str(ulid.ULID()))

    @classmethod
    def from_string(cls: Type[T], value: str) -> T:
        """Create identifier from string."""
        return cls(value=value)

    def __str__(self) -> str:
        return self.value

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, UlidId):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        return hash(self.value)
