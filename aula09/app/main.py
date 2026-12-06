from fastapi import FastAPI

from app.database import Base, engine
from app.routers import movies

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="API de Filmes",
)


app.include_router(movies.router)


@app.get("/", tags=["Início"], summary="Mensagem de boas vindas")
def root():
    return {"message": "Bem-vindo à API de Filmes!"}


