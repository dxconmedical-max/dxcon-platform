"""Public Vietnamese test finder: GET /api/v1/public/test-finder?q=...

Rule-based, no external AI and no patient data. Returns general topic info and matching catalog test names
(no prices). Per-IP rate limit; read-only.
"""

from __future__ import annotations

from flask import Blueprint, request

from app.api.reception_workspace.routes import _client_ip
from app.core.rate_limit import rate_limiter
from app.models.test_catalog import TestCatalog
from app.services import test_finder

test_finder_bp = Blueprint("test_finder", __name__, url_prefix="/api/v1/public")

PER_IP_PER_MINUTE = 30


@test_finder_bp.route("/test-finder", methods=["GET"])
def public_test_finder():
    q = " ".join(str(request.args.get("q") or "").split())[:100]
    if len(q) < 2:
        return {"success": False, "error": "Vui lòng nhập ít nhất 2 ký tự."}, 400
    ip = _client_ip() or "unknown"
    if not rate_limiter.allow(f"test-finder:{ip}", PER_IP_PER_MINUTE, 60):
        return {"success": False, "error": "Bạn tìm quá nhanh. Vui lòng thử lại sau một lát."}, 429
    rows = TestCatalog.query.order_by(TestCatalog.name).limit(2000).all()
    return {"success": True, "data": test_finder.search(q, rows)}, 200
