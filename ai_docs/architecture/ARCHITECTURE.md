# System Architecture

## Overview

This is a Domain-Driven Design (DDD) implementation for a restaurant booking system using Python, FastAPI, and SQLAlchemy.

## Architecture Layers

```
┌─────────────────────────────────────────────────────────────┐
│                    Adapters Layer                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │              HTTP (FastAPI)                          │    │
│  │  Routers → Controllers → Schemas (Pydantic)         │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                  Application Layer                           │
│  ┌─────────────────┐  ┌─────────────────┐  ┌────────────┐   │
│  │    Commands     │  │     Queries     │  │    DTOs    │   │
│  │   + Handlers    │  │   + Handlers    │  │            │   │
│  └─────────────────┘  └─────────────────┘  └────────────┘   │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Domain Layer                              │
│  ┌──────────┐ ┌──────────────┐ ┌────────┐ ┌────────────┐   │
│  │ Entities │ │ Value Objects│ │ Events │ │ Interfaces │   │
│  │(Aggregates)│ │              │ │        │ │(Repository)│   │
│  └──────────┘ └──────────────┘ └────────┘ └────────────┘   │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                 Infrastructure Layer                         │
│  ┌─────────────────┐  ┌─────────────────┐  ┌────────────┐   │
│  │  Repositories   │  │ SQLAlchemy      │  │  Event Bus │   │
│  │(Implementation) │  │ Models          │  │            │   │
│  └─────────────────┘  └─────────────────┘  └────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Bounded Contexts

### Client BC (`src/client_bc/`)
Manages client information for the booking system.

**Aggregate:** Client
- Entity with name, email, phone
- Events: ClientCreatedEvent

### Reservation BC (`src/reservation_bc/`)
Manages restaurant bookings.

**Aggregate:** Booking (with BookingProduct as child entity)
- Status transitions: PENDING → CONFIRMED → COMPLETED/CANCELLED/NO_SHOW
- Value Objects: BookingId, PartySize, Money, TimeSlot
- Events: BookingCreated, BookingConfirmed, BookingCancelled, BookingCompleted, BookingMarkedNoShow

## Data Flow

### Command Flow (Write)
```
HTTP Request
    ↓
Router (validates with Pydantic)
    ↓
Controller (creates Command, calls Handler)
    ↓
Handler (loads entity, calls business method, saves, publishes events)
    ↓
Repository (persists to database)
    ↓
Event Bus (publishes domain events)
    ↓
HTTP Response (DTO → Response Schema)
```

### Query Flow (Read)
```
HTTP Request
    ↓
Router (validates with Pydantic)
    ↓
Controller (creates Query, calls Handler)
    ↓
Handler (queries repository, returns DTO)
    ↓
HTTP Response (DTO → Response Schema)
```

## Dependency Direction

Dependencies always point inward:
- Adapters depend on Application
- Application depends on Domain
- Infrastructure depends on Domain
- Domain has NO external dependencies

## Key Technologies

| Layer | Technology |
|-------|------------|
| HTTP | FastAPI |
| Validation | Pydantic |
| ORM | SQLAlchemy 2.0 |
| Database | SQLite (dev) / PostgreSQL (prod) |
| IDs | ULID (26 characters) |
| Testing | pytest |
