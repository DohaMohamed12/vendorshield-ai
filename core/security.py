"""الحماية اللي التيم كله يستخدمها: roles_required و check_vendor_access و audit"""
from functools import wraps

from flask import abort, jsonify, request
from flask_login import current_user, login_required
from werkzeug.security import generate_password_hash

from core import db, login_manager
from core.models import AuditLog, User

ROLES = ("admin", "analyst", "vendor")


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
