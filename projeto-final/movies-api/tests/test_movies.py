"""Testes das rotas de filmes: CRUD, filtros, paginação e proteção por login."""
# Dados de um filme de teste, reutilizados nos testes.
MOVIE = {
    "title": "Matrix",
    "director": "Lana e Lilly Wachowski",
    "genre": "Ficção científica",
    "year": 1999,
    "rating": 8.7,
}


# Ajudante: cadastra um filme pela API. **changes troca só os campos que você informar.
def create_movie(client, auth_headers, **changes):
    """Auxiliar: cadastra um filme pela API e devolve os dados da resposta."""
    response = client.post("/movies", json={**MOVIE, **changes}, headers=auth_headers)
    assert response.status_code == 201
    return response.json()


def test_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Bem-vindo à API de Filmes!"}


def test_list_movies_empty(client):
    response = client.get("/movies")

    assert response.status_code == 200
    assert response.json() == []


# Cadastrar sem token deve dar 401.
def test_create_movie_requires_login(client):
    response = client.post("/movies", json=MOVIE)

    assert response.status_code == 401


def test_create_movie(client, auth_headers):
    response = client.post("/movies", json=MOVIE, headers=auth_headers)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Matrix"
    assert data["year"] == 1999


def test_create_movie_with_invalid_year(client, auth_headers):
    response = client.post("/movies", json={**MOVIE, "year": 1500}, headers=auth_headers)

    assert response.status_code == 422


def test_get_movie(client, auth_headers):
    created = create_movie(client, auth_headers)

    response = client.get(f"/movies/{created['id']}")

    assert response.status_code == 200
    assert response.json()["title"] == "Matrix"


def test_get_movie_not_found(client):
    response = client.get("/movies/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Filme 999 não encontrado"}


def test_list_movies_filter_by_genre(client, auth_headers):
    create_movie(client, auth_headers, title="Matrix", genre="Ficção científica")
    create_movie(client, auth_headers, title="Cidade de Deus", genre="Drama")

    response = client.get("/movies", params={"genre": "drama"})

    assert response.status_code == 200
    titles = [movie["title"] for movie in response.json()]
    assert titles == ["Cidade de Deus"]


# skip e limit: a paginação precisa devolver as páginas certas.
def test_list_movies_pagination(client, auth_headers):
    for number in range(3):
        create_movie(client, auth_headers, title=f"Movie {number}")

    first_page = client.get("/movies", params={"limit": 2})
    second_page = client.get("/movies", params={"skip": 2, "limit": 2})

    assert len(first_page.json()) == 2
    assert len(second_page.json()) == 1


def test_list_movies_limit_too_big(client):
    response = client.get("/movies", params={"limit": 1000})

    assert response.status_code == 422


def test_update_movie(client, auth_headers):
    created = create_movie(client, auth_headers)

    response = client.put(
        f"/movies/{created['id']}",
        json={**MOVIE, "title": "Matrix Reloaded", "year": 2003},
        headers=auth_headers,
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Matrix Reloaded"
    assert response.json()["year"] == 2003


def test_update_movie_not_found(client, auth_headers):
    response = client.put("/movies/999", json=MOVIE, headers=auth_headers)

    assert response.status_code == 404


# PATCH: muda a nota e mantém o título e o ano.
def test_patch_movie_changes_only_sent_fields(client, auth_headers):
    created = create_movie(client, auth_headers)

    response = client.patch(
        f"/movies/{created['id']}",
        json={"rating": 9.5},
        headers=auth_headers,
    )

    assert response.status_code == 200
    assert response.json()["rating"] == 9.5
    # Os outros campos continuam iguais
    assert response.json()["title"] == MOVIE["title"]
    assert response.json()["year"] == MOVIE["year"]


def test_patch_movie_not_found(client, auth_headers):
    response = client.patch("/movies/999", json={"rating": 9}, headers=auth_headers)

    assert response.status_code == 404


def test_patch_movie_invalid_value(client, auth_headers):
    created = create_movie(client, auth_headers)

    response = client.patch(
        f"/movies/{created['id']}",
        json={"year": 1500},
        headers=auth_headers,
    )

    assert response.status_code == 422


def test_patch_movie_requires_login(client, auth_headers):
    created = create_movie(client, auth_headers)

    response = client.patch(f"/movies/{created['id']}", json={"rating": 9})

    assert response.status_code == 401


# Remove o filme e confere que ele não existe mais (404).
def test_delete_movie(client, auth_headers):
    created = create_movie(client, auth_headers)

    delete_response = client.delete(f"/movies/{created['id']}", headers=auth_headers)
    get_response = client.get(f"/movies/{created['id']}")

    assert delete_response.status_code == 204
    assert get_response.status_code == 404


def test_delete_movie_requires_login(client, auth_headers):
    created = create_movie(client, auth_headers)

    response = client.delete(f"/movies/{created['id']}")

    assert response.status_code == 401
