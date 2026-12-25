from app.core.config import settings
from app.core.qr import create_qr_token, verify_qr_token


def test_valid_token_is_verified():
    token = create_qr_token(5, 9)
    assert verify_qr_token(token) == {"ticket_id": 5, "event_id": 9}


def test_modified_payload_is_rejected():
    _, signature = create_qr_token(5, 9).split(".")
    forged_payload = create_qr_token(6, 9).split(".")[0]
    assert verify_qr_token(f"{forged_payload}.{signature}") is None


def test_garbage_is_rejected():
    for garbage in ["", "abc", "a.b", "a.b.c", "é.é"]:
        assert verify_qr_token(garbage) is None


def test_token_signed_with_another_secret_is_rejected(monkeypatch):
    token = create_qr_token(5, 9)
    monkeypatch.setattr(
        settings, "hmac_secret", "une-autre-cle-secrete-de-test-0123456789"
    )
    assert verify_qr_token(token) is None
