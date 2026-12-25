from fastapi.testclient import TestClient

from app.main import dockerApp

client = TestClient(dockerApp)


def test_main():
    r=client.get("/")
    assert r.status_code==200
    assert r.json()=={"success": True, "message": "Welcome to Demo FastAPI Application 2.0!!"}
