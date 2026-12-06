USER = {
    "email": "joao@teste.com",
    "full_name": "João",
    "password": "Senha123@",
}


def test_create_user(client):
    """Cadastro do usuário retorna 201 e NUNCA deve retornar a senha (nem o hash) na resposta"""

    response = client.post("/users", json=USER)

    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "joao@teste.com"
    assert "password" not in data
    assert "hashed_password" not in data


def test_login(client):
    """Login com e-mail e senha corretos que devolve status 200 e um token bearer"""
    client.post("/users", json=USER)

    response = client.post(
        "/auth/login",
        data={
            "username": USER["email"],
            "password": USER["password"],
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["token_type"] == "bearer"
    assert data["access_token"]
