import time

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from app.routers import movies, users, auth
from app.config import settings
from app.exceptions import register_exception_handlers

app = FastAPI(
    title=settings.app_name,
    description="API para consulta de filmes. Projeto do curso FastAPI na prática",
    version=settings.app_version,
    debug=settings.debug,
)


register_exception_handlers(app)


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):

    start_time = time.perf_counter()

    response = await call_next(request)

    response.headers["X-Process-Time"] = f"{time.perf_counter() - start_time:.4f}"
    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth.router)
app.include_router(movies.router)
app.include_router(users.router)


@app.get("/", tags=["Início"], summary="Mensagem de boas vindas")
def root():
    return {"message": "Bem-vindo à API de Filmes!"}


@app.get("/health", tags=["Início"], summary="Verifica se a API está no AR")
async def health():
    return {"status": "ok"}
