from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_login():
    res = client.post("/auth/register", json={"email": "test@docu.com", "password": "1234", "tenant_id": 1})
    assert res.status_code in (200, 400)
    res = client.post("/auth/login", json={"email": "test@docu.com", "password": "1234"})
    assert "access_token" in res.json()
