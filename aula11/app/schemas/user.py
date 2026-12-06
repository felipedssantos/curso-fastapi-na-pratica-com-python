from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
    """Dados que o cliente envia para criar sua conta"""

    email: EmailStr = Field(examples=["voce@email.com.br"])

    full_name: str = Field(min_length=1, max_length=100, examples=["Ana Souza"])

    password: str = Field(min_length=8, max_length=128, examples=["minha-senha-123"])


class UserResponse(BaseModel):
    """Dados que a API devolve sobre o usuário criado (nunca devolve a senha)"""

    id: int
    email: EmailStr
    full_name: str

    model_config = ConfigDict(from_attributes=True)
