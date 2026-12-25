import base64
import hashlib
import hmac
import json

from app.core.config import settings


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _unb64(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def _sign(payload_b64: str) -> str:
    digest = hmac.new(
        settings.hmac_secret.encode(), payload_b64.encode(), hashlib.sha256
    ).digest()
    return _b64(digest)


def create_qr_token(ticket_id: int, event_id: int) -> str:
    payload = json.dumps({"t": ticket_id, "e": event_id}, separators=(",", ":"))
    payload_b64 = _b64(payload.encode())
    return f"{payload_b64}.{_sign(payload_b64)}"


def verify_qr_token(token: str) -> dict | None:
    """Renvoie {"ticket_id", "event_id"} si la signature est bonne, sinon None."""
    try:
        payload_b64, signature = token.split(".")
    except ValueError:
        return None
    expected = _sign(payload_b64)
    if not hmac.compare_digest(expected.encode(), signature.encode()):
        return None
    try:
        data = json.loads(_unb64(payload_b64))
        return {"ticket_id": int(data["t"]), "event_id": int(data["e"])}
    except (ValueError, KeyError, TypeError):
        return None
