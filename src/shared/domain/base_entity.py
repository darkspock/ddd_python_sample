from dataclasses import dataclass, field
from typing import List

from .domain_event import DomainEvent


@dataclass(kw_only=True)
class BaseEntity:
    """Base class for all domain entities.

    Provides domain event recording capabilities.
    Events are recorded during state changes and released after persistence.
    """
    _domain_events: List[DomainEvent] = field(default_factory=list, repr=False, compare=False)

    def record_event(self, event: DomainEvent) -> None:
        """Record a domain event.

        Events are stored until released after successful persistence.
        """
        # Avoid duplicate events of the same type
        event_type = type(event)
        self._domain_events = [e for e in self._domain_events if type(e) != event_type]
        self._domain_events.append(event)

    def release_events(self) -> List[DomainEvent]:
        """Release and clear all recorded events.

        Call this after successful persistence to publish events.
        """
        events = self._domain_events.copy()
        self._domain_events.clear()
        return events

    def has_events(self) -> bool:
        """Check if there are pending events."""
        return len(self._domain_events) > 0
