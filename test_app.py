from app import app

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"
    assert response.json["version"] == "0.2.0"

def test_seats_off(monkeypatch):
    monkeypatch.setenv("FEATURE_FLOOR", "false")
    client = app.test_client()
    response = client.get("/seats")
    assert response.status_code == 200
    assert response.json["seats"][0] == "A01"

def test_seats_on(monkeypatch):
    monkeypatch.setenv("FEATURE_FLOOR", "true")
    client = app.test_client()
    response = client.get("/seats")
    assert response.status_code == 200
    assert response.json["seats"][0]["floor"] == 1

def test_intentional_failure():
    assert False, "Intentional release failure"
