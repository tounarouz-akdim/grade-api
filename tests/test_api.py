from app import app


def test_average_endpoint():
    client = app.test_client()
    resp = client.post("/average", json={"grades": [{"value": 14, "coef": 2},
                                                    {"value": 9, "coef": 1}]})
    assert resp.status_code == 200
    assert resp.get_json() == {"average": 12.33, "status": "validated"}


def test_invalid_input_returns_400():
    client = app.test_client()
    resp = client.post("/average", json={"grades": []})
    assert resp.status_code == 400
    assert "error" in resp.get_json()


def test_health():
    assert app.test_client().get("/health").get_json() == {"status": "ok"}
