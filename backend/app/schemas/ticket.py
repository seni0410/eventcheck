from datetime import datetime

from pydantic import BaseModel


class TicketIn(BaseModel):
    category_id: int


class TicketOut(BaseModel):
    id: int
    event_id: int
    category_id: int
    status: str


class QrOut(BaseModel):
    ticket_id: int
    token: str


class ScanIn(BaseModel):
    event_id: int
    token: str


class ScanOut(BaseModel):
    result: str
    ticket_id: int | None = None
    scanned_at: datetime
    used_at: datetime | None = None


class WeatherOut(BaseModel):
    available: bool
    temperature: float | None = None
    condition: str | None = None
