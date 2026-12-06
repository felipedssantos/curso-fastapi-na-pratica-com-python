from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, Response, status, Depends

from app.dependencies import DbSession, get_current_user
from app.schemas import MovieCreate, MoviePatch, MovieResponse, MovieUpdate
from app.services import movie_service

router = APIRouter(prefix="/movies", tags=["Filmes"])


@router.get("", response_model=list[MovieResponse], summary="Lista de filmes")
def list_movies(
    db: DbSession,
    genre: str | None = None,
    year: int | None = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
):
    return movie_service.list_movies(db, genre=genre, year=year, skip=skip, limit=limit)


@router.get(
    "/{movie_id}", response_model=MovieResponse, summary="Buscar um filme pelo ID"
)
def get_movie(movie_id: int, db: DbSession):
    movie = movie_service.get_movie(db, movie_id)

    if movie is None:
        raise HTTPException(status_code=404, detail="Filme não encontrado")

    return movie


@router.put(
    "/{movie_id}",
    response_model=MovieResponse,
    summary="Atualiza dados do filme (PUT)",
    dependencies=[Depends(get_current_user)],
)
def update_movie(movie_id: int, movie_in: MovieUpdate, db: DbSession):

    movie = movie_service.get_movie(db, movie_id)

    if movie is None:
        raise HTTPException(status_code=404, detail="Filme não encontrado")

    return movie_service.update_movie(db, movie, movie_in)


@router.patch(
    "/{movie_id}",
    response_model=MovieResponse,
    summary="Atualiza alguns dados do filme (PATCH)",
    dependencies=[Depends(get_current_user)],
)
def patch_movie(movie_id: int, movie_in: MoviePatch, db: DbSession):
    movie = movie_service.get_movie(db, movie_id)

    if movie is None:
        raise HTTPException(status_code=404, detail="Filme não encontrado")

    return movie_service.patch_movie(db, movie, movie_in)


@router.post(
    "",
    response_model=MovieResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastra um filme",
    dependencies=[Depends(get_current_user)],
)
def create_movie(movie_in: MovieCreate, db: DbSession):
    return movie_service.create_movie(db, movie_in)


@router.delete(
    "/{movie_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Remove um filme",
    dependencies=[Depends(get_current_user)],
)
def delete_movie(movie_id: int, db: DbSession):

    movie = movie_service.get_movie(db, movie_id)

    if movie is None:
        raise HTTPException(status_code=404, detail="Filme não encontrado")

    movie_service.delete_movie(db, movie)

    return Response(status_code=status.HTTP_204_NO_CONTENT)
