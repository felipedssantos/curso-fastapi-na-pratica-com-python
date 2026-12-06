"""Ponto de entrada da aplicação. Rode com: uvicorn app.main:app --reload"""
import time

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.exceptions import register_exception_handlers
from app.routers import auth, movies, users

# As tabelas agora são criadas pelas migrações do Alembic (alembic upgrade head),
# por isso não há mais Base.metadata.create_all() aqui.

app = FastAPI(
    # Título que aparece no topo da página /docs.
    title=settings.app_name,
    description="API para consulta de filmes. Projeto do curso FastAPI na prática.",
    version=settings.app_version,
    debug=settings.debug,
)

# Ativa as respostas de erro personalizadas (404 de filme, 409 de e-mail repetido).
register_exception_handlers(app)


# Middleware: roda a cada requisição. Aqui ele mede quanto tempo a API levou para responder.
# Middleware: função que roda em todas as requisições, antes e depois da rota.
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    # Guarda a hora em que a requisição chegou.
    start_time = time.perf_counter()
    # Deixa a requisição seguir para a rota e espera a resposta.
    response = await call_next(request)
    # Calcula o tempo gasto e coloca no cabeçalho da resposta.
    response.headers["X-Process-Time"] = f"{time.perf_counter() - start_time:.4f}"
    return response


# CORS: permite que navegadores com um front-end em outro endereço chamem esta API.
# É adicionado por último, então é o middleware mais externo.
# Libera o front-end de outros endereços (CORS). Sem isso, o navegador bloqueia a chamada.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    # Permite enviar cookies e cabeçalhos de autenticação.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registra as rotas de login (/auth).
app.include_router(auth.router)
# Registra as rotas de usuários (/users).
app.include_router(users.router)
# Registra as rotas de filmes (/movies).
app.include_router(movies.router)


# Rota raiz: só uma mensagem, útil para testar se a API responde.
@app.get("/", tags=["Início"], summary="Mensagem de boas-vindas")
async def root():
    return {"message": "Bem-vindo à API de Filmes!"}


# Usado pelo Docker e por serviços de hospedagem para saber se a API está no ar
@app.get("/health", tags=["Início"], summary="Verifica se a API está no ar")
async def health():
    return {"status": "ok"}
