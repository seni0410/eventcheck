from sqlalchemy import func
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.models.weather_cache import WeatherCache


def get_cache(db: Session, event_id: int) -> WeatherCache | None:
    return db.get(WeatherCache, event_id)


def save_cache(db: Session, event_id: int, payload: dict) -> WeatherCache:
    """Insère ou remplace la ligne en une seule requête (atomique)."""
    statement = insert(WeatherCache).values(event_id=event_id, payload=payload)
    statement = statement.on_conflict_do_update(
        index_elements=[WeatherCache.event_id],
        set_={"payload": statement.excluded.payload, "fetched_at": func.now()},
    )
    db.execute(statement)
    db.commit()
    return db.get(WeatherCache, event_id, populate_existing=True)
