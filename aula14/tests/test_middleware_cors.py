def test_process_time_header(client):

    response = client.get("/")

    assert "x-process-time" in response.headers
    assert float(response.headers["x-process-time"]) >= 0


def test_cors_allow_configured_origin(client):

    response = client.options(
        "/movies",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-method": "GET",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"


def test_cors_blocks_unknown_origin(client):
    response = client.options(
        "/movies",
        headers={
            "Origin": "http://algumsite.com",
            "Access-Control-Request-Method": "GET",
        },
    )

    assert response.status_code == 400
