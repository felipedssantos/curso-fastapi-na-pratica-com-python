from typing import Annotated
from fastapi import FastAPI, Query, HTTPException, status, Response
from app.schemas import MovieResponse, MovieCreate, MovieUpdate, MoviePatch

from sqlalchemy import func, select

from app.database import Base, SessionLocal, engine
from app.models import Movie

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="API de Filmes",
)



@app.get("/", tags=["Início"], summary="Mensagem de boas vindas")
def root():
    return {"message": "Bem-vindo à API de Filmes!"}


@app.get("/movies", response_model=list[MovieResponse], tags=["Filmes"], summary="Lista de filmes")
def list_movies(
    genre: str | None = None,
    year: int | None = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
):

    with SessionLocal() as db:
        query = select(Movie)

        if genre is not None:
            query = query.where(func.lower(Movie.genre) == genre.lower())

        if year is not None:
            query = query.where(Movie.year == year)

        query = query.order_by(Movie.id).offset(skip).limit(limit)
        return list(db.scalars(query).all())


@app.get("/movies/{movie_id}", response_model=MovieResponse, tags=["Filmes"], summary="Buscar um filme pelo ID")
def get_movie(movie_id: int):
    with SessionLocal() as db:
        movie = db.get(Movie, movie_id)

        if movie is None:
            raise HTTPException(status_code=404, detail="Filme não encontrado")

        return movie


@app.put("/movies/{movie_id}", response_model=MovieResponse, tags=["Filmes"], summary="Atualiza dados do filme (PUT)")
def update_movie(movie_id: int, movie_in: MovieUpdate):
    with SessionLocal() as db:
        movie = db.get(Movie, movie_id)

        if movie is None:
            raise HTTPException(status_code=404, detail="Filme não encontrado")

        for field, value in movie_in.model_dump().items():
            setattr(movie, field, value)

        db.commit()
        db.refresh(movie)

        return movie

@app.patch("/movies/{movie_id}", response_model=MovieResponse, tags=["Filmes"], summary="Atualiza alguns dados do filme (PATCH)")
def patch_movie(movie_id: int, movie_in: MoviePatch):
    with SessionLocal() as db:
        movie = db.get(Movie, movie_id)

        if movie is None:
            raise HTTPException(status_code=404, detail="Filme não encontrado")

        for field, value in movie_in.model_dump(exclude_unset=True).items():
            setattr(movie, field, value)

        db.commit()
        db.refresh(movie)
        return movie



@app.post("/movies", response_model=MovieResponse, status_code=status.HTTP_201_CREATED, tags=["Filmes"], summary="Cadastra um filme")
def create_movie(movie: MovieCreate):
    with SessionLocal() as db:
        db_movie = Movie(**movie.model_dump())
        db.add(db_movie)
        db.commit()
        db.refresh(db_movie)
        return db_movie

@app.delete("/movies/{movie_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Filmes"], summary="Remove um filme")
def delete_movie(movie_id: int):
    with SessionLocal() as db:
        movie = db.get(Movie, movie_id)

        if movie is None:
            raise HTTPException(status_code=404, detail="Filme não encontrado")

        db.delete(movie)
        db.commit()
    
    return Response(status_code=status.HTTP_204_NO_CONTENT)