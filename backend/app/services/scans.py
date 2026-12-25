from sqlalchemy.orm import Session

from app.core.qr import verify_qr_token
from app.models import User
from app.models.scan_log import ScanLog
from app.models.ticket import Ticket
from app.repositories import scans as scans_repo
from app.services.events import get_owned_event


def scan(db: Session, user: User, event_id: int, token: str) -> ScanLog:
    get_owned_event(db, event_id, user)

    data = verify_qr_token(token)
    ticket = db.get(Ticket, data["ticket_id"]) if data else None
    if ticket is None:
        return scans_repo.log_scan(db, None, event_id, user.id, "INVALID")
    if ticket.event_id != event_id:
        return scans_repo.log_scan(db, ticket.id, event_id, user.id, "WRONG_EVENT")

    used = scans_repo.use_ticket(db, ticket.id)
    result = "VALID" if used else "ALREADY_USED"
    return scans_repo.log_scan(db, ticket.id, event_id, user.id, result)
