from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db, require_role
from app.models import User
from app.schemas.ticket import (
    QrOut,
    ScanIn,
    ScanOut,
    TicketIn,
    TicketOut,
    WeatherOut,
)
from app.services import scans as scans_service
from app.services import tickets as tickets_service
from app.services import weather as weather_service

router = APIRouter(tags=["tickets"])
participant_only = require_role("PARTICIPANT")
organizer_only = require_role("ORGANIZER")


@router.post(
    "/events/{event_id}/tickets",
    response_model=TicketOut,
    status_code=status.HTTP_201_CREATED,
)
def book_ticket(
    event_id: int,
    payload: TicketIn,
    db: Session = Depends(get_db),
    user: User = Depends(participant_only),
):
    return tickets_service.book(db, user, event_id, payload.category_id)


@router.get("/me/tickets", response_model=list[TicketOut])
def my_tickets(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return tickets_service.my_tickets(db, user)


@router.get("/tickets/{ticket_id}/qr", response_model=QrOut)
def ticket_qr(
    ticket_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    token = tickets_service.get_qr_token(db, user, ticket_id)
    return QrOut(ticket_id=ticket_id, token=token)


@router.post("/scan", response_model=ScanOut)
def scan(
    payload: ScanIn,
    db: Session = Depends(get_db),
    user: User = Depends(organizer_only),
):
    return scans_service.scan(db, user, payload.event_id, payload.token)


@router.get("/events/{event_id}/weather", response_model=WeatherOut)
def weather(
    event_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return weather_service.get_weather(db, event_id)
