"""
DDD Python Sample - Restaurant Booking System

A complete example of Domain-Driven Design implementation in Python
following the patterns from the aicheck project.
"""
from fastapi import FastAPI

from src.shared.infrastructure.database import Base, engine
from adapters.http.api.clients.routers import router as clients_router
from adapters.http.api.bookings.routers import router as bookings_router


# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="DDD Python Sample",
    description="Restaurant booking system with Domain-Driven Design",
    version="1.0.0",
)

# Include routers
app.include_router(clients_router, prefix="/api")
app.include_router(bookings_router, prefix="/api")


@app.get("/health")
def health_check() -> dict:
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
