from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class Ticket(Base):
    __tablename__ = "tickets"
    #cette ligne desoous garantit une personne peut avoirs des billets pour plusieurs events , mais un seul billets par even 
    __table_args__ = (
        UniqueConstraint("user_id", "event_id", name="uq_ticket_user_event"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    event_id: Mapped[int] = mapped_column(ForeignKey("events.id"), index=True)
    category_id: Mapped[int] = mapped_column(
        ForeignKey("ticket_categories.id"), index=True
    )
    status: Mapped[str] = mapped_column(String(10), default="VALID")
    used_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(
        #la base met elle-même la date de création
        DateTime(timezone=True), server_default=func.now()
    )