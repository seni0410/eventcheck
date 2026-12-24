from datetime import datetime, timezone

from fastapi import APIRouter, Response, status

from app.schemas.event import (
    CategoryIn,
    CategoryOut,
    EventIn,
    EventOut,
    EventPatch,
)

router = APIRouter(prefix="/events", tags=["events"])

SAMPLE = EventOut(
    id=1,
    organizer_id=1,
    title="Hackathon ESTIN",
    description="24h de code",
    location="ESTIN",
    starts_at=datetime(2027, 1, 15, 9, 0, tzinfo=timezone.utc),
    is_outdoor=False,
    categories=[CategoryOut(id=1, name="Standard", quota=100, sold=12)],
)


@router.get("", response_model=list[EventOut])
def list_events():
    return [SAMPLE]


@router.get("/{event_id}", response_model=EventOut)
def get_event(event_id: int):
    return SAMPLE


@router.post("", response_model=EventOut, status_code=status.HTTP_201_CREATED)
def create_event(payload: EventIn):
    return SAMPLE.model_copy(update=payload.model_dump())


@router.patch("/{event_id}", response_model=EventOut)
def update_event(event_id: int, payload: EventPatch):
    return SAMPLE.model_copy(update=payload.model_dump(exclude_unset=True))


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_event(event_id: int):
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post(
    "/{event_id}/categories",
    response_model=CategoryOut,
    status_code=status.HTTP_201_CREATED,
)
def create_category(event_id: int, payload: CategoryIn):
    return CategoryOut(id=2, name=payload.name, quota=payload.quota, sold=0)
