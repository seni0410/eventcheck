from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from app.repositories import weather_cache as cache_repo
from app.services import open_meteo
from app.services.events import get_event

CACHE_MINUTES = 30


def _answer(payload: dict) -> dict:
    return {
        "available": True,
        "temperature": payload["temperature"],
        "condition": open_meteo.describe(payload["weather_code"]),
    }


def get_weather(db: Session, event_id: int) -> dict:
    event = get_event(db, event_id)
    if not event.is_outdoor or event.latitude is None or event.longitude is None:
        return {"available": False}

    cached = cache_repo.get_cache(db, event_id)
    age_limit = timedelta(minutes=CACHE_MINUTES)
    if cached and datetime.now(timezone.utc) - cached.fetched_at < age_limit:
        return _answer(cached.payload)

    fresh = open_meteo.fetch_current_weather(event.latitude, event.longitude)
    if fresh is not None:
        return _answer(cache_repo.save_cache(db, event_id, fresh).payload)
    if cached:  # API en panne : dernière valeur connue
        return _answer(cached.payload)
    return {"available": False}
