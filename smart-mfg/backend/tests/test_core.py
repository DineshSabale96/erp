import os
os.environ["DATABASE_URL"] = "sqlite:///test.db"
from fastapi.testclient import TestClient
from app.main import app

def tok(c, u, p="Demo@1234"):
    r = c.post("/api/v1/auth/login", json={"username": u, "password": p})
    return {"Authorization": f"Bearer {r.json()['access_token']}"} if r.status_code == 200 else None

def test_rbac_and_audit():
    with TestClient(app) as c:
        assert tok(c, "admin", "bad") is None
        inv, aud, qa = tok(c, "inv.mgr"), tok(c, "auditor"), tok(c, "qa.eng")
        body = {"code": "RM-TEST-1", "description": "t", "item_type": "RAW"}
        assert c.post("/api/v1/items", json=body, headers=aud).status_code == 403
        assert c.post("/api/v1/items", json=body, headers=inv).status_code == 201
        assert c.post("/api/v1/items", json=body, headers=inv).status_code == 409
        assert c.get("/api/v1/items", headers=qa).status_code == 403
        assert any(a["entity"] == "item" for a in c.get("/api/v1/audit-logs", headers=aud).json())
