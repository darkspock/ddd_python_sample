# DDD Patterns Reference

## Value Objects

Immutable objects identified by their attributes, not identity.

### Pattern
```python
from dataclasses import dataclass
import ulid

@dataclass(frozen=True)
class BookingId:
    """Value object for unique booking identifier."""
    value: str

    def __post_init__(self) -> None:
        # Validation goes here
        if not self.value:
            raise ValueError("BookingId cannot be empty")
        if len(self.value) != 26:
            raise ValueError("BookingId must be a valid ULID (26 characters)")

    @classmethod
    def generate(cls) -> "BookingId":
        """Factory method to generate new ID."""
        return cls(value=str(ulid.new()))

    @classmethod
    def from_string(cls, value: str) -> "BookingId":
        """Factory method to create from existing string."""
        return cls(value=value)

    def __str__(self) -> str:
        return self.value

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BookingId):
            return False
        return self.value == other.value

    def __hash__(self) -> int:
        return hash(self.value)
```

### Key Rules
- Always use `@dataclass(frozen=True)` for immutability
- Validate in `__post_init__`
- Provide factory methods: `generate()`, `from_string()`, `from_int()`, etc.
- Implement `__eq__` and `__hash__` for use in sets/dicts
- Raise domain exceptions for validation failures

---

## Entities

Objects with identity that can change over time.

### Pattern
```python
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List

from src.shared.domain import BaseEntity, DomainEvent

@dataclass
class Booking(BaseEntity):
    """Booking aggregate root."""
    id: BookingId
    client_id: ClientId
    status: BookingStatus
    created_at: datetime = field(default_factory=datetime.utcnow)

    # For domain events (inherited from BaseEntity)
    _domain_events: List[DomainEvent] = field(default_factory=list, repr=False, compare=False)

    @classmethod
    def create(
        cls,
        id: BookingId,
        client_id: ClientId,
        # ... other params
    ) -> "Booking":
        """Factory for NEW entities. Records domain events."""
        entity = cls(
            id=id,
            client_id=client_id,
            status=BookingStatus.PENDING,
            created_at=datetime.utcnow()
        )
        # Record creation event
        entity.record_event(BookingCreatedEvent.from_entity(entity))
        return entity

    @classmethod
    def reconstitute(
        cls,
        id: BookingId,
        client_id: ClientId,
        status: BookingStatus,
        created_at: datetime
    ) -> "Booking":
        """Factory for hydration from persistence. NO events recorded."""
        return cls(
            id=id,
            client_id=client_id,
            status=status,
            created_at=created_at
        )

    # Business methods
    def confirm(self) -> None:
        """Business logic with state validation."""
        if not self.status.can_confirm():
            raise BookingCannotBeConfirmedException(self.id.value, self.status.value)

        self.status = BookingStatus.CONFIRMED
        self.confirmed_at = datetime.utcnow()

        self.record_event(BookingConfirmedEvent.from_entity(self))
```

### Key Rules
- Use `@dataclass` (mutable)
- Two factory methods:
  - `create()` - for NEW entities, records events
  - `reconstitute()` - for hydration, NO events
- Business logic in methods (not external services)
- State validation before transitions
- Record events after successful state changes

---

## Domain Events

Immutable records of something that happened in the domain.

### Pattern
```python
from dataclasses import dataclass, field
from datetime import datetime
from typing import TYPE_CHECKING

from src.shared.domain import DomainEvent

if TYPE_CHECKING:
    from ..entities.booking import Booking

@dataclass(frozen=True)
class BookingConfirmedEvent(DomainEvent):
    """Event raised when a booking is confirmed."""
    booking_id: str
    confirmed_at: datetime
    occurred_at: datetime = field(default_factory=datetime.utcnow)

    def get_name(self) -> str:
        return "booking.confirmed"

    @classmethod
    def from_entity(cls, booking: "Booking") -> "BookingConfirmedEvent":
        """Factory method to create from entity."""
        return cls(
            booking_id=booking.id.value,
            confirmed_at=booking.confirmed_at or datetime.utcnow()
        )
```

### Key Rules
- Use `@dataclass(frozen=True)` for immutability
- Name in past tense (BookingConfirmed, not ConfirmBooking)
- Include all data needed by listeners
- Use primitive types (strings, not value objects)
- Provide `from_entity()` factory method
- Include `occurred_at` timestamp

---

## Repository Interface

Port for persistence (defined in domain, implemented in infrastructure).

### Pattern
```python
from abc import ABC, abstractmethod
from typing import Optional, List

class BookingRepositoryInterface(ABC):
    """Repository interface for Booking aggregate."""

    @abstractmethod
    def save(self, booking: Booking) -> None:
        """Save a booking (create or update)."""
        pass

    @abstractmethod
    def find_by_id(self, id: BookingId) -> Optional[Booking]:
        """Find by ID. Returns None if not found."""
        pass

    @abstractmethod
    def get_by_id(self, id: BookingId) -> Booking:
        """Get by ID. Raises exception if not found."""
        pass
```

### Key Rules
- ABC in domain layer
- Uses domain types (not primitives)
- Two methods for retrieval:
  - `find_by_id()` - returns Optional, None if not found
  - `get_by_id()` - raises exception if not found
- One repository per aggregate

---

## Repository Implementation

### Pattern
```python
from typing import Optional
from sqlalchemy.orm import Session

class BookingRepository(BookingRepositoryInterface):
    """SQLAlchemy implementation."""

    def __init__(self, session: Session):
        self._session = session

    def save(self, booking: Booking) -> None:
        model = self._session.query(BookingModel).filter(
            BookingModel.id == booking.id.value
        ).first()

        if model:
            # Update existing
            model.status = booking.status.value
            # ... update other fields
        else:
            # Create new
            model = self._to_model(booking)
            self._session.add(model)

        self._session.commit()

    def find_by_id(self, id: BookingId) -> Optional[Booking]:
        model = self._session.query(BookingModel).filter(
            BookingModel.id == id.value
        ).first()
        return self._to_entity(model) if model else None

    def _to_entity(self, model: BookingModel) -> Booking:
        """Model → Entity (uses reconstitute, NO events)."""
        return Booking.reconstitute(
            id=BookingId.from_string(model.id),
            # ... other fields
        )

    def _to_model(self, entity: Booking) -> BookingModel:
        """Entity → Model (extracts .value from value objects)."""
        return BookingModel(
            id=entity.id.value,
            # ... other fields
        )
```

### Key Rules
- Implements interface from domain
- Session injected via constructor
- Mapper methods: `_to_entity()`, `_to_model()`
- Extract `.value` from value objects when persisting
- Use `reconstitute()` when loading (not `create()`)

---

## Commands and Handlers

### Pattern
```python
from dataclasses import dataclass

@dataclass(frozen=True)
class CreateBookingCommand:
    """Command to create a new booking."""
    id: str  # Generated before dispatch
    client_id: str
    restaurant_id: str
    date: str
    time: str
    party_size: int


class CreateBookingHandler:
    """Handler for creating bookings."""

    def __init__(
        self,
        booking_repository: BookingRepositoryInterface,
        event_bus: EventBusInterface
    ):
        self._repository = booking_repository
        self._event_bus = event_bus

    def handle(self, command: CreateBookingCommand) -> BookingDto:
        # 1. Create value objects
        time_slot = TimeSlot.from_strings(command.date, command.time)
        party_size = PartySize.from_int(command.party_size)

        # 2. Create entity (uses create(), records events)
        booking = Booking.create(
            id=BookingId.from_string(command.id),
            client_id=ClientId.from_string(command.client_id),
            # ...
        )

        # 3. Persist
        self._repository.save(booking)

        # 4. Publish events
        events = booking.release_events()
        self._event_bus.publish(events)

        # 5. Return DTO
        return BookingDto.from_entity(booking)
```

### Key Rules
- Command: `@dataclass(frozen=True)` with primitive types
- ID generated BEFORE dispatch (for idempotency)
- Handler orchestrates: load → business logic → save → publish events
- Returns DTO (not entity)

---

## Queries and Handlers

### Pattern
```python
@dataclass(frozen=True)
class GetBookingByIdQuery:
    """Query to retrieve a booking by ID."""
    booking_id: str


class GetBookingByIdHandler:
    def __init__(self, repository: BookingRepositoryInterface):
        self._repository = repository

    def handle(self, query: GetBookingByIdQuery) -> BookingDto:
        booking = self._repository.find_by_id(
            BookingId.from_string(query.booking_id)
        )
        if not booking:
            raise BookingNotFoundException(query.booking_id)
        return BookingDto.from_entity(booking)
```

### Key Rules
- Query: `@dataclass(frozen=True)` with primitive types
- Handler returns DTO (never entity)
- Can throw domain exceptions

---

## DTOs

### Pattern
```python
from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..domain.entities import Booking

@dataclass
class BookingDto:
    """Data Transfer Object for Booking."""
    id: str
    client_id: str
    status: str
    # ... all fields as primitives

    @classmethod
    def from_entity(cls, entity: "Booking") -> "BookingDto":
        return cls(
            id=entity.id.value,
            client_id=entity.client_id.value,
            status=entity.status.value,
            # ...
        )
```

### Key Rules
- `@dataclass` (not frozen, just data container)
- Primitive types (strings, not value objects)
- `from_entity()` factory method
- Use TYPE_CHECKING for circular import prevention
