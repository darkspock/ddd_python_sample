from dataclasses import dataclass
from datetime import datetime
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from ...domain.entities import Client


@dataclass
class ClientDto:
    """Data Transfer Object for Client entity.

    Used to transfer client data across layer boundaries.
    """
    id: str
    name: str
    email: Optional[str]
    phone: Optional[str]
    created_at: datetime

    @classmethod
    def from_entity(cls, entity: "Client") -> "ClientDto":
        """Create DTO from Client entity.

        Args:
            entity: The Client entity to convert.

        Returns:
            ClientDto with entity data.
        """
        return cls(
            id=entity.id.value,
            name=entity.name,
            email=entity.email,
            phone=entity.phone,
            created_at=entity.created_at
        )
