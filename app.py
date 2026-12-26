"""VendorShield AI - نقطة التشغيل. بيحمّل أي موديول جوه modules/ لوحده"""
import importlib
import os
import pkgutil

from flask import Flask, abort, jsonify, request, send_from_directory
from flask_wtf.csrf import CSRFError, generate_csrf
from werkzeug.exceptions import HTTPException

import modules
from core import csrf, db, login_manager

app = Flask(__name__, static_folder="web", static_url_path="")
app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY") or os.urandom(32),
    SQLALCHEMY_DATABASE_URI=os.environ.get("DATABASE_URL", "sqlite:///vendorshield.db"),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    # على السيرفر بعد تفعيل HTTPS شغل HTTPS=1
    SESSION_COOKIE_SECURE=os.environ.get("HTTPS") == "1",
)
db.init_app(app)
csrf.init_app(app)
login_manager.init_app(app)

MODULES = [m.name for m in pkgutil.iter_modules(modules.__path__)]
for name in MODULES:
    app.register_blueprint(importlib.import_module(f"modules.{name}.routes").bp)


@app.errorhandler(CSRFError)
def csrf_error(error):
    return jsonify(error="انتهت الجلسة، حدثي الصفحة"), 400


@app.errorhandler(HTTPException)
def http_error(error):
    return jsonify(error=error.name), error.code


@app.after_request
def security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "same-origin"
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
        "font-src https://fonts.gstatic.com; img-src 'self' data: blob:")
    if request.path.startswith("/api/"):
        response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/")
def index():
    return app.send_static_file("index.html")


@app.get("/modules/<name>/<path:filename>")
def module_file(name, filename):
    """ملفات الواجهة بس (فولدر web) - كود Python مش بيتبعت"""
    if name not in MODULES:
        abort(404)
    return send_from_directory(os.path.join(app.root_path, "modules", name, "web"), filename)


@app.get("/api/csrf")
def csrf_token():
    return jsonify(token=generate_csrf())


with app.app_context():
    db.create_all()
