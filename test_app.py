from app import app

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"
    assert response.json["version"] == "0.1.0"

def test_seats():
    client = app.test_client()
    response = client.get("/seats")
    assert response.status_code == 200
    assert len(response.json["seats"]) > 0
