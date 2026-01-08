from dataclasses import dataclass
from typing import Optional

from src.shared.domain import DomainEvent


@dataclass(frozen=True, kw_only=True)
class ClientCreatedEvent(DomainEvent):
    """Event raised when a new client is created.

    Contains all relevant data about the newly created client.
    """
    client_id: str
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None

    def get_name(self) -> str:
        return "client.created"
