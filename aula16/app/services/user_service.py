"""Regras de negócio e acesso ao banco de dados para usuários"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.exceptions import EmailAlreadyRegisteredError
from app.models import User
from app.schemas import UserCreate
from app.security import hash_password, verify_password


def get_user_by_email(db: Session, email: str) -> User | None:
    """Busca um usuário pelo e-mail. Retorna User, ou None caso não encontre"""

    return db.scalar(select(User).where(User.email == email.lower()))


def create_user(db: Session, user_in: UserCreate) -> User:
    """Cria um usuário no banco de dados já com a senha criptografada"""

    if get_user_by_email(db, user_in.email) is not None:
        raise EmailAlreadyRegisteredError(user_in.email)

    user = User(
        email=user_in.email.lower(),
        full_name=user_in.full_name,
        hashed_password=hash_password(user_in.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    """Devolve o usuário caso o e-mail e a senha estiverem corretos; caso contrário devolve None"""

    user = get_user_by_email(db, email)

    if user is None:
        return None

    if not verify_password(password, user.hashed_password):
        return None

    return user
