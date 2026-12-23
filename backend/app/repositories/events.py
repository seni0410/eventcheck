from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ..models import Event


def list_events(db: Session) -> list[Event]:
    query = (
        select(Event)
        .options(selectinload(Event.categories))
        .order_by(Event.starts_at)
    )
    return list(db.scalars(query))


def get_event(db: Session, event_id: int) -> Event | None:
    return db.get(Event, event_id, options=[selectinload(Event.categories)])