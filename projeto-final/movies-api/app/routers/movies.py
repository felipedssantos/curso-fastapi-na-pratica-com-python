"""Rotas de filmes: listar, buscar, cadastrar, atualizar, alterar parcialmente e remover."""
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response, status

from app.dependencies import DbSession, get_current_user
from app.schemas import MovieCreate, MoviePatch, MovieResponse, MovieUpdate
from app.services import movie_service

router = APIRouter(prefix="/movies", tags=["Filmes"])


# Consultar filmes é público: não precisa de login
@router.get("", response_model=list[MovieResponse], summary="Lista filmes com filtros")
def list_movies(
    db: DbSession,
    genre: str | None = None,
    year: int | None = None,
    # Paginação: quantos filmes pular e quantos mostrar
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
):
    return movie_service.list_movies(db, genre=genre, year=year, skip=skip, limit=limit)


@router.get("/{movie_id}", response_model=MovieResponse, summary="Busca um filme pelo id")
def get_movie(movie_id: int, db: DbSession):
    return movie_service.get_movie(db, movie_id)


# Cadastrar, atualizar e remover exigem um usuário logado (token válido)
@router.post(
    "",
    response_model=MovieResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastra um filme",
    # Exige login (token válido)
    dependencies=[Depends(get_current_user)],
)
def create_movie(movie_in: MovieCreate, db: DbSession):
    return movie_service.create_movie(db, movie_in)


@router.put(
    "/{movie_id}",
    response_model=MovieResponse,
    summary="Atualiza todos os dados de um filme",
    # Exige login (token válido)
    dependencies=[Depends(get_current_user)],
)
# PUT: exige todos os campos obrigatórios no corpo.
def update_movie(movie_id: int, movie_in: MovieUpdate, db: DbSession):
    return movie_service.update_movie(db, movie_id, movie_in)


@router.patch(
    "/{movie_id}",
    response_model=MovieResponse,
    summary="Atualiza apenas alguns dados de um filme",
    # Exige login (token válido)
    dependencies=[Depends(get_current_user)],
)
# PATCH: aceita só os campos que o cliente quer mudar.
def patch_movie(movie_id: int, movie_in: MoviePatch, db: DbSession):
    # Passa o trabalho para o service.
    return movie_service.patch_movie(db, movie_id, movie_in)


# DELETE: remove o filme. A resposta é 204, sem corpo.
@router.delete(
    "/{movie_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Remove um filme",
    # Exige login (token válido)
    dependencies=[Depends(get_current_user)],
)
def delete_movie(movie_id: int, db: DbSession):
    # Pede ao service para remover o filme.
    movie_service.delete_movie(db, movie_id)

    # Resposta vazia com status 204 (deu certo, sem conteúdo).
    return Response(status_code=status.HTTP_204_NO_CONTENT)
