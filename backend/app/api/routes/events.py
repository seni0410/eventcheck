from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db, require_role
from app.models import User
from app.schemas.event import (
    CategoryIn,
    CategoryOut,
    EventIn,
    EventOut,
    EventPatch,
)
from app.services import events as events_service

router = APIRouter(prefix="/events", tags=["events"])
organizer_only = require_role("ORGANIZER")


@router.get("", response_model=list[EventOut])
def list_events(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return events_service.list_events(db)


@router.get("/{event_id}", response_model=EventOut)
def get_event(
    event_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return events_service.get_event(db, event_id)


@router.post("", response_model=EventOut, status_code=status.HTTP_201_CREATED)
def create_event(
    payload: EventIn,
    db: Session = Depends(get_db),
    user: User = Depends(organizer_only),
):
    return events_service.create_event(db, user, payload)


@router.patch("/{event_id}", response_model=EventOut)
def update_event(
    event_id: int,
    payload: EventPatch,
    db: Session = Depends(get_db),
    user: User = Depends(organizer_only),
):
    return events_service.update_event(db, user, event_id, payload)


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(organizer_only),
):
    events_service.delete_event(db, user, event_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post(
    "/{event_id}/categories",
    response_model=CategoryOut,
    status_code=status.HTTP_201_CREATED,
)
def create_category(
    event_id: int,
    payload: CategoryIn,
    db: Session = Depends(get_db),
    user: User = Depends(organizer_only),
):
    return events_service.create_category(db, user, event_id, payload)
