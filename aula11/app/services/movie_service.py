"""Regras de negócio e acesso ao banco de dados para filmes."""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Movie
from app.schemas import MovieCreate, MoviePatch, MovieUpdate


def list_movies(
    db: Session,
    genre: str | None = None,
    year: int | None = None,
    skip: int = 0,
    limit: int = 10,
) -> list[Movie]:
    query = select(Movie)

    if genre is not None:
        query = query.where(func.lower(Movie.genre) == genre.lower())

    if year is not None:
        query = query.where(Movie.year == year)

    query = query.order_by(Movie.id).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def get_movie(db: Session, movie_id: int) -> Movie | None:
    return db.get(Movie, movie_id)


def update_movie(db: Session, movie: Movie, movie_in: MovieUpdate) -> Movie:
    
    for field, value in movie_in.model_dump().items():
        setattr(movie, field, value)

    db.commit()
    db.refresh(movie)

    return movie

def patch_movie(db: Session, movie: Movie, movie_in: MoviePatch) -> Movie:
    for field, value in movie_in.model_dump(exclude_unset=True).items():
        setattr(movie, field, value)

    db.commit()
    db.refresh(movie)
    return movie


def create_movie(db: Session, movie_in: MovieCreate) -> Movie:
    
    movie = Movie(**movie_in.model_dump())
    db.add(movie)
    db.commit()
    db.refresh(movie)
    return movie

def delete_movie(db: Session, movie: Movie):
    db.delete(movie)
    db.commit()