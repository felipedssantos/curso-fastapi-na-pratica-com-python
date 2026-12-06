from collections.abc import Generator
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from starlette.status import HTTP_401_UNAUTHORIZED

from app.database import SessionLocal
from app.models import User
from app.security import decode_access_token
from app.services import user_service


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


DbSession = Annotated[Session, Depends(get_db)]
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


def get_current_user(
    db: DbSession, token: Annotated[str, Depends(oauth2_scheme)]
) -> User:
    """Devolve o usuário logado, ou responde 401 se o token estiver ausente ou inválido"""

    credentials_error = HTTPException(
        status_code=HTTP_401_UNAUTHORIZED,
        detail="Token inválido ou expirado",
        headers={"WWW-Authtenticate": "Bearer"},
    )

    email = decode_access_token(token)

    if email is None:
        raise credentials_error

    user = user_service.get_user_by_email(db, email)

    if user is None:
        raise credentials_error

    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
