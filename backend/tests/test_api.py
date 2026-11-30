"""End-to-end API checks. Requires a PostgreSQL database in backend/.env
(DATABASE_URL) and a JWT_SECRET. Run from the backend folder:  pytest"""

from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from app.main import app

PROFILE = {
    "age": 25, "gender": "male", "height_cm": 170, "current_weight_kg": 70,
    "activity_level": "moderately_active", "dietary_preference": "vegetarian",
    "health_goal": "lose_weight",
}
FOOD = {
    "food_name": "roti", "meal_type": "lunch", "quantity_grams": 100,
    "calories": 297, "protein": 9.8, "carbohydrates": 55, "fat": 3.7,
}


@pytest.fixture(scope="module")
def client():
    # Unique emails per run so the suite can be re-run on the same database
    import uuid
    run = uuid.uuid4().hex[:8]
    with TestClient(app) as c:
        c.emails = {"alice": f"alice+{run}@example.com", "bob": f"bob+{run}@example.com"}
        for name, email in c.emails.items():
            assert c.post("/auth/register", json={
                "full_name": name.title(), "email": email, "password": "password123",
            }).status_code == 201
        yield c


def login(client, name):
    r = client.post("/auth/login", json={"email": client.emails[name], "password": "password123"})
    assert r.status_code == 200
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def test_health(client):
    assert client.get("/health").status_code == 200


def test_login_rejects_wrong_password(client):
    r = client.post("/auth/login", json={"email": client.emails["alice"], "password": "wrongpass1"})
    assert r.status_code == 401


def test_duplicate_registration_rejected(client):
    r = client.post("/auth/register", json={
        "full_name": "Alice", "email": client.emails["alice"], "password": "password123",
    })
    assert r.status_code == 409


def test_protected_routes_require_token(client):
    assert client.get("/profile/").status_code == 401
    assert client.get("/food-logs/").status_code == 401
    assert client.post("/chatbot/message", json={"message": "hi"}).status_code == 401
    bad = {"Authorization": "Bearer not.a.token"}
    assert client.get("/profile/", headers=bad).status_code == 401


def test_profile_lifecycle(client):
    a = login(client, "alice")
    assert client.get("/profile/", headers=a).status_code in (404, 200)
    created = client.post("/profile/", json=PROFILE, headers=a)
    if created.status_code == 409:  # already created by an earlier run
        created = client.put("/profile/", json=PROFILE, headers=a)
    assert created.status_code == 200
    assert client.post("/profile/", json=PROFILE, headers=a).status_code == 409
    assert client.put("/profile/", json=dict(PROFILE, activity_level="couch"), headers=a).status_code == 422


def test_food_log_crud_and_isolation(client):
    a, b = login(client, "alice"), login(client, "bob")
    today = date.today().isoformat()
    r = client.post("/food-logs/", json=dict(FOOD, log_date=today), headers=a)
    assert r.status_code == 200
    fid = r.json()["id"]

    assert any(e["id"] == fid for e in client.get("/food-logs/", headers=a).json())
    assert all(e["id"] != fid for e in client.get("/food-logs/", headers=b).json())

    # Bob cannot touch Alice's entry
    assert client.put(f"/food-logs/{fid}", json=FOOD, headers=b).status_code == 404
    assert client.delete(f"/food-logs/{fid}", headers=b).status_code == 404

    # Alice can edit and delete her own
    assert client.put(f"/food-logs/{fid}", json=dict(FOOD, quantity_grams=200), headers=a).json()["quantity_grams"] == 200
    assert client.delete(f"/food-logs/{fid}", headers=a).status_code == 200


def test_history_range_and_validation(client):
    a = login(client, "alice")
    old = (date.today() - timedelta(days=3)).isoformat()
    client.post("/food-logs/", json=dict(FOOD, log_date=old), headers=a)
    r = client.get(f"/food-logs/?start_date={old}&end_date={date.today().isoformat()}", headers=a)
    assert r.status_code == 200 and any(e["log_date"] == old for e in r.json())
    assert client.post("/food-logs/", json=dict(FOOD, quantity_grams=0), headers=a).status_code == 422


def test_food_search(client):
    r = client.get("/foods/search?q=roti")
    assert r.status_code == 200 and r.json()["count"] >= 1


def test_chatbot_requires_config_and_valid_roles(client):
    a = login(client, "alice")
    bad_role = client.post("/chatbot/message", json={
        "message": "hi", "history": [{"role": "bogus", "content": "x"}],
    }, headers=a)
    assert bad_role.status_code == 422


def test_cors_allows_frontend(client):
    r = client.options("/food-logs/", headers={
        "Origin": "http://localhost:3000", "Access-Control-Request-Method": "GET",
    })
    assert r.headers.get("access-control-allow-origin") == "http://localhost:3000"
