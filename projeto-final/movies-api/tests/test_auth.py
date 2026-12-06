"""Testes das rotas de usuários e de login."""
# Dados de um usuário de teste, reutilizados em vários testes.
USER = {
    "email": "ana@example.com",
    "full_name": "Ana Souza",
    "password": "minha-senha-123",
}


# Cadastro: deve devolver 201 e não mostrar a senha.
def test_create_user(client):
    response = client.post("/users", json=USER)

    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "ana@example.com"
    assert data["full_name"] == "Ana Souza"
    assert "password" not in data
    assert "hashed_password" not in data


# O mesmo e-mail duas vezes deve dar 409 (conflito).
def test_create_user_with_duplicate_email(client):
    client.post("/users", json=USER)

    response = client.post("/users", json=USER)

    assert response.status_code == 409


# E-mail sem formato válido deve dar 422 (erro de validação).
def test_create_user_with_invalid_email(client):
    response = client.post("/users", json={**USER, "email": "not-an-email"})

    assert response.status_code == 422


def test_create_user_with_short_password(client):
    response = client.post("/users", json={**USER, "password": "123"})

    assert response.status_code == 422


# Login com dados corretos deve devolver um token.
def test_login(client):
    client.post("/users", json=USER)

    response = client.post(
        "/auth/login",
        data={"username": USER["email"], "password": USER["password"]},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["token_type"] == "bearer"
    assert data["access_token"]


# Senha errada deve dar 401.
def test_login_with_wrong_password(client):
    client.post("/users", json=USER)

    response = client.post(
        "/auth/login",
        data={"username": USER["email"], "password": "wrong-password"},
    )

    assert response.status_code == 401


def test_login_with_unknown_user(client):
    response = client.post(
        "/auth/login",
        data={"username": "nobody@example.com", "password": "whatever-123"},
    )

    assert response.status_code == 401


# Com token válido, /users/me devolve os dados do usuário.
def test_read_current_user(client, auth_headers):
    response = client.get("/users/me", headers=auth_headers)

    assert response.status_code == 200
    assert response.json()["email"] == "ana@example.com"


# Sem token, a rota deve bloquear com 401.
def test_read_current_user_without_token(client):
    response = client.get("/users/me")

    assert response.status_code == 401


def test_read_current_user_with_invalid_token(client):
    response = client.get("/users/me", headers={"Authorization": "Bearer invalid-token"})

    assert response.status_code == 401
