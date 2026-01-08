from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List

from src.shared.domain import BaseEntity, DomainEvent
from ..value_objects import ClientId
from ..events import ClientCreatedEvent


@dataclass
class Client(BaseEntity):
    """Client entity representing a customer in the booking system.

    This is an aggregate root that encapsulates client data and behavior.
    """
    id: ClientId
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.utcnow)

    # Inherited from BaseEntity
    _domain_events: List[DomainEvent] = field(default_factory=list, repr=False, compare=False)

    @classmethod
    def create(
        cls,
        id: ClientId,
        name: str,
        email: Optional[str] = None,
        phone: Optional[str] = None
    ) -> "Client":
        """Factory method for creating a new client.

        Creates a new client and records the ClientCreatedEvent.

        Args:
            id: The unique identifier for the client.
            name: The client's name.
            email: Optional email address.
            phone: Optional phone number.

        Returns:
            A new Client instance with ClientCreatedEvent recorded.
        """
        client = cls(
            id=id,
            name=name,
            email=email,
            phone=phone,
            created_at=datetime.utcnow()
        )

        client.record_event(
            ClientCreatedEvent(
                client_id=id.value,
                name=name,
                email=email,
                phone=phone
            )
        )

        return client

    @classmethod
    def reconstitute(
        cls,
        id: ClientId,
        name: str,
        email: Optional[str],
        phone: Optional[str],
        created_at: datetime
    ) -> "Client":
        """Reconstitute a client from persistence.

        Does not record events - used only for hydration from database.

        Args:
            id: The client's identifier.
            name: The client's name.
            email: Optional email address.
            phone: Optional phone number.
            created_at: When the client was created.

        Returns:
            A Client instance without any recorded events.
        """
        return cls(
            id=id,
            name=name,
            email=email,
            phone=phone,
            created_at=created_at
        )

    def update_contact_info(
        self,
        email: Optional[str] = None,
        phone: Optional[str] = None
    ) -> None:
        """Update the client's contact information.

        Args:
            email: New email address (or None to keep existing).
            phone: New phone number (or None to keep existing).
        """
        if email is not None:
            self.email = email
        if phone is not None:
            self.phone = phone
