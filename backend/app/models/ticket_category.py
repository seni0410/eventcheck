from sqlalchemy import CheckConstraint, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class TicketCategory(Base):
    __tablename__ = "ticket_categories"
    __table_args__ = (CheckConstraint("sold <= quota", name="ck_sold_quota"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    event_id: Mapped[int] = mapped_column(ForeignKey("events.id"), index=True)
    name: Mapped[str] = mapped_column(String(50))
    quota: Mapped[int]
    sold: Mapped[int] = mapped_column(default=0)
