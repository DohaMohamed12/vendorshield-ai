"""P4: تحليل المستندات بـ Bedrock"""
from flask import Blueprint

bp = Blueprint("ai", __name__)

# ضيف الـ APIs هنا. مثال:
#
# from flask import jsonify
# from core.security import roles_required
#
# @bp.get("/api/ai/ping")
# @roles_required("admin", "analyst")
# def ping():
#     return jsonify(ok=True)
