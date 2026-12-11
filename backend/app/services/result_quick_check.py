"""Quick check of a few lab values a doctor types in. Rule-based and stateless.

Compares each value with the reference range the doctor supplies, with optional critical limits, and with an
optional previous value. Nothing is stored or sent anywhere: the numbers come in, the flags go out. The doctor
decides; these are prompts for attention, not a diagnosis.
"""

from __future__ import annotations

import re

DEFAULT_DELTA_PERCENT = 30.0
MAX_ITEMS = 50

DISCLAIMER = (
    "Gợi ý tự động theo các giá trị bạn nhập, chỉ để hỗ trợ soi nhanh. Quyết định chuyên môn "
    "thuộc về bác sĩ; kết quả cần được đối chiếu với lâm sàng và hướng dẫn của phòng xét nghiệm."
)

CHECKLIST = [
    "Đúng bệnh nhân, đúng mẫu, đúng ngày lấy mẫu.",
    "Đơn vị và khoảng tham chiếu đúng với phương pháp của lab trả kết quả.",
    "Giá trị bất thường hoặc nguy kịch: xác nhận lại với lab, cân nhắc xét nghiệm lại.",
    "Thay đổi lớn so với lần trước: loại trừ nhầm mẫu hoặc sai đơn vị trước khi kết luận.",
    "Ghi nhận việc đã báo bác sĩ hoặc bệnh nhân với giá trị nguy kịch.",
]

LABELS = {
    "normal": "Trong khoảng tham chiếu",
    "low": "Thấp hơn khoảng tham chiếu",
    "high": "Cao hơn khoảng tham chiếu",
    "critical_low": "Nguy kịch: quá thấp",
    "critical_high": "Nguy kịch: quá cao",
    "unknown": "Chưa đánh giá được",
}

_NUM = r"-?\d+(?:\.\d+)?"


def to_number(value) -> float | None:
    """'5,4' and '5.4' both work. Text such as 'Dương tính' or '<0.5' gives None."""
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip().replace(",", ".")
    return float(text) if re.fullmatch(_NUM, text) else None


def parse_range(text) -> tuple[float | None, float | None]:
    """'4.0-6.0', '4,0 – 6,0', '<5.7', '>=40' -> (low, high). Anything else -> (None, None)."""
    t = str(text or "").strip().replace(",", ".")
    m = re.fullmatch(rf"({_NUM})\s*(?:-|–|—|đến)\s*({_NUM})", t)
    if m:
        low, high = float(m.group(1)), float(m.group(2))
        return (low, high) if low <= high else (None, None)
    m = re.fullmatch(rf"(?:<=|≤|<)\s*({_NUM})", t)
    if m:
        return None, float(m.group(1))
    m = re.fullmatch(rf"(?:>=|≥|>)\s*({_NUM})", t)
    if m:
        return float(m.group(1)), None
    return None, None


def classify(value: float, low, high, panic_low=None, panic_high=None) -> str:
    if panic_high is not None and value >= panic_high:
        return "critical_high"
    if panic_low is not None and value <= panic_low:
        return "critical_low"
    if high is not None and value > high:
        return "high"
    if low is not None and value < low:
        return "low"
    if low is None and high is None:
        return "unknown"
    return "normal"


def _delta(current: float, previous: float, limit: float) -> dict:
    if previous == 0:
        exceeded = current != 0
        return {"previous": previous, "change_percent": None, "exceeded": exceeded, "limit_percent": limit}
    change = (current - previous) / abs(previous) * 100
    return {"previous": previous, "change_percent": round(change, 1), "exceeded": abs(change) >= limit, "limit_percent": limit}


def review_item(item: dict) -> dict:
    name = str(item.get("test") or "").strip()[:100] or "(không tên)"
    unit = str(item.get("unit") or "").strip()[:30]
    raw_value = item.get("value")
    value = to_number(raw_value)
    low, high = to_number(item.get("low")), to_number(item.get("high"))
    reference = str(item.get("reference") or "").strip()[:100]
    if low is None and high is None and reference:
        low, high = parse_range(reference)
    panic_low, panic_high = to_number(item.get("panic_low")), to_number(item.get("panic_high"))
    limit = to_number(item.get("delta_limit_percent")) or DEFAULT_DELTA_PERCENT

    notes: list[str] = []
    out = {"test": name, "value": raw_value if value is None else value, "unit": unit}

    if value is None:
        status = "unknown"
        notes.append("Giá trị không phải số, cần đọc trực tiếp trên phiếu kết quả.")
    else:
        status = classify(value, low, high, panic_low, panic_high)
        if status == "unknown":
            notes.append("Chưa có khoảng tham chiếu nên chưa so sánh được.")
        elif status in ("critical_low", "critical_high"):
            notes.append("Giá trị nguy kịch: cần xác nhận với lab và báo bác sĩ ngay theo quy trình.")
        elif status in ("low", "high"):
            notes.append("Ngoài khoảng tham chiếu, cần bác sĩ xem xét cùng lâm sàng.")
        if reference and low is None and high is None:
            notes.append("Không đọc được khoảng tham chiếu đã nhập (ví dụ đúng: 4.0-6.0, <5.7, >=40).")

    out["reference"] = reference or (None if low is None and high is None else f"{'' if low is None else low}-{'' if high is None else high}")
    out["status"] = status
    out["label"] = LABELS[status]

    previous = to_number(item.get("previous"))
    if value is not None and previous is not None:
        delta = _delta(value, previous, limit)
        out["delta"] = delta
        if delta["exceeded"]:
            pct = "" if delta["change_percent"] is None else f" ({delta['change_percent']:+g}%)"
            notes.append(f"Thay đổi lớn so với lần trước{pct}; kiểm tra lại mẫu và đơn vị.")
    out["notes"] = notes
    return out


def review(items) -> dict:
    results = [review_item(it) for it in list(items)[:MAX_ITEMS] if isinstance(it, dict)]

    def priority(r):
        if r["status"].startswith("critical"):
            return 0
        if r["status"] in ("low", "high"):
            return 1
        if r.get("delta", {}).get("exceeded"):
            return 2
        return 3

    attention = [r for r in results if priority(r) < 3]
    attention.sort(key=priority)
    counts = {key: sum(1 for r in results if r["status"] == key) for key in LABELS}
    return {
        "items": results,
        "attention": [r["test"] for r in attention],
        "counts": counts,
        "checklist": CHECKLIST,
        "disclaimer": DISCLAIMER,
    }
