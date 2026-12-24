from fastapi import APIRouter, status

from app.schemas.auth import LoginIn, RegisterIn, TokenOut, UserOut

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterIn):
    return UserOut(id=1, email=payload.email, role=payload.role)


@router.post("/login", response_model=TokenOut)
def login(payload: LoginIn):
    return TokenOut(access_token="fake-token", expires_in=3600)


@router.get("/me", response_model=UserOut)
def me():
    return UserOut(id=1, email="organizer@example.com", role="ORGANIZER")
