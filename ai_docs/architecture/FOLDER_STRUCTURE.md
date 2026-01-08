# Folder Structure Guide

## Project Root

```
ddd_python_sample/
├── src/                          # Domain source code
│   ├── shared/                   # Shared kernel
│   ├── client_bc/                # Client Bounded Context
│   └── reservation_bc/           # Reservation Bounded Context
├── adapters/                     # Infrastructure adapters
│   └── http/                     # HTTP adapter (FastAPI)
├── tests/                        # Test suite
│   ├── unit/                     # Unit tests
│   └── integration/              # Integration tests
├── ai_docs/                      # AI documentation
├── main.py                       # Application entry point
├── pyproject.toml                # Dependencies
└── README.md                     # Project documentation
```

## Bounded Context Structure

Each bounded context follows this structure:

```
src/{context}_bc/
├── __init__.py
└── {module}/
    ├── __init__.py
    ├── domain/                   # Domain layer (pure business logic)
    │   ├── __init__.py
    │   ├── entities/             # Aggregate roots and entities
    │   │   ├── __init__.py
    │   │   └── {entity}.py
    │   ├── value_objects/        # Immutable value objects
    │   │   ├── __init__.py
    │   │   ├── {entity}_id.py
    │   │   └── {value_object}.py
    │   ├── enums/                # Domain enumerations
    │   │   ├── __init__.py
    │   │   └── {enum}.py
    │   ├── events/               # Domain events
    │   │   ├── __init__.py
    │   │   └── {entity}_{action}_event.py
    │   ├── exceptions/           # Domain exceptions
    │   │   ├── __init__.py
    │   │   └── {exception}.py
    │   ├── interfaces/           # Repository ports (ABC)
    │   │   ├── __init__.py
    │   │   └── {entity}_repository_interface.py
    │   └── read_models/          # Read-only projections
    │       ├── __init__.py
    │       └── {name}_rm.py
    │
    ├── application/              # Application layer (use cases)
    │   ├── __init__.py
    │   ├── commands/             # Write operations
    │   │   ├── __init__.py
    │   │   └── {action}_{entity}.py
    │   ├── queries/              # Read operations
    │   │   ├── __init__.py
    │   │   └── {action}_{entity}.py
    │   └── dtos/                 # Data transfer objects
    │       ├── __init__.py
    │       └── {entity}_dto.py
    │
    └── infrastructure/           # Infrastructure layer
        ├── __init__.py
        ├── models/               # SQLAlchemy ORM models
        │   ├── __init__.py
        │   └── {entity}_model.py
        └── repositories/         # Repository implementations
            ├── __init__.py
            └── {entity}_repository.py
```

## HTTP Adapter Structure

```
adapters/http/api/
├── __init__.py
└── {feature}/
    ├── __init__.py
    ├── schemas/                  # Pydantic request/response models
    │   ├── __init__.py
    │   └── {feature}_schemas.py
    ├── mappers/                  # DTO → Response mapping
    │   ├── __init__.py
    │   └── {feature}_mapper.py
    ├── controllers/              # Request handlers
    │   ├── __init__.py
    │   └── {feature}_controller.py
    └── routers/                  # FastAPI routes
        ├── __init__.py
        └── {feature}_router.py
```

## Shared Kernel Structure

```
src/shared/
├── __init__.py
├── domain/
│   ├── __init__.py
│   ├── base_entity.py            # BaseEntity with event recording
│   ├── domain_event.py           # DomainEvent base class
│   ├── value_objects/
│   │   ├── __init__.py
│   │   └── ulid_id.py            # Base ULID identifier
│   ├── events/
│   │   └── __init__.py
│   └── exceptions/
│       └── __init__.py
├── application/
│   ├── __init__.py
│   └── interfaces/
│       ├── __init__.py
│       ├── command_bus_interface.py
│       ├── query_bus_interface.py
│       └── event_bus_interface.py
└── infrastructure/
    ├── __init__.py
    ├── bus/
    │   ├── __init__.py
    │   └── simple_event_bus.py
    └── database/
        ├── __init__.py
        └── session.py
```

## Test Structure

```
tests/
├── __init__.py
├── conftest.py                   # Shared fixtures
├── unit/
│   ├── __init__.py
│   ├── client_bc/
│   │   └── __init__.py
│   └── reservation_bc/
│       ├── __init__.py
│       ├── test_booking.py
│       └── test_value_objects.py
└── integration/
    ├── __init__.py
    ├── client_bc/
    │   └── __init__.py
    └── reservation_bc/
        └── __init__.py
```

## Adding a New Feature Checklist

When adding a new feature:

1. **Domain Layer** (`src/{bc}/{module}/domain/`)
   - [ ] Create value objects in `value_objects/`
   - [ ] Create entity in `entities/`
   - [ ] Create enums in `enums/` (if needed)
   - [ ] Create domain events in `events/`
   - [ ] Create exceptions in `exceptions/`
   - [ ] Create repository interface in `interfaces/`

2. **Application Layer** (`src/{bc}/{module}/application/`)
   - [ ] Create command + handler in `commands/`
   - [ ] Create query + handler in `queries/`
   - [ ] Create DTO in `dtos/`

3. **Infrastructure Layer** (`src/{bc}/{module}/infrastructure/`)
   - [ ] Create SQLAlchemy model in `models/`
   - [ ] Create repository implementation in `repositories/`

4. **HTTP Layer** (`adapters/http/api/{feature}/`)
   - [ ] Create Pydantic schemas in `schemas/`
   - [ ] Create mapper in `mappers/`
   - [ ] Create controller in `controllers/`
   - [ ] Create router in `routers/`
   - [ ] Register router in `main.py`

5. **Tests** (`tests/`)
   - [ ] Add unit tests in `unit/{bc}/`
   - [ ] Add integration tests in `integration/{bc}/`
