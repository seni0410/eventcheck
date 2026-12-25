import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import bcrypt
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.models import Event, TicketCategory
from app.repositories.tickets import book_ticket
from app.repositories.users import create_user, get_user_by_email

load_dotenv(Path(__file__).resolve().parents[1] / ".env")
PASSWORD = "Demo1234!"  # comptes de démonstration seulement


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def seed(db: Session) -> None:
    if get_user_by_email(db, "organisateur@example.com"):
        print("Seed déjà fait, rien à ajouter.")
        return

    password_hash = hash_password(PASSWORD)
    organizer = create_user(db, "organisateur@example.com", password_hash, "ORGANIZER")
    participant = create_user(
        db, "participant@example.com", password_hash, "PARTICIPANT"
    )

    now = datetime.now(timezone.utc)
    hackathon = Event(
        organizer_id=organizer.id,
        title="Hackathon ESTIN",
        description="24 h de code en équipe.",
        location="ESTIN, Amizour",
        starts_at=now + timedelta(days=5),
        is_outdoor=False,
        categories=[
            TicketCategory(name="Standard", quota=50),
            TicketCategory(name="Étudiant", quota=100),
        ],
    )
    sortie = Event(
        organizer_id=organizer.id,
        title="Conférence en plein air",
        description="Rencontre du club scientifique.",
        location="Campus d'Amizour",
        starts_at=now + timedelta(days=3),
        is_outdoor=True,
        latitude=36.64,
        longitude=4.90,
        categories=[TicketCategory(name="Standard", quota=2)],
    )
    db.add_all([hackathon, sortie])
    db.commit()

    book_ticket(db, participant.id, hackathon.categories[1].id)
    print("Seed terminé.")


if __name__ == "__main__":
    engine = create_engine(os.environ["DATABASE_URL"])
    with Session(engine) as db:
        seed(db)
