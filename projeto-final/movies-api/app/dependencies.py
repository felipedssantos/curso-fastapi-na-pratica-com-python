"""Dependências reutilizáveis das rotas: sessão do banco e usuário logado."""
from collections.abc import Generator
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import User
from app.security import decode_access_token
from app.services import user_service


# Esta função é um "gerador": usa `yield` para entregar a sessão e,
# quando a rota termina, volta e fecha a sessão.
# Tudo depois de `def get_db()` é uma dica de tipo (type hint). Ela não muda
# o que o código faz: serve para o editor e para quem lê entenderem melhor.
#   - `->` separa os parâmetros do tipo que a função devolve (aqui, nenhum parâmetro).
#   - `Generator[Session, None, None]` é o tipo de um gerador com três partes:
#       1º: o que ele entrega com `yield`  -> uma Session (a sessão do banco)
#       2º: o que ele recebe de volta      -> None (não usamos, por isso None)
#       3º: o que ele devolve no final     -> None (nada)
def get_db() -> Generator[Session, None, None]:
    """Abre uma sessão do banco para uma requisição e a fecha no final."""
    # Abre uma sessão para esta requisição
    # Cria uma sessão nova só para esta requisição.
    db = SessionLocal()
    try:
        # Entrega a sessão para a rota. O código depois do yield roda quando a rota termina.
        yield db
    finally:
        # Fecha a sessão no final, mesmo se der erro
        # Fecha a sessão no fim da requisição, mesmo se a rota tiver dado erro.
        db.close()


# Atalho para usar nas rotas: `db: DbSession`
# Atalho: quando uma rota declara `db: DbSession`, o FastAPI cria a sessão para ela.
DbSession = Annotated[Session, Depends(get_db)]

# Diz ao FastAPI (e à página /docs) onde fica a rota de login
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


# Dependência que descobre quem está logado. Roda antes da rota.
def get_current_user(db: DbSession, token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    """Devolve o usuário logado, ou responde 401 se o token estiver ausente ou inválido."""
    # Erro 401 padrão, usado em qualquer problema com o login.
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token inválido ou expirado",
        headers={"WWW-Authenticate": "Bearer"},
    )

    # Lê o e-mail guardado dentro do token (None se o token for inválido).
    email = decode_access_token(token)

    if email is None:
        raise credentials_error

    # Mesmo com token válido, o usuário pode ter sido removido: confere no banco.
    user = user_service.get_user_by_email(db, email)

    if user is None:
        raise credentials_error

    # Entrega o usuário já carregado para a rota.
    return user


# Atalho para usar nas rotas: `current_user: CurrentUser`
# Atalho: a rota declara `current_user: CurrentUser` e recebe o usuário logado.
CurrentUser = Annotated[User, Depends(get_current_user)]
