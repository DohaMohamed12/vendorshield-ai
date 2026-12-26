import pytest


def test_anonymous_blocked(client):
    assert client.get("/api/users").status_code == 401
    assert client.get("/api/vendors/1").status_code == 401


@pytest.mark.parametrize("who", ["vendor1", "analyst"])
def test_non_admin_cannot_manage_users(client, login, password, who):
    assert login(client, who).status_code == 200
    assert client.get("/api/users").status_code == 403
    r = client.post("/api/users", json={"email": "x@test.local", "password": password, "role": "admin"})
    assert r.status_code == 403


def test_disabled_user_loses_access(app, client, login):
    admin, vendor = client, app.test_client()
    login(admin, "admin")
    login(vendor, "vendor1")
    assert admin.post("/api/users/3/toggle").status_code == 200
    assert vendor.get("/api/me").status_code == 401


def test_lockout_after_failed_logins(client, login):
    for _ in range(5):
        assert login(client, "admin", "wrong").status_code == 401
    assert login(client, "admin").status_code == 429


def test_logout(client, login):
    login(client, "admin")
    client.post("/api/logout")
    assert client.get("/api/me").status_code == 401


def test_csrf_required(app, client, login):
    app.config["WTF_CSRF_ENABLED"] = True
    assert login(client, "admin").status_code == 400


def test_python_files_are_not_served(client):
    for path in ("/modules/auth/routes.py", "/modules/auth/../routes.py", "/app.py", "/core/security.py"):
        assert client.get(path).status_code == 404
