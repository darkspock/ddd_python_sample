from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    """Value object representing monetary amounts.

    Stores amounts in cents to avoid floating-point precision issues.
    """
    amount_cents: int

    def __post_init__(self) -> None:
        if self.amount_cents < 0:
            raise ValueError("Money amount cannot be negative")

    @classmethod
    def from_cents(cls, cents: int) -> "Money":
        """Create Money from cents."""
        return cls(amount_cents=cents)

    @classmethod
    def from_decimal(cls, amount: float) -> "Money":
        """Create Money from decimal amount (e.g., 19.99)."""
        return cls(amount_cents=round(amount * 100))

    @classmethod
    def zero(cls) -> "Money":
        """Create zero Money."""
        return cls(amount_cents=0)

    def add(self, other: "Money") -> "Money":
        """Add two Money values."""
        return Money(amount_cents=self.amount_cents + other.amount_cents)

    def multiply(self, quantity: int) -> "Money":
        """Multiply Money by quantity."""
        return Money(amount_cents=self.amount_cents * quantity)

    def to_decimal(self) -> float:
        """Convert to decimal representation."""
        return self.amount_cents / 100

    def format(self, currency: str = "$") -> str:
        """Format as currency string."""
        return f"{currency}{self.to_decimal():.2f}"

    def __int__(self) -> int:
        return self.amount_cents

    def __str__(self) -> str:
        return self.format()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return False
        return self.amount_cents == other.amount_cents

    def __hash__(self) -> int:
        return hash(self.amount_cents)

    def __lt__(self, other: "Money") -> bool:
        return self.amount_cents < other.amount_cents

    def __le__(self, other: "Money") -> bool:
        return self.amount_cents <= other.amount_cents

    def __gt__(self, other: "Money") -> bool:
        return self.amount_cents > other.amount_cents

    def __ge__(self, other: "Money") -> bool:
        return self.amount_cents >= other.amount_cents
