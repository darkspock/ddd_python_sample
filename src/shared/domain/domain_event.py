from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True, kw_only=True)
class DomainEvent(ABC):
    """Base class for all domain events.

    Domain events represent something significant that happened in the domain.
    They are immutable and named in past tense (e.g., BookingCreated).
    """
    occurred_at: datetime = field(default_factory=datetime.utcnow)

    @abstractmethod
    def get_name(self) -> str:
        """Return the event name for identification."""
        pass
