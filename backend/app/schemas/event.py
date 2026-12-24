from datetime import datetime

from pydantic import BaseModel, Field


class CategoryIn(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    quota: int = Field(gt=0)


class CategoryOut(BaseModel):
    id: int
    name: str
    quota: int
    sold: int


class EventIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    location: str = Field(min_length=1, max_length=255)
    starts_at: datetime
    is_outdoor: bool = False
    latitude: float | None = None
    longitude: float | None = None


class EventPatch(BaseModel):
    title: str | None = None
    description: str | None = None
    location: str | None = None
    starts_at: datetime | None = None
    is_outdoor: bool | None = None
    latitude: float | None = None
    longitude: float | None = None


class EventOut(EventIn):
    id: int
    organizer_id: int
    categories: list[CategoryOut] = []
