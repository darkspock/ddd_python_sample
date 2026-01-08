from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from src.shared.infrastructure.database import get_session
from src.shared.infrastructure.bus import CommandBus, QueryBus
from src.reservation_bc.booking.domain.exceptions import (
    BookingNotFoundException,
    BookingCannotBeConfirmedException,
    BookingCannotBeCancelledException,
    InvalidPartySizeException,
    BookingInPastException,
    BookingOutsideHoursException,
)
from core.containers import AppContainer

from ..controllers import BookingController
from ..schemas import (
    CreateBookingRequest,
    CancelBookingRequest,
    BookingResponse,
    BookingListResponse,
)


router = APIRouter(prefix="/bookings", tags=["bookings"])


def get_controller(session: Session = Depends(get_session)) -> BookingController:
    """Dependency injection for BookingController with buses."""
    container = AppContainer(session)
    command_bus = CommandBus(container)
    query_bus = QueryBus(container)

    return BookingController(
        command_bus=command_bus,
        query_bus=query_bus,
    )


@router.post("", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
def create_booking(
    request: CreateBookingRequest,
    controller: BookingController = Depends(get_controller)
) -> BookingResponse:
    """Create a new booking."""
    try:
        return controller.create_booking(request)
    except InvalidPartySizeException as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except BookingInPastException as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except BookingOutsideHoursException as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("", response_model=BookingListResponse)
def index_bookings(
    restaurant_id: Optional[str] = Query(None),
    client_id: Optional[str] = Query(None),
    client_name: Optional[str] = Query(None),
    status_filter: Optional[str] = Query(None, alias="status"),
    date_from: Optional[str] = Query(None),
    date_to: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=100),
    controller: BookingController = Depends(get_controller)
) -> BookingListResponse:
    """Search bookings with filters and pagination."""
    return controller.index_bookings(
        restaurant_id=restaurant_id,
        client_id=client_id,
        client_name=client_name,
        status=status_filter,
        date_from=date_from,
        date_to=date_to,
        page=page,
        per_page=per_page
    )


@router.get("/{booking_id}", response_model=BookingResponse)
def get_booking(
    booking_id: str,
    controller: BookingController = Depends(get_controller)
) -> BookingResponse:
    """Get a booking by ID."""
    try:
        return controller.get_booking(booking_id)
    except BookingNotFoundException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.post("/{booking_id}/confirm", response_model=BookingResponse)
def confirm_booking(
    booking_id: str,
    controller: BookingController = Depends(get_controller)
) -> BookingResponse:
    """Confirm a booking."""
    try:
        return controller.confirm_booking(booking_id)
    except BookingNotFoundException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except BookingCannotBeConfirmedException as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )


@router.post("/{booking_id}/cancel", response_model=BookingResponse)
def cancel_booking(
    booking_id: str,
    request: CancelBookingRequest,
    controller: BookingController = Depends(get_controller)
) -> BookingResponse:
    """Cancel a booking."""
    try:
        return controller.cancel_booking(booking_id, request)
    except BookingNotFoundException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except BookingCannotBeCancelledException as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )


@router.get("/restaurant/{restaurant_id}", response_model=List[BookingResponse])
def get_bookings_by_restaurant(
    restaurant_id: str,
    controller: BookingController = Depends(get_controller)
) -> List[BookingResponse]:
    """Get all bookings for a restaurant."""
    return controller.get_bookings_by_restaurant(restaurant_id)
