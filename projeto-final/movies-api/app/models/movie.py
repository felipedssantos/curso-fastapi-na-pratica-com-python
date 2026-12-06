"""Model Movie: a tabela de filmes no banco de dados."""
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


# Cada atributo abaixo vira uma coluna da tabela movies.
class Movie(Base):
    __tablename__ = "movies"

    # Número único de cada filme. O banco gera sozinho (1, 2, 3...).
    id: Mapped[int] = mapped_column(primary_key=True)
    # Título com até 200 caracteres. index=True deixa a busca por título mais rápida.
    title: Mapped[str] = mapped_column(String(200), index=True)
    # Nome do diretor, como texto simples.
    director: Mapped[str] = mapped_column(String(100))
    # Gênero, com índice para o filtro por gênero ser rápido.
    genre: Mapped[str] = mapped_column(String(50), index=True)
    # Ano de lançamento, como número inteiro.
    year: Mapped[int]
    # Nota decimal (ex.: 8.7). O | None deixa a coluna vazia quando não há nota.
    rating: Mapped[float | None]
    # Sinopse, opcional, com até 1000 caracteres.
    synopsis: Mapped[str | None] = mapped_column(String(1000))
