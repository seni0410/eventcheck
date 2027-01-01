from datetime import datetime, timedelta, timezone

import jwt
import pytest

from app.core.config import settings
from app.core.security import (
    ALGORITHM,
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)


def test_password_is_hashed_and_verified():
    hashed = hash_password("motdepasse1")
    assert hashed != "motdepasse1"
    assert verify_password("motdepasse1", hashed)
    assert not verify_password("autre-mot-de-passe", hashed)


def test_token_contains_user_and_role():
    payload = decode_access_token(create_access_token(7, "ORGANIZER"))
    assert payload["sub"] == "7"
    assert payload["role"] == "ORGANIZER"


def test_expired_token_is_rejected():
    expired = jwt.encode(
        {"sub": "1", "exp": datetime.now(timezone.utc) - timedelta(minutes=1)},
        settings.jwt_secret,
        algorithm=ALGORITHM,
    )
    with pytest.raises(jwt.ExpiredSignatureError):
        decode_access_token(expired)


def test_tampered_token_is_rejected():
    token = create_access_token(1, "PARTICIPANT")
    with pytest.raises(jwt.PyJWTError):
        decode_access_token(token[:-2] + "xx")


def test_verify_password_rejects_more_than_72_bytes():
    hashed = hash_password("motdepasse1")
    assert not verify_password("a" * 73, hashed)
    assert not verify_password("é" * 40, hashed)


def test_password_of_exactly_72_bytes_is_accepted():
    password = "a" * 72
    assert verify_password(password, hash_password(password))
