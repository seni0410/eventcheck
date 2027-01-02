from datetime import datetime

from sqlalchemy.orm import Session

from app.core.qr import verify_qr_token
from app.models import User
from app.models.scan_log import ScanLog
from app.models.ticket import Ticket
from app.repositories import scans as scans_repo
from app.schemas.ticket import ScanOut
from app.services.events import get_owned_event


def _to_out(log: ScanLog, used_at: datetime | None = None) -> ScanOut:
    return ScanOut(
        result=log.result,
        ticket_id=log.ticket_id,
        scanned_at=log.scanned_at,
        used_at=used_at,
    )


def scan(db: Session, user: User, event_id: int, token: str) -> ScanOut:
    get_owned_event(db, event_id, user)

    data = verify_qr_token(token)
    ticket = db.get(Ticket, data["ticket_id"]) if data else None
    if ticket is None:
        log = scans_repo.log_scan(db, None, event_id, user.id, "INVALID")
        return _to_out(log)
    if ticket.event_id != event_id:
        log = scans_repo.log_scan(db, ticket.id, event_id, user.id, "WRONG_EVENT")
        return _to_out(log)

    used = scans_repo.use_ticket(db, ticket.id)
    result = "VALID" if used else "ALREADY_USED"
    log = scans_repo.log_scan(db, ticket.id, event_id, user.id, result)
    # used_at : heure du premier scan, lue sur le billet (pas sur cette tentative)
    return _to_out(log, ticket.used_at)
