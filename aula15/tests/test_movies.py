from tests.conftest import auth_headers

MOVIE = {
    "title": "Matrix",
    "director": "Lana e Lilly Wachowski",
    "genre": "Ficção científica",
    "year": 1999,
    "rating": 8.7,
}


def test_root(client):
    """Rota pública simples: deve devolver status 200 e a mensagem de boas vindas"""

    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Bem-vindo à API de Filmes!"}


def test_create_movie_requires_login(client):
    """Rota protegia sem token: deve bloquear com status 401"""

    response = client.post("/movies", json=MOVIE)

    assert response.status_code == 401


def test_create_movie(client, auth_headers):
    """Rota protegida com token (fixture auth_headers): deve criar o filme e devolver status 201"""

    response = client.post("/movies", json=MOVIE, headers=auth_headers)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Matrix"
    assert data["year"] == 1999


def test_get_movie_not_found(client):
    """Filme inexistente: deve retornar status 404"""

    response = client.get("/movies/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Filme 999 não encontrado"}
