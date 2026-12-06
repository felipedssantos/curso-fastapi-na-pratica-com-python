"""Schemas de usuário: formato dos dados de cadastro e de resposta."""
from pydantic import BaseModel, ConfigDict, EmailStr, Field


# Dados do cadastro. A senha entra aqui, mas nunca volta na resposta.
class UserCreate(BaseModel):
    """Dados que o cliente envia para criar uma conta."""

    # EmailStr: confere se o texto tem formato de e-mail.
    email: EmailStr = Field(examples=["ana@example.com"])
    full_name: str = Field(min_length=1, max_length=100, examples=["Ana Souza"])
    # Senha com pelo menos 8 caracteres.
    password: str = Field(min_length=8, max_length=128, examples=["minha-senha-123"])


# Dados devolvidos sobre o usuário. Repare: não existe campo de senha aqui.
class UserResponse(BaseModel):
    """Dados que a API devolve sobre um usuário (nunca inclui a senha)."""

    id: int
    email: EmailStr
    full_name: str

    model_config = ConfigDict(from_attributes=True)
