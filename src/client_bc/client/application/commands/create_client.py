from dataclasses import dataclass
from typing import Optional

from ...domain.entities import Client
from ...domain.value_objects import ClientId
from ...domain.interfaces import ClientRepositoryInterface
from src.shared.application.interfaces import EventBusInterface


@dataclass(frozen=True)
class CreateClientCommand:
    """Command to create a new client.

    Contains all data needed to create a client.
    ID is generated before dispatch for idempotency.
    """
    id: str
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None


class CreateClientHandler:
    """Handler for creating clients.

    Orchestrates client creation, persistence, and event publishing.
    """

    def __init__(
        self,
        client_repository: ClientRepositoryInterface,
        event_bus: EventBusInterface
    ):
        self._repository = client_repository
        self._event_bus = event_bus

    def handle(self, command: CreateClientCommand) -> None:
        """Handle the create client command.

        Args:
            command: The command with client data.
        """
        # Create client entity
        client = Client.create(
            id=ClientId.from_string(command.id),
            name=command.name,
            email=command.email,
            phone=command.phone
        )

        # Persist
        self._repository.save(client)

        # Publish events
        events = client.release_events()
        self._event_bus.publish(events)
