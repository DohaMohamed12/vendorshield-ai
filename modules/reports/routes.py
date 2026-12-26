"""P5: الـ Dashboard والتقارير والـ Logging"""
from flask import Blueprint

bp = Blueprint("reports", __name__)

# ضيف الـ APIs هنا. مثال:
#
# from flask import jsonify
# from core.security import roles_required
#
# @bp.get("/api/reports/ping")
# @roles_required("admin", "analyst")
# def ping():
#     return jsonify(ok=True)
