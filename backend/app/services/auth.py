from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.core.security import create_access_token, hash_password, verify_password
from app.models import User
from app.repositories import users as users_repo


def register(db: Session, email: str, password: str, role: str) -> User:
    email = email.strip().lower()
    try:
        return users_repo.create_user(db, email, hash_password(password), role)
    except users_repo.EmailTakenError as error:
        raise AppError(
            409, "EMAIL_TAKEN", "Un compte existe déjà avec cet e-mail"
        ) from error


def login(db: Session, email: str, password: str) -> str:
    user = users_repo.get_user_by_email(db, email.strip().lower())
    if user is None or not verify_password(password, user.password_hash):
        raise AppError(401, "INVALID_CREDENTIALS", "E-mail ou mot de passe incorrect")
    return create_access_token(user.id, user.role)


def get_user(db: Session, user_id: int) -> User | None:
    # À déplacer dans repositories/users.py (get_user_by_id) par Sara
    return db.get(User, user_id)
