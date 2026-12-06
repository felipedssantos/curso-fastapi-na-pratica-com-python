import os
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base
from app.dependencies import get_db
from app.main import app

os.environ["DATABASE_URL"] = "sqlite://"
os.environ["SECRET_KEY"] = "7wf8e7fh8w7eyfwyf98asyuf0"
os.environ["CORS_ORIGINS"] = '["http://localhost:3000", "http://127.0.0.1:3000"]'


test_engine = create_engine(
    "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(bind=test_engine, autoflush=False)


@pytest.fixture()
def db_session():
    """Cria as tabelas vazias do banco de dados antes de cada teste e as apaga depois"""

    Base.metadata.create_all(bind=test_engine)
    session = TestingSessionLocal()

    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=test_engine)


@pytest.fixture()
def client(db_session):
    """TestClient configurado para utilizar o banco de dados de teste e não o banco real"""

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture()
def auth_headers(client):
    """Cria um usuário, faz login, e devolve o cabeçalho Authorization pronto"""

    client.post(
        "/users",
        json={
            "email": "joao@teste.com",
            "full_name": "João",
            "password": "Senha123@",
        },
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "joao@teste.com",
            "password": "Senha123@",
        },
    )

    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
