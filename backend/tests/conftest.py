import os

os.environ.setdefault(
    "DATABASE_URL",
    "postgresql+psycopg://postgres:postgres@localhost:5432/eventcheck_test",
)
os.environ.setdefault("JWT_SECRET", "test-jwt-secret")
os.environ.setdefault("HMAC_SECRET", "test-hmac-secret")
