from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.core.qr import create_qr_token
from app.models import Ticket, TicketCategory, User
from app.repositories import tickets as tickets_repo


def book(db: Session, user: User, event_id: int, category_id: int) -> Ticket:
    category = db.get(TicketCategory, category_id)
    if category is None or category.event_id != event_id:
        raise AppError(
            404, "CATEGORY_NOT_FOUND", "Catégorie introuvable pour cet événement"
        )
    try:
        return tickets_repo.book_ticket(db, user.id, category_id)
    except tickets_repo.SoldOutError as error:
        raise AppError(
            409, "SOLD_OUT", "Plus de places dans cette catégorie"
        ) from error
    except tickets_repo.AlreadyBookedError as error:
        raise AppError(
            409, "ALREADY_BOOKED", "Vous avez déjà un billet pour cet événement"
        ) from error


def my_tickets(db: Session, user: User) -> list[Ticket]:
    return tickets_repo.list_user_tickets(db, user.id)


def get_qr_token(db: Session, user: User, ticket_id: int) -> str:
    ticket = db.get(Ticket, ticket_id)
    if ticket is None or ticket.user_id != user.id:
        raise AppError(404, "TICKET_NOT_FOUND", "Billet introuvable")
    return create_qr_token(ticket.id, ticket.event_id)
