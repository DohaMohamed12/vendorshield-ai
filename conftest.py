"""إعدادات الاختبارات المشتركة لكل الموديولز"""
import os
import secrets

import pytest

os.environ["DATABASE_URL"] = "sqlite:///:memory:"
from app import app as flask_app  # noqa: E402
from core import db  # noqa: E402
from core.security import add_user  # noqa: E402
from modules.auth.routes import failed  # noqa: E402

PW = secrets.token_urlsafe(16)


@pytest.fixture
def app():
    flask_app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
    failed.clear()
    with flask_app.app_context():
        db.drop_all()
        db.create_all()
        add_user("admin@test.local", PW, "admin")
        add_user("analyst@test.local", PW, "analyst")
        add_user("vendor1@test.local", PW, "vendor", 1)
    return flask_app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def login():
    def _login(c, who, password=PW):
        return c.post("/api/login", json={"email": f"{who}@test.local", "password": password})
    return _login


@pytest.fixture
def password():
    return PW
