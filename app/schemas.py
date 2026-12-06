from pydantic import BaseModel, ConfigDict, Field


class MovieBase(BaseModel):
    """Campos compartilhados por todos os schemas de filmes"""

    title: str = Field(min_length=1, max_length=200, examples=["Matrix"])
    director: str = Field(min_length=1, max_length=100, examples=["Lana e Lilly Wachowski"])
    genre: str = Field(min_length=1, max_length=50, examples=["Ficção Científica"])
    year: int = Field(ge=1888, le=2100, examples=[1999])
    rating: float | None = Field(default=None, ge=0, le=10, examples=[8.7])

class MovieCreate(MovieBase):
    """Dados que o cliente envia para cadastrar um filme"""

class MovieResponse(MovieBase):
    """Dados que a API devolve ao cliente"""
    id: int

    model_config = ConfigDict(from_attributes=True)