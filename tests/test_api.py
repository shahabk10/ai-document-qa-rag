from fastapi.testclient import TestClient
from document_qa.api import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200 and r.json()["status"] == "ok"

def test_add_and_ask():
    client.post("/documents", json={"text": "Python is used for AI. " * 10, "source": "notes"})
    r = client.post("/ask", json={"question": "What is used for AI?"})
    assert r.status_code == 200 and "Python" in r.json()["answer"]
