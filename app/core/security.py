from datetime import UTC, datetime, timedelta

from fastapi.security import HTTPBearer
from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import get_settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()
settings = get_settings()

ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def generate_access_token(id: int) -> str:
    expire = datetime.now(UTC) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub": str(id),
        "exp": expire,
        "type": "access",
    }
    return jwt.encode(
        payload,
        settings.ACCESS_TOKEN_SECRET_KEY,
        algorithm=ALGORITHM,
    )


def generate_refresh_token(id: int) -> str:
    expire = datetime.now(UTC) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    payload = {
        "sub": str(id),
        "exp": expire,
        "type": "refresh",
    }
    return jwt.encode(
        payload,
        settings.REFRESH_TOKEN_SECRET_KEY,
        algorithm=ALGORITHM,
    )


def verify_access_token(access_token: str) -> int | None:
    try:
        payload = jwt.decode(
            access_token,
            settings.ACCESS_TOKEN_SECRET_KEY,
            algorithms=[ALGORITHM],
        )
        if payload.get("type") != "access":
            return None
        id = payload.get("sub")
        return int(id) if id is not None else None
    except JWTError, ValueError, TypeError:
        return None


def verify_refresh_token(refresh_token: str) -> int | None:
    try:
        payload = jwt.decode(
            refresh_token,
            settings.REFRESH_TOKEN_SECRET_KEY,
            algorithms=[ALGORITHM],
        )
        if payload.get("type") != "refresh":
            return None
        id = payload.get("sub")
        return int(id) if id is not None else None
    except JWTError, ValueError, TypeError:
        return None
