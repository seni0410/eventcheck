from sqlalchemy.orm import Session

from .models import Event, Ticket, User, WeatherCache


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
    raise NotImplementedError


def list_user_tickets(db: Session, user_id: int) -> list[Ticket]:
    raise NotImplementedError


def mark_ticket_used(db: Session, ticket_id: int) -> bool:
    raise NotImplementedError


def get_weather_cache(db: Session, event_id: int) -> WeatherCache | None:
    raise NotImplementedError