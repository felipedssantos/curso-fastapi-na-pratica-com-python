"""Testes do cabeçalho X-Process-Time e das regras de CORS."""
def test_process_time_header(client):
    response = client.get("/")

    assert "x-process-time" in response.headers
    assert float(response.headers["x-process-time"]) >= 0


# Um endereço da lista do .env pode chamar a API.
def test_cors_allows_configured_origin(client):
    response = client.options(
        "/movies",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "GET",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"


# Um endereço fora da lista é recusado com 400.
def test_cors_blocks_unknown_origin(client):
    response = client.options(
        "/movies",
        headers={
            "Origin": "http://unknown-site.example.com",
            "Access-Control-Request-Method": "GET",
        },
    )

    assert response.status_code == 400
