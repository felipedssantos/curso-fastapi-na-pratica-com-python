"""Schema do token de login: formato da resposta do /auth/login."""
from pydantic import BaseModel


# Formato da resposta do login.
class Token(BaseModel):
    """Resposta da rota de login."""

    # O token em si. O cliente guarda e envia em todas as rotas protegidas.
    access_token: str
    # "bearer" significa: envie o token no cabeçalho Authorization: Bearer <token>.
    token_type: str = "bearer"
