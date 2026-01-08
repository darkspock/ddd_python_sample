from abc import ABC, abstractmethod
from typing import List

from ...domain.domain_event import DomainEvent


class EventBusInterface(ABC):
    """Interface for the event bus.

    Publishes domain events to registered listeners.
    """

    @abstractmethod
    def publish(self, events: List[DomainEvent]) -> None:
        """Publish domain events.

        Args:
            events: List of domain events to publish.
        """
        pass

    @abstractmethod
    def publish_single(self, event: DomainEvent) -> None:
        """Publish a single domain event.

        Args:
            event: The domain event to publish.
        """
        pass
