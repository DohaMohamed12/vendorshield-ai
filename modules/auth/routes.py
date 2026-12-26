"""P1: الدخول، المستخدمين، الصلاحيات"""
import time
from collections import defaultdict

import click
from flask import Blueprint, abort, jsonify, request
from flask_login import current_user, login_required, login_user, logout_user
from werkzeug.security import check_password_hash

from core import db
from core.models import AuditLog, User
from core.security import ROLES, add_user, audit, body, roles_required

bp = Blueprint("auth", __name__, cli_group=None)
MAX_FAILS, LOCK_SECONDS = 5, 300
failed = defaultdict(list)  # email -> أوقات المحاولات الغلط


@bp.post("/api/login")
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


@bp.post("/api/logout")
@login_required
def logout():
    audit("logout", current_user.email)
    logout_user()
    return jsonify(ok=True)


@bp.get("/api/me")
@login_required
def me():
    return jsonify(current_user.to_dict())


@bp.get("/api/users")
@roles_required("admin")
def list_users():
    return jsonify([u.to_dict() for u in User.query.order_by(User.id)])


@bp.post("/api/users")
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


@bp.post("/api/users/<int:user_id>/toggle")
@roles_required("admin")
def toggle_user(user_id):
    user = db.session.get(User, user_id) or abort(404)
    if user.id == current_user.id:
        return jsonify(error="مينفعش توقفي حسابك"), 400
    user.active = not user.active
    audit("user_enabled" if user.active else "user_disabled", user.email)
    return jsonify(user.to_dict())


@bp.get("/api/security-events")
@roles_required("admin")
def security_events():
    rows = AuditLog.query.order_by(AuditLog.id.desc()).limit(30)
    return jsonify([{"time": r.created_at.strftime("%Y-%m-%d %H:%M UTC"),
                     "action": r.action, "detail": r.detail} for r in rows])


@bp.cli.command("create-admin")
@click.option("--email", prompt=True)
@click.password_option()
def create_admin(email, password):
    if len(password) < 12:
        raise click.ClickException("الباسورد لازم 12 حرف على الأقل")
    if User.query.filter_by(email=email.strip().lower()).first():
        raise click.ClickException("الإيميل مستخدم")
    add_user(email, password, "admin")
    click.echo("تم إنشاء الـ admin")
