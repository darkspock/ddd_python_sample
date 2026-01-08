from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class BookingListItemRM:
    """Read model for booking list items.

    Denormalized data structure for efficient querying.
    Includes client name from Client BC for display purposes.
    """
    id: str
    client_id: str
    client_name: str  # Denormalized from Client BC
    restaurant_id: str
    date: str
    time: str
    party_size: int
    status: str
    total_price_cents: int
    created_at: datetime
