from sqlalchemy import update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..models import Event, Ticket, TicketCategory, User, WeatherCache


class SoldOutError(Exception):
    """Plus de place dans la catégorie."""


class AlreadyBookedError(Exception):
    """L'utilisateur a déjà un billet pour cet événement."""


def get_user_by_email(db: Session, email: str) -> User | None:
    raise NotImplementedError


def create_user(db: Session, email: str, password_hash: str, role: str) -> User:
    raise NotImplementedError


def list_events(db: Session) -> list[Event]:
    raise NotImplementedError


def get_event(db: Session, event_id: int) -> Event | None:
    raise NotImplementedError


def book_ticket(db: Session, user_id: int, category_id: int) -> Ticket:
    # 1. Prendre une place, seulement s'il en reste
    query = (
        update(TicketCategory)
        .where(
            TicketCategory.id == category_id,
            TicketCategory.sold < TicketCategory.quota,
        )
        .values(sold=TicketCategory.sold + 1)
        .returning(TicketCategory.event_id)
    )
    event_id = db.execute(query).scalar_one_or_none()
    if event_id is None:
        db.rollback()
        raise SoldOutError

    # 2. Créer le billet
    ticket = Ticket(user_id=user_id, event_id=event_id, category_id=category_id)
    db.add(ticket)
    try:
        db.commit()  # valide la place ET le billet ensemble
    except IntegrityError as error:
        db.rollback()  # annule aussi le sold + 1
        if "uq_ticket_user_event" in str(error.orig):
            raise AlreadyBookedError from error
        raise
    db.refresh(ticket)
    return ticket


def list_user_tickets(db: Session, user_id: int) -> list[Ticket]:
    raise NotImplementedError


def mark_ticket_used(db: Session, ticket_id: int) -> bool:
    raise NotImplementedError


def get_weather_cache(db: Session, event_id: int) -> WeatherCache | None:
    raise NotImplementedError