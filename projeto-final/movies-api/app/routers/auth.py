"""Rotas de autenticação: login com e-mail e senha."""
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from app.dependencies import DbSession
from app.schemas import Token
from app.security import create_access_token
from app.services import user_service

# Todas as rotas deste arquivo começam com /auth.
router = APIRouter(prefix="/auth", tags=["Autenticação"])


@router.post("/login", response_model=Token, summary="Faz login e devolve um token")
# O login recebe um formulário (e não JSON), como manda o padrão OAuth2.
def login(db: DbSession, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    # O padrão OAuth2 chama o campo de "username", mas aqui ele guarda o e-mail
    # Confere e-mail e senha. Devolve o usuário ou None.
    user = user_service.authenticate_user(db, form_data.username, form_data.password)

    # E-mail ou senha errados: a mensagem é a mesma, para não revelar qual dos dois falhou.
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos",
            # Avisa o cliente de que a autenticação usa o esquema Bearer.
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Devolve o token de acesso
    return Token(access_token=create_access_token(subject=user.email))
