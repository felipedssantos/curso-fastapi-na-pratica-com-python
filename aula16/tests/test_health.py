"""Teste da rota /health, usada para saber se a API está no AR"""


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
