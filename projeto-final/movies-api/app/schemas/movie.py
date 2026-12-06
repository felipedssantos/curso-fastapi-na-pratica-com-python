"""Schemas de filme: definem o formato dos dados que entram e saem da API."""
from pydantic import BaseModel, ConfigDict, Field, field_validator


# Base com os campos comuns. Os outros schemas herdam daqui, para não repetir código.
class MovieBase(BaseModel):
    """Campos compartilhados por todos os schemas de filme."""

    # Field: regras de validação (tamanho mínimo e máximo) e exemplos mostrados no /docs.
    title: str = Field(min_length=1, max_length=200, examples=["Matrix"])
    director: str = Field(min_length=1, max_length=100, examples=["Lana e Lilly Wachowski"])
    genre: str = Field(min_length=1, max_length=50, examples=["Ficção científica"])
    # ge = maior ou igual, le = menor ou igual. Então o ano vai de 1888 a 2100.
    year: int = Field(ge=1888, le=2100, examples=[1999])
    # Nota de 0 a 10. default=None: o campo é opcional.
    rating: float | None = Field(default=None, ge=0, le=10, examples=[8.7])
    synopsis: str | None = Field(
        default=None,
        max_length=1000,
        examples=["Um programador descobre que a realidade é uma simulação."],
    )


# Dados enviados no POST para cadastrar um filme.
class MovieCreate(MovieBase):
    """Dados que o cliente envia para cadastrar um filme."""


# Dados enviados no PUT: troca todos os campos do filme.
class MovieUpdate(MovieBase):
    """Dados que o cliente envia para substituir um filme (PUT)."""


# Dados enviados no PATCH: todos os campos são opcionais, então o cliente manda só o que muda.
class MoviePatch(BaseModel):
    """Dados que o cliente envia para mudar só alguns campos de um filme (PATCH).

    Todos os campos são opcionais: só os campos enviados na requisição são alterados.
    """

    title: str | None = Field(default=None, min_length=1, max_length=200)
    director: str | None = Field(default=None, min_length=1, max_length=100)
    genre: str | None = Field(default=None, min_length=1, max_length=50)
    year: int | None = Field(default=None, ge=1888, le=2100)
    rating: float | None = Field(default=None, ge=0, le=10)
    synopsis: str | None = Field(default=None, max_length=1000)

    # Validador: roda depois das regras do Field e não deixa null nesses campos.
    @field_validator("title", "director", "genre", "year")
    @classmethod
    def reject_null(cls, value):
        # Esses campos são obrigatórios no banco, então não podem ficar nulos.
        # (rating e synopsis são opcionais, então null é permitido para apagá-los.)
        # Campo obrigatório no banco não pode ser null (None).
        if value is None:
            raise ValueError("Este campo não pode ser nulo")
        return value


# Dados devolvidos pela API. Inclui o id, que só existe depois de salvar.
class MovieResponse(MovieBase):
    """Dados que a API devolve ao cliente."""

    id: int

    # Permite criar esta resposta a partir de um objeto Movie do banco.
    model_config = ConfigDict(from_attributes=True)
