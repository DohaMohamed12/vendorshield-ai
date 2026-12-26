"""الجداول المشتركة. جداول كل موديول في models.py جوه الفولدر بتاعه"""
from datetime import datetime, timezone

from flask_login import UserMixin

from core import db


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
