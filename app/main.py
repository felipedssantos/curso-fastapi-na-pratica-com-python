from fastapi import FastAPI

from app.database import Base, engine
from app.routers import movies, users, auth
from app.config import settings

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title=settings.app_name,
    description="API para consulta de filmes. Projeto do curso FastAPI na prática",
    version=settings.app_version,
    debug=settings.debug,
)

app.include_router(auth.router)
app.include_router(movies.router)
app.include_router(users.router)


@app.get("/", tags=["Início"], summary="Mensagem de boas vindas")
def root():
    return {"message": "Bem-vindo à API de Filmes!"}
