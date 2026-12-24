from datetime import datetime, timezone

from fastapi import APIRouter, status

from app.schemas.ticket import (
    QrOut,
    ScanIn,
    ScanOut,
    TicketIn,
    TicketOut,
    WeatherOut,
)

router = APIRouter(tags=["tickets"])


@router.post(
    "/events/{event_id}/tickets",
    response_model=TicketOut,
    status_code=status.HTTP_201_CREATED,
)
def book_ticket(event_id: int, payload: TicketIn):
    return TicketOut(
        id=1, event_id=event_id, category_id=payload.category_id, status="VALID"
    )


@router.get("/me/tickets", response_model=list[TicketOut])
def my_tickets():
    return [TicketOut(id=1, event_id=1, category_id=1, status="VALID")]


@router.get("/tickets/{ticket_id}/qr", response_model=QrOut)
def ticket_qr(ticket_id: int):
    return QrOut(ticket_id=ticket_id, token="fake-token.fake-signature")


@router.post("/scan", response_model=ScanOut)
def scan(payload: ScanIn):
    return ScanOut(result="VALID", ticket_id=1, scanned_at=datetime.now(timezone.utc))


@router.get("/events/{event_id}/weather", response_model=WeatherOut)
def weather(event_id: int):
    return WeatherOut(available=True, temperature=14.5, condition="Ensoleillé")
