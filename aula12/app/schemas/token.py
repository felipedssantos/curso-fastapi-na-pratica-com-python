from pydantic import BaseModel


class Token(BaseModel):
    """Resposta padrão OAuth2 devolvida pela rota de login"""

    access_token: str
    token_type: str = "bearer"
