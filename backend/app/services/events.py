from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.models import Event, TicketCategory, User
from app.repositories import events as events_repo
from app.repositories import events_write
from app.schemas.event import CategoryIn, EventIn, EventPatch

NULLABLE_FIELDS = {"description", "latitude", "longitude"}


def list_events(db: Session) -> list[Event]:
    return events_repo.list_events(db)


def get_event(db: Session, event_id: int) -> Event:
    event = events_repo.get_event(db, event_id)
    if event is None:
        raise AppError(404, "EVENT_NOT_FOUND", "Événement introuvable")
    return event


def get_owned_event(db: Session, event_id: int, user: User) -> Event:
    event = get_event(db, event_id)
    if event.organizer_id != user.id:
        raise AppError(403, "FORBIDDEN", "Cet événement ne vous appartient pas")
    return event


def create_event(db: Session, user: User, payload: EventIn) -> Event:
    return events_write.create_event(db, user.id, payload.model_dump())


def update_event(db: Session, user: User, event_id: int, payload: EventPatch) -> Event:
    event = get_owned_event(db, event_id, user)
    changes = {
        field: value
        for field, value in payload.model_dump(exclude_unset=True).items()
        if value is not None or field in NULLABLE_FIELDS
    }
    return events_write.update_event(db, event, changes)


def delete_event(db: Session, user: User, event_id: int) -> None:
    event = get_owned_event(db, event_id, user)
    if any(category.sold > 0 for category in event.categories):
        raise AppError(
            409,
            "EVENT_HAS_TICKETS",
            "Des billets ont déjà été réservés pour cet événement",
        )
    events_write.delete_event(db, event)


def create_category(
    db: Session, user: User, event_id: int, payload: CategoryIn
) -> TicketCategory:
    get_owned_event(db, event_id, user)
    return events_write.create_category(db, event_id, payload.name, payload.quota)
