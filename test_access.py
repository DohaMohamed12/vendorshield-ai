"""Application Access Control Test"""
import os
import secrets

import pytest

os.environ["DATABASE_URL"] = "sqlite:///:memory:"
from app import add_user, app, db, failed  # noqa: E402

PW = secrets.token_urlsafe(16)


@pytest.fixture
def client():
    app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
    failed.clear()
    with app.app_context():
        db.drop_all()
        db.create_all()
        add_user("admin@test.local", PW, "admin")
        add_user("analyst@test.local", PW, "analyst")
        add_user("vendor1@test.local", PW, "vendor", 1)
    return app.test_client()


def login(c, who, password=PW):
    return c.post("/api/login", json={"email": f"{who}@test.local", "password": password})


def test_anonymous_blocked(client):
    assert client.get("/api/users").status_code == 401
    assert client.get("/api/vendors/1").status_code == 401


@pytest.mark.parametrize("who", ["vendor1", "analyst"])
def test_non_admin_cannot_manage_users(client, who):
    assert login(client, who).status_code == 200
    assert client.get("/api/users").status_code == 403
    r = client.post("/api/users", json={"email": "x@test.local", "password": PW, "role": "admin"})
    assert r.status_code == 403


def test_vendor_isolation(client):
    login(client, "vendor1")
    assert client.get("/api/vendors/1").status_code == 200
    assert client.get("/api/vendors/2").status_code == 403


def test_disabled_user_loses_access(client):
    admin, vendor = client, app.test_client()
    login(admin, "admin")
    login(vendor, "vendor1")
    assert admin.post("/api/users/3/toggle").status_code == 200
    assert vendor.get("/api/me").status_code == 401


def test_lockout_after_failed_logins(client):
    for _ in range(5):
        assert login(client, "admin", "wrong").status_code == 401
    assert login(client, "admin").status_code == 429


def test_logout(client):
    login(client, "admin")
    client.post("/api/logout")
    assert client.get("/api/me").status_code == 401


def test_csrf_required(client):
    app.config["WTF_CSRF_ENABLED"] = True
    assert login(client, "admin").status_code == 400
