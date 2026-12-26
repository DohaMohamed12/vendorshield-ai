"""P2: الـ Vendors ورفع المستندات على S3"""
from flask import Blueprint, jsonify

from core.security import ROLES, check_vendor_access, roles_required

bp = Blueprint("vendors", __name__)


@bp.get("/api/vendors/<int:vendor_id>")
@roles_required(*ROLES)
def vendor_detail(vendor_id):
    check_vendor_access(vendor_id)
    return jsonify(vendor_id=vendor_id)  # P2 يكمل البيانات هنا
