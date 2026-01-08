from typing import List, Dict, Callable, Type

from ...domain.domain_event import DomainEvent
from ...application.interfaces import EventBusInterface


class SimpleEventBus(EventBusInterface):
    """Simple in-memory event bus implementation.

    Events are published synchronously to registered listeners.
    For production, consider using a message queue like RabbitMQ or Redis.
    """

    def __init__(self) -> None:
        self._listeners: Dict[Type[DomainEvent], List[Callable[[DomainEvent], None]]] = {}

    def subscribe(
        self,
        event_type: Type[DomainEvent],
        listener: Callable[[DomainEvent], None]
    ) -> None:
        """Subscribe a listener to an event type.

        Args:
            event_type: The type of event to listen for.
            listener: The callback function to invoke.
        """
        if event_type not in self._listeners:
            self._listeners[event_type] = []
        self._listeners[event_type].append(listener)

    def publish(self, events: List[DomainEvent]) -> None:
        """Publish multiple domain events.

        Args:
            events: List of domain events to publish.
        """
        for event in events:
            self.publish_single(event)

    def publish_single(self, event: DomainEvent) -> None:
        """Publish a single domain event.

        Args:
            event: The domain event to publish.
        """
        event_type = type(event)
        listeners = self._listeners.get(event_type, [])
        for listener in listeners:
            listener(event)
