"""Regras de negócio e acesso ao banco de dados para usuários."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.exceptions import EmailAlreadyRegisteredError
from app.models import User
from app.schemas import UserCreate
from app.security import hash_password, verify_password


# Procura um usuário pelo e-mail, sempre em minúsculas.
def get_user_by_email(db: Session, email: str) -> User | None:
    return db.scalar(select(User).where(User.email == email.lower()))


def create_user(db: Session, user_in: UserCreate) -> User:
    """Cria um usuário ou lança EmailAlreadyRegisteredError."""
    # Impede dois cadastros com o mesmo e-mail.
    if get_user_by_email(db, user_in.email) is not None:
        raise EmailAlreadyRegisteredError(user_in.email)

    # Monta o usuário: e-mail em minúsculas e senha já convertida em hash.
    user = User(
        email=user_in.email.lower(),
        full_name=user_in.full_name,
        hashed_password=hash_password(user_in.password),
    )
    # Marca o usuário para ser gravado.
    db.add(user)
    # Grava as alterações no banco
    db.commit()
    # Recarrega o usuário, agora com o id gerado pelo banco.
    db.refresh(user)
    return user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    """Devolve o usuário se o e-mail e a senha estiverem corretos; caso contrário, None."""
    # Procura o usuário pelo e-mail informado no login.
    user = get_user_by_email(db, email)

    # E-mail não cadastrado: devolve None.
    if user is None:
        return None

    # Compara a senha digitada com o hash guardado.
    if not verify_password(password, user.hashed_password):
        return None

    return user
