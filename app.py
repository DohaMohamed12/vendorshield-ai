"""VendorShield AI - الدور الأول: Login, Roles, Authorization"""
import os
import time
from collections import defaultdict
from datetime import datetime, timezone
from functools import wraps

import click
from flask import Flask, abort, jsonify, request
from flask_login import (LoginManager, UserMixin, current_user, login_required,
                         login_user, logout_user)
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect
from flask_wtf.csrf import CSRFError, generate_csrf
from werkzeug.exceptions import HTTPException
from werkzeug.security import check_password_hash, generate_password_hash

ROLES = ("admin", "analyst", "vendor")
MAX_FAILS, LOCK_SECONDS = 5, 300

app = Flask(__name__, static_folder="static", static_url_path="")
app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY") or os.urandom(32),
    SQLALCHEMY_DATABASE_URI=os.environ.get("DATABASE_URL", "sqlite:///vendorshield.db"),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    # على السيرفر بعد تفعيل HTTPS شغلي HTTPS=1
    SESSION_COOKIE_SECURE=os.environ.get("HTTPS") == "1",
)
db = SQLAlchemy(app)
CSRFProtect(app)
login_manager = LoginManager(app)
failed = defaultdict(list)  # email -> أوقات المحاولات الغلط


# ---------- Database ----------
class User(UserMixin, db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(10), nullable=False)
    vendor_id = db.Column(db.Integer)
    active = db.Column(db.Boolean, nullable=False, default=True)

    @property
    def is_active(self):
        return self.active

    def to_dict(self):
        return {"id": self.id, "email": self.email, "role": self.role,
                "vendor_id": self.vendor_id, "active": self.active}


class AuditLog(db.Model):
    __tablename__ = "audit_logs"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    action = db.Column(db.String(40), nullable=False)
    detail = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))


def audit(action, detail="", user_id=None):
    if user_id is None and current_user.is_authenticated:
        user_id = current_user.id
    db.session.add(AuditLog(user_id=user_id, action=action, detail=detail[:200]))
    db.session.commit()


@login_manager.user_loader
def load_user(user_id):
    user = db.session.get(User, int(user_id))
    return user if user and user.active else None


@login_manager.unauthorized_handler
def unauthorized():
    return jsonify(error="سجل الدخول الأول"), 401


def add_user(email, password, role, vendor_id=None):
    user = User(email=email.strip().lower(), role=role, vendor_id=vendor_id,
                password_hash=generate_password_hash(password))
    db.session.add(user)
    db.session.commit()
    return user


# ---------- Authorization (التيم كله يستخدمها) ----------
def roles_required(*roles):
    def decorator(view):
        @wraps(view)
        @login_required
        def wrapped(*args, **kwargs):
            if current_user.role not in roles:
                audit("access_denied", request.path)
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorator


def check_vendor_access(vendor_id):
    """الـ vendor يوصل لبياناته هو بس"""
    if current_user.role == "vendor" and current_user.vendor_id != vendor_id:
        audit("access_denied", request.path)
        abort(403)


def body():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        abort(400)
    return data


# ---------- Errors & headers ----------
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


# ---------- Routes ----------
@app.get("/")
def index():
    return app.send_static_file("index.html")


@app.get("/api/csrf")
def csrf_token():
    return jsonify(token=generate_csrf())


@app.post("/api/login")
def login():
    data = body()
    email = str(data.get("email", "")).strip().lower()[:120]
    now = time.time()
    failed[email] = [t for t in failed[email] if now - t < LOCK_SECONDS]
    if len(failed[email]) >= MAX_FAILS:
        return jsonify(error="محاولات كتير، استني 5 دقايق"), 429
    user = User.query.filter_by(email=email).first()
    if not (user and user.active
            and check_password_hash(user.password_hash, str(data.get("password", "")))):
        failed[email].append(now)
        audit("login_failed", email, user_id=user.id if user else None)
        return jsonify(error="البيانات غير صحيحة"), 401
    failed.pop(email, None)
    login_user(user)
    audit("login", email)
    return jsonify(user.to_dict())


@app.post("/api/logout")
@login_required
def logout():
    audit("logout", current_user.email)
    logout_user()
    return jsonify(ok=True)


@app.get("/api/me")
@login_required
def me():
    return jsonify(current_user.to_dict())


@app.get("/api/users")
@roles_required("admin")
def list_users():
    return jsonify([u.to_dict() for u in User.query.order_by(User.id)])


@app.post("/api/users")
@roles_required("admin")
def create_user():
    data = body()
    email = str(data.get("email", "")).strip().lower()
    password = str(data.get("password", ""))
    role = data.get("role")
    vendor_id = None
    if role == "vendor":
        try:
            vendor_id = int(data.get("vendor_id"))
        except (TypeError, ValueError):
            return jsonify(error="لازم رقم Vendor"), 400
    if role not in ROLES or "@" not in email or len(email) > 120 or len(password) < 12:
        return jsonify(error="راجعي البيانات (الباسورد 12 حرف على الأقل)"), 400
    if User.query.filter_by(email=email).first():
        return jsonify(error="الإيميل مستخدم"), 409
    user = add_user(email, password, role, vendor_id)
    audit("user_created", f"{email} ({role})")
    return jsonify(user.to_dict()), 201


@app.post("/api/users/<int:user_id>/toggle")
@roles_required("admin")
def toggle_user(user_id):
    user = db.session.get(User, user_id) or abort(404)
    if user.id == current_user.id:
        return jsonify(error="مينفعش توقفي حسابك"), 400
    user.active = not user.active
    audit("user_enabled" if user.active else "user_disabled", user.email)
    return jsonify(user.to_dict())


@app.get("/api/security-events")
@roles_required("admin")
def security_events():
    rows = AuditLog.query.order_by(AuditLog.id.desc()).limit(30)
    return jsonify([{"time": r.created_at.strftime("%Y-%m-%d %H:%M UTC"),
                     "action": r.action, "detail": r.detail} for r in rows])


@app.get("/api/vendors/<int:vendor_id>")
@roles_required(*ROLES)
def vendor_detail(vendor_id):
    check_vendor_access(vendor_id)
    return jsonify(vendor_id=vendor_id)  # التاني هيكمل البيانات هنا


@app.cli.command("create-admin")
@click.option("--email", prompt=True)
@click.password_option()
def create_admin(email, password):
    if len(password) < 12:
        raise click.ClickException("الباسورد لازم 12 حرف على الأقل")
    if User.query.filter_by(email=email.strip().lower()).first():
        raise click.ClickException("الإيميل مستخدم")
    add_user(email, password, "admin")
    click.echo("تم إنشاء الـ admin")


with app.app_context():
    db.create_all()
