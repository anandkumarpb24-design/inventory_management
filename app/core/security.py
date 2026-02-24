import base64
from jose import jwt, JWTError
from datetime import datetime, timedelta
from app.core.config import settings


def encode_password(password: str) -> str:
    return base64.b64encode(password.encode("utf-8")).decode("utf-8")


def decode_password(encoded_password: str) -> str:
    return base64.b64decode(encoded_password.encode("utf-8")).decode("utf-8")



def hash_password(password: str):
    # Only encode in Base64
    return encode_password(password)


def verify_password(plain_password: str, stored_password: str):
    # Decode stored password
    decoded_password = decode_password(stored_password)

    # Compare with plain input
    return plain_password == decoded_password


def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({
        "exp": expire,
        "type": "access"
    })

    return jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )


def create_refresh_token(data: dict):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        days=settings.REFRESH_TOKEN_EXPIRE_DAYS
    )

    to_encode.update({
        "exp": expire,
        "type": "refresh"
    })

    return jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )



def decode_token(token: str):
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        return payload
    except JWTError:
        return None
