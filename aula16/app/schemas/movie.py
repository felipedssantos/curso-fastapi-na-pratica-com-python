from pydantic import BaseModel, ConfigDict, Field, field_validator


class MovieBase(BaseModel):
    """Campos compartilhados por todos os schemas de filmes"""

    title: str = Field(min_length=1, max_length=200, examples=["Matrix"])
    director: str = Field(
        min_length=1, max_length=100, examples=["Lana e Lilly Wachowski"]
    )
    genre: str = Field(min_length=1, max_length=50, examples=["Ficção Científica"])
    year: int = Field(ge=1888, le=2100, examples=[1999])
    rating: float | None = Field(default=None, ge=0, le=10, examples=[8.7])
    synopsis: str | None = Field(
        default=None,
        max_length=1000,
        examples=["Um programador descobre que a realidade é uma simulação."],
    )


class MovieCreate(MovieBase):
    """Dados que o cliente envia para cadastrar um filme"""


class MovieUpdate(MovieBase):
    """Dados que um cliente envia para atualizar um filme (PUT)"""


class MoviePatch(BaseModel):
    """Dados que um cliente envia para atualizar só alguns campos de um filme (PATCH)"""

    title: str | None = Field(
        default=None, min_length=1, max_length=200, examples=["Matrix"]
    )
    director: str | None = Field(
        default=None, min_length=1, max_length=100, examples=["Lana e Lilly Wachowski"]
    )
    genre: str | None = Field(
        default=None, min_length=1, max_length=50, examples=["Ficção Científica"]
    )
    year: int | None = Field(default=None, ge=1888, le=2100, examples=[1999])
    rating: float | None = Field(default=None, ge=0, le=10, examples=[8.7])
    synopsis: str | None = Field(default=None, max_length=1000)

    @field_validator("title", "director", "genre", "year")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Este campo não pode ser vazio!")

        return value


class MovieResponse(MovieBase):
    """Dados que a API devolve ao cliente"""

    id: int

    model_config = ConfigDict(from_attributes=True)
