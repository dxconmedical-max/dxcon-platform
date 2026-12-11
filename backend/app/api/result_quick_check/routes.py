"""POST /api/v1/quick-result-check: soi nhanh vài chỉ số do bác sĩ/nhân viên lab nhập.

Stateless and rule-based: the values are not stored, not logged and not sent to any external service.
"""

from __future__ import annotations

from flask import Blueprint, request

from app.core.authz import roles_required
from app.services import result_quick_check

result_quick_check_bp = Blueprint("result_quick_check", __name__, url_prefix="/api/v1/quick-result-check")

_ROLES = ("SUPER_ADMIN", "SYSTEM_ADMIN", "ADMIN", "DOCTOR", "LAB_TECHNICIAN")


@result_quick_check_bp.route("", methods=["POST"])
@roles_required(*_ROLES)
def quick_result_check():
    body = request.get_json(silent=True) or {}
    items = body.get("items")
    if not isinstance(items, list) or not items:
        return {"success": False, "error": "Cần ít nhất một chỉ số trong danh sách 'items'."}, 400
    if len(items) > result_quick_check.MAX_ITEMS:
        return {"success": False, "error": f"Tối đa {result_quick_check.MAX_ITEMS} chỉ số mỗi lần."}, 400
    return {"success": True, "data": result_quick_check.review(items)}
