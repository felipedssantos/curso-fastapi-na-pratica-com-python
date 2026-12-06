import jwt

from datetime import timedelta, timezone, datetime
from pwdlib import PasswordHash
from app.config import settings

password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """Transforma uma senha de texto puro para um hash seguro para ser guardado no banco de dados"""

    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Confere se uma senha em texto puro corresponde ao hash do banco de dados"""

    return password_hash.verify(plain_password, hashed_password)


def create_access_token(subject: str, expire_delta: timedelta | None = None) -> str:
    """Cria um JWT assinado. O subject identifica o usuário (usamos o e-mail)"""

    if expire_delta is None:
        expire_delta = timedelta(minutes=settings.access_token_expire_minutes)

    payload = {
        "sub": subject,
        "exp": datetime.now(timezone.utc) + expire_delta,
    }

    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)


def decode_access_token(token: str) -> str | None:
    """Devolve o subject de um token válido, ou None se for inválido ou expirado"""

    try:
        payload = jwt.decode(
            token, settings.secret_key, algorithms=[settings.algorithm]
        )
    except jwt.InvalidTokenError:
        return None

    return payload.get("sub")
