from fastapi import FastAPI

app = FastAPI(
    title="API de Filmes",
)


@app.get("/", tags=["Início"], summary="Mensagem de boas vindas")
async def root():
    return {"message": "Bem-vindo à API de Filmes!"}


@app.get("/movies", tags=["Filmes"], summary="Lista de filmes")
async def list_movies():
    return [
        {"id": 1, "title": "O Poderoso Chefão", "year": 1972},
        {"id": 2, "title": "Matrix", "year": 1999},
        {"id": 3, "title": "A Origem", "year": 2010},
    ]
