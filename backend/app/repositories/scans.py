from sqlalchemy import func, select, update
from sqlalchemy.orm import Session

from app.models.scan_log import ScanLog
from app.models.ticket import Ticket


def use_ticket(db: Session, ticket_id: int) -> bool:
    """Passe le billet de VALID à USED. Vrai seulement pour le premier appel.

    Le WHERE status = 'VALID' rend l'opération atomique : si deux scans
    arrivent en même temps, la base n'en laisse passer qu'un seul.
    """
    result = db.execute(
        update(Ticket)
        .where(Ticket.id == ticket_id, Ticket.status == "VALID")
        .values(status="USED", used_at=func.now())
    )
    return result.rowcount == 1


def log_scan(
    db: Session,
    ticket_id: int | None,
    event_id: int,
    scanner_id: int,
    result: str,
) -> ScanLog:
    log = ScanLog(
        ticket_id=ticket_id, event_id=event_id, scanner_id=scanner_id, result=result
    )
    db.add(log)
    db.commit()  # valide aussi le passage en USED, dans la même transaction
    db.refresh(log)
    return log


def list_scans(db: Session, event_id: int) -> list[ScanLog]:
    query = (
        select(ScanLog)
        .where(ScanLog.event_id == event_id)
        .order_by(ScanLog.scanned_at.desc(), ScanLog.id.desc())
    )
    return list(db.scalars(query))


def count_presence(db: Session, event_id: int) -> tuple[int, int]:
    """Renvoie (personnes entrées, billets réservés)."""
    query = select(func.count().filter(Ticket.status == "USED"), func.count()).where(
        Ticket.event_id == event_id
    )
    present, total = db.execute(query).one()
    return present, total
