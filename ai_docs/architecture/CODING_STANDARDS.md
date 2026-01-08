# Coding Standards

## Naming Conventions

### Files

| Type | Pattern | Example |
|------|---------|---------|
| Value Object | `{name}.py` | `party_size.py` |
| ID Value Object | `{entity}_id.py` | `booking_id.py` |
| Entity | `{entity}.py` | `booking.py` |
| Enum | `{name}.py` | `booking_status.py` |
| Event | `{entity}_{action}_event.py` | `booking_confirmed_event.py` |
| Exception | `{description}_exception.py` | `booking_not_found_exception.py` |
| Interface | `{entity}_repository_interface.py` | `booking_repository_interface.py` |
| Repository | `{entity}_repository.py` | `booking_repository.py` |
| Model | `{entity}_model.py` | `booking_model.py` |
| Command | `{action}_{entity}.py` | `create_booking.py` |
| Query | `{action}_{entity}.py` | `get_booking_by_id.py` |
| DTO | `{entity}_dto.py` | `booking_dto.py` |
| Read Model | `{name}_rm.py` | `booking_list_item_rm.py` |
| Schema | `{feature}_schemas.py` | `booking_schemas.py` |
| Controller | `{feature}_controller.py` | `booking_controller.py` |
| Router | `{feature}_router.py` | `booking_router.py` |
| Mapper | `{feature}_mapper.py` | `booking_mapper.py` |
| Test | `test_{name}.py` | `test_booking.py` |

### Classes

| Type | Pattern | Example |
|------|---------|---------|
| Value Object | `{Name}` | `PartySize`, `BookingId` |
| Entity | `{EntityName}` | `Booking`, `Client` |
| Enum | `{Name}` | `BookingStatus`, `ProductType` |
| Event | `{Entity}{Action}Event` | `BookingConfirmedEvent` |
| Exception | `{Description}Exception` | `BookingNotFoundException` |
| Interface | `{Entity}RepositoryInterface` | `BookingRepositoryInterface` |
| Repository | `{Entity}Repository` | `BookingRepository` |
| Model | `{Entity}Model` | `BookingModel` |
| Command | `{Action}{Entity}Command` | `CreateBookingCommand` |
| Handler | `{Action}{Entity}Handler` | `CreateBookingHandler` |
| Query | `{Action}{Entity}Query` | `GetBookingByIdQuery` |
| DTO | `{Entity}Dto` | `BookingDto` |
| Read Model | `{Name}RM` | `BookingListItemRM` |
| Request Schema | `{Action}{Entity}Request` | `CreateBookingRequest` |
| Response Schema | `{Entity}Response` | `BookingResponse` |
| Controller | `{Feature}Controller` | `BookingController` |
| Mapper | `{Feature}Mapper` | `BookingMapper` |

### Methods

| Type | Pattern | Example |
|------|---------|---------|
| Factory (new) | `create()` | `Booking.create()` |
| Factory (hydrate) | `reconstitute()` | `Booking.reconstitute()` |
| Factory (generate) | `generate()` | `BookingId.generate()` |
| Factory (from value) | `from_{type}()` | `from_string()`, `from_int()` |
| DTO factory | `from_entity()` | `BookingDto.from_entity()` |
| Event factory | `from_entity()` | `BookingCreatedEvent.from_entity()` |
| Repo find | `find_by_{field}()` | `find_by_id()` |
| Repo get | `get_by_{field}()` | `get_by_id()` |
| Repo save | `save()` | `repository.save(entity)` |
| Mapper to entity | `_to_entity()` | `self._to_entity(model)` |
| Mapper to model | `_to_model()` | `self._to_model(entity)` |
| Business logic | Verb | `confirm()`, `cancel()`, `complete()` |

## Code Style

### Imports

```python
# Standard library
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List, TYPE_CHECKING

# Third-party
from sqlalchemy.orm import Session
import ulid

# Local - absolute imports
from src.shared.domain import BaseEntity, DomainEvent
from src.reservation_bc.booking.domain.value_objects import BookingId

# Type checking imports (avoid circular imports)
if TYPE_CHECKING:
    from ..entities.booking import Booking
```

### Type Hints

Always use type hints:

```python
def find_by_id(self, id: BookingId) -> Optional[Booking]:
    """Find a booking by ID."""
    pass

def handle(self, command: CreateBookingCommand) -> BookingDto:
    """Handle the command."""
    pass
```

### Docstrings

Use docstrings for public methods:

```python
def confirm(self) -> None:
    """Confirm the booking.

    Changes status from PENDING to CONFIRMED.

    Raises:
        BookingCannotBeConfirmedException: If not in PENDING status.
    """
    pass
```

### Dataclass Patterns

```python
# Value Object (immutable)
@dataclass(frozen=True)
class BookingId:
    value: str

# Entity (mutable)
@dataclass
class Booking(BaseEntity):
    id: BookingId
    status: BookingStatus
    _domain_events: List[DomainEvent] = field(default_factory=list, repr=False, compare=False)

# Command (immutable)
@dataclass(frozen=True)
class CreateBookingCommand:
    id: str
    client_id: str

# DTO (mutable, just data)
@dataclass
class BookingDto:
    id: str
    status: str
```

### Error Handling

Use domain exceptions:

```python
# Define in domain/exceptions/
class BookingNotFoundException(Exception):
    def __init__(self, booking_id: str):
        self.booking_id = booking_id
        super().__init__(f"Booking with id '{booking_id}' not found")

# Raise in domain or application layer
def get_by_id(self, id: BookingId) -> Booking:
    booking = self.find_by_id(id)
    if booking is None:
        raise BookingNotFoundException(id.value)
    return booking

# Handle in HTTP layer
@router.get("/{booking_id}")
def get_booking(booking_id: str):
    try:
        return controller.get_booking(booking_id)
    except BookingNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
```

## ULID Format

All entity IDs use ULID (26 characters):

```python
import ulid

# Generate
id = str(ulid.new())  # "01HQ1234567890ABCDEFGHIJK"

# Validate
if len(value) != 26:
    raise ValueError("Must be valid ULID (26 characters)")
```

## Pydantic Schemas

For HTTP layer validation:

```python
from pydantic import BaseModel, Field

class CreateBookingRequest(BaseModel):
    """Request schema for creating a booking."""
    client_id: str = Field(..., min_length=26, max_length=26)
    date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    party_size: int = Field(..., ge=1, le=20)

class BookingResponse(BaseModel):
    """Response schema for a booking."""
    id: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
```

## Testing

### Unit Tests
```python
class TestBookingCreation:
    """Tests for Booking.create() factory method."""

    def test_create_booking_with_valid_data(self) -> None:
        """Should create a booking with PENDING status."""
        booking = Booking.create(
            id=BookingId.generate(),
            # ...
        )
        assert booking.status == BookingStatus.PENDING
```

### Test Naming
- Files: `test_{module}.py`
- Classes: `Test{Feature}`
- Methods: `test_{action}_{expected_result}`
