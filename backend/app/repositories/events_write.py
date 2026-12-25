from sqlalchemy.orm import Session

from app.models import Event, TicketCategory


def create_event(db: Session, organizer_id: int, data: dict) -> Event:
    event = Event(organizer_id=organizer_id, **data)
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


def update_event(db: Session, event: Event, changes: dict) -> Event:
    for field, value in changes.items():
        setattr(event, field, value)
    db.commit()
    db.refresh(event)
    return event


def delete_event(db: Session, event: Event) -> None:
    for category in list(event.categories):
        db.delete(category)
    db.delete(event)
    db.commit()


def create_category(
    db: Session, event_id: int, name: str, quota: int
) -> TicketCategory:
    category = TicketCategory(event_id=event_id, name=name, quota=quota)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category
