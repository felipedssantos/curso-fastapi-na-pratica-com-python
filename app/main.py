from typing import Annotated
from fastapi import FastAPI, Query, HTTPException, status
from app.schemas import MovieResponse, MovieCreate

app = FastAPI(
    title="API de Filmes",
)

MOVIES = [
    {
        "id": 1,
        "title": "O Poderoso Chefão",
        "director": "Francis Ford Coppola",
        "genre": "Drama",
        "year": 1972,
        "rating": 9.2,
    },
    {
        "id": 2,
        "title": "Matrix",
        "director": "Lana e Lilly Wachowski",
        "genre": "Ficção científica",
        "year": 1999,
        "rating": 8.7,
    },
    {
        "id": 3,
        "title": "A Origem",
        "director": "Christopher Nolan",
        "genre": "Ficção científica",
        "year": 2010,
        "rating": 8.8,
    },
    {
        "id": 4,
        "title": "Pulp Fiction",
        "director": "Quentin Tarantino",
        "genre": "Crime",
        "year": 1994,
        "rating": 8.9,
    },
    {
        "id": 5,
        "title": "Cidade de Deus",
        "director": "Fernando Meirelles",
        "genre": "Drama",
        "year": 2002,
        "rating": 8.6,
    },
    {
        "id": 6,
        "title": "Interestelar",
        "director": "Christopher Nolan",
        "genre": "Ficção científica",
        "year": 2014,
        "rating": 8.7,
    },
    {
        "id": 7,
        "title": "Parasita",
        "director": "Bong Joon-ho",
        "genre": "Suspense",
        "year": 2019,
        "rating": 8.5,
    },
    {
        "id": 8,
        "title": "O Auto da Compadecida",
        "director": "Guel Arraes",
        "genre": "Comédia",
        "year": 2000,
        "rating": 8.0,
    },
]


@app.get("/", tags=["Início"], summary="Mensagem de boas vindas")
async def root():
    return {"message": "Bem-vindo à API de Filmes!"}


@app.get("/movies", response_model=list[MovieResponse], tags=["Filmes"], summary="Lista de filmes")
async def list_movies(
    genre: str | None = None,
    year: int | None = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
):

    result = MOVIES

    if genre is not None:
        result = [
            movie for movie in result if str(movie["genre"]).lower() == genre.lower()
        ]

    if year is not None:
        result = [movie for movie in result if movie["year"] == year]

    return result[skip : skip + limit]


@app.get("/movies/{movie_id}", response_model=MovieResponse, tags=["Filmes"], summary="Buscar um filme pelo ID")
async def get_movie(movie_id: int):
    for movie in MOVIES:
        if movie["id"] == movie_id:
            return movie

    raise HTTPException(status_code=404, detail="Filme não encontrado")

@app.post("/movies", response_model=MovieResponse, status_code=status.HTTP_201_CREATED, tags=["Filmes"], summary="Cadastra um filme",)
async def create_movie(movie: MovieCreate):
    new_id = max(item["id"] for item in MOVIES) + 1 if MOVIES else 1
    new_movie = {"id": new_id, **movie.model_dump()}
    MOVIES.append(new_movie)
    return new_movie