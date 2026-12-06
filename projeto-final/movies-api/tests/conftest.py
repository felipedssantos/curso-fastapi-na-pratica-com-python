"""Configuração compartilhada dos testes: banco de testes, cliente e login de exemplo."""
import os

# Estas variáveis precisam ser definidas ANTES de importar o app,
# assim os testes nunca usam o banco real nem a chave secreta real.
os.environ["DATABASE_URL"] = "sqlite://"
os.environ["SECRET_KEY"] = "test-secret-key-with-at-least-32-characters"
os.environ["CORS_ORIGINS"] = '["http://localhost:3000"]'

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.orm import sessionmaker  # noqa: E402
from sqlalchemy.pool import StaticPool  # noqa: E402

from app import models  # noqa: E402, F401
from app.database import Base  # noqa: E402
from app.dependencies import get_db  # noqa: E402
from app.main import app  # noqa: E402

# Banco SQLite em memória, usado só pelos testes.
# O StaticPool mantém uma única conexão, então os dados sobrevivem entre as consultas.
test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=test_engine, autoflush=False)


# Fixture: função que prepara algo para os testes. O pytest a chama sozinho quando um teste pede.
@pytest.fixture()
# Sessão do banco de testes. Cria as tabelas antes e apaga depois de cada teste.
def db_session():
    """Cria as tabelas vazias antes de cada teste e as apaga depois."""
    # Cria as tabelas antes do teste
    Base.metadata.create_all(bind=test_engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        # Apaga as tabelas depois do teste
        Base.metadata.drop_all(bind=test_engine)


@pytest.fixture()
# Cliente HTTP: faz requisições à API direto na memória, sem subir um servidor.
def client(db_session):
    """Cliente de testes que usa o banco de testes no lugar do banco real."""

    def override_get_db():
        yield db_session

    # Troca o banco real pelo de testes
    # Troca o banco real pelo banco de testes enquanto o teste roda.
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    # Desfaz a troca depois do teste
    app.dependency_overrides.clear()


@pytest.fixture()
# Cria um usuário, faz login e devolve o cabeçalho pronto para as rotas protegidas.
def auth_headers(client):
    """Cria um usuário, faz login e devolve o cabeçalho Authorization."""
    client.post(
        "/users",
        json={"email": "ana@example.com", "full_name": "Ana Souza", "password": "minha-senha-123"},
    )
    response = client.post(
        "/auth/login",
        data={"username": "ana@example.com", "password": "minha-senha-123"},
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
