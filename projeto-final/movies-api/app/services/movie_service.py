"""Regras de negócio e acesso ao banco de dados para filmes."""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.exceptions import MovieNotFoundError
from app.models import Movie
from app.schemas import MovieCreate, MoviePatch, MovieUpdate


# Lista filmes, com filtros opcionais e paginação.
def list_movies(
    db: Session,
    genre: str | None = None,
    year: int | None = None,
    skip: int = 0,
    limit: int = 10,
) -> list[Movie]:
    query = select(Movie)

    # Filtra por gênero só se o cliente enviou o parâmetro.
    if genre is not None:
        # lower() deixa a comparação sem diferenciar maiúsculas de minúsculas.
        query = query.where(func.lower(Movie.genre) == genre.lower())

    # Filtra por ano só se o cliente enviou o parâmetro.
    if year is not None:
        query = query.where(Movie.year == year)

    # Ordena pelo id e pula `skip` filmes, devolvendo no máximo `limit`.
    query = query.order_by(Movie.id).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def get_movie(db: Session, movie_id: int) -> Movie:
    """Devolve o filme ou lança MovieNotFoundError."""
    # Busca pelo id na chave primária.
    movie = db.get(Movie, movie_id)

    if movie is None:
        # Se não existe, lança o erro. O handler transforma em 404.
        raise MovieNotFoundError(movie_id)

    return movie


def create_movie(db: Session, movie_in: MovieCreate) -> Movie:
    # Transforma os dados recebidos em um objeto Movie.
    movie = Movie(**movie_in.model_dump())
    db.add(movie)
    # Grava as alterações no banco
    db.commit()
    db.refresh(movie)
    return movie


# PUT: troca todos os campos pelos enviados.
def update_movie(db: Session, movie_id: int, movie_in: MovieUpdate) -> Movie:
    movie = get_movie(db, movie_id)

    # Copia cada campo recebido para o filme do banco.
    for field, value in movie_in.model_dump().items():
        setattr(movie, field, value)

    # Grava as alterações no banco
    db.commit()
    db.refresh(movie)
    return movie


# PATCH: altera só os campos que o cliente enviou.
def patch_movie(db: Session, movie_id: int, movie_in: MoviePatch) -> Movie:
    movie = get_movie(db, movie_id)

    # Só os campos enviados são alterados
    # exclude_unset=True: só entram os campos que o cliente realmente enviou.
    for field, value in movie_in.model_dump(exclude_unset=True).items():
        setattr(movie, field, value)

    # Grava as alterações no banco
    db.commit()
    db.refresh(movie)
    return movie


# Remove o filme do banco.
def delete_movie(db: Session, movie_id: int) -> None:
    movie = get_movie(db, movie_id)

    db.delete(movie)
    # Grava as alterações no banco
    db.commit()
