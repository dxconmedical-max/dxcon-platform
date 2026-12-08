"""Operational early-warning rules for DxCon staff.

Plain rule-based checks over internal operating numbers: the sample queue, payables to partner labs,
cold-chain boxes and order volume. No patient data leaves the system and no external AI is involved.
Everything here is a pure function over plain objects, so the rules can be tested without a database.
"""

from __future__ import annotations

from datetime import datetime
from statistics import mean

SAMPLE_WARN_HOURS = 24
SAMPLE_CRITICAL_HOURS = 48
PAYABLE_WARN_DAYS = 30
PAYABLE_CRITICAL_DAYS = 60
# Same limits as TransportBox.update_alert_status.
TEMP_MIN_C = 2.0
TEMP_MAX_C = 8.0
LOW_BATTERY_PERCENT = 20

STAGE_LABELS = {
    "collected": "đã lấy mẫu",
    "transport": "đang vận chuyển",
    "received": "đã nhận tại lab",
    "sorting": "đang phân loại",
    "laboratory": "đang xét nghiệm",
}


def _severity_rank(alert: dict) -> int:
    return 0 if alert["severity"] == "critical" else 1


def sample_delays(items, now: datetime, warn_hours: float = SAMPLE_WARN_HOURS, critical_hours: float = SAMPLE_CRITICAL_HOURS) -> list[dict]:
    """Samples that have not completed long after collection. Oldest first within each severity."""
    out = []
    for item in items:
        stage = (getattr(item, "stage", "") or "").lower()
        if stage == "completed":
            continue
        start = getattr(item, "collected_at", None) or getattr(item, "created_at", None)
        if start is None:
            continue
        hours = (now - start).total_seconds() / 3600
        if hours < warn_hours:
            continue
        label = STAGE_LABELS.get(stage, stage or "chưa rõ")
        out.append(
            {
                "type": "sample_delay",
                "severity": "critical" if hours >= critical_hours else "warning",
                "order_code": getattr(item, "order_code", None),
                "sample_code": getattr(item, "sample_code", None),
                "stage": stage,
                "hours": round(hours, 1),
                "message": f"Mẫu của đơn {getattr(item, 'order_code', '?')} đã {hours:.0f} giờ kể từ lúc lấy mà chưa xong (đang ở bước: {label}).",
            }
        )
    out.sort(key=lambda a: (_severity_rank(a), -a["hours"]))
    return out


def _first_unpaid(statements, paid: float):
    """Pay the oldest statements first; return (statement date, unpaid amount) of the first one still open."""
    remaining = float(paid or 0)
    for created_at, amount in sorted(statements, key=lambda s: s[0]):
        if remaining >= amount - 0.005:
            remaining -= amount
            continue
        return created_at, amount - remaining
    return None


def overdue_payables(labs, now: datetime, warn_days: int = PAYABLE_WARN_DAYS, critical_days: int = PAYABLE_CRITICAL_DAYS) -> list[dict]:
    """Labs we still owe money to, where the oldest unpaid statement is past the warning age.

    labs: iterable of {"name": str, "statements": [(created_at, amount)], "paid": float}.
    Payments are not tied to one statement, so they are applied to the oldest statements first.
    """
    out = []
    for lab in labs:
        statements = [(d, float(a or 0)) for d, a in lab.get("statements", []) if d is not None]
        first = _first_unpaid(statements, lab.get("paid", 0))
        if first is None:
            continue
        opened_at, _ = first
        age_days = (now - opened_at).days
        if age_days < warn_days:
            continue
        outstanding = sum(a for _, a in statements) - float(lab.get("paid", 0) or 0)
        out.append(
            {
                "type": "lab_payable_overdue",
                "severity": "critical" if age_days >= critical_days else "warning",
                "lab": lab.get("name"),
                "outstanding": round(outstanding, 2),
                "age_days": age_days,
                "message": f"Còn nợ lab {lab.get('name')} {outstanding:,.0f} đ; bảng kê cũ nhất chưa thanh toán đã {age_days} ngày.",
            }
        )
    out.sort(key=lambda a: (_severity_rank(a), -a["age_days"]))
    return out


def cold_chain_issues(boxes) -> list[dict]:
    """Transport boxes outside the 2-8 °C range, or running low on battery."""
    out = []
    for box in boxes:
        code = getattr(box, "box_code", None)
        temp = getattr(box, "temperature", None)
        battery = getattr(box, "battery_level", None)
        if temp is not None and (temp > TEMP_MAX_C or temp < TEMP_MIN_C):
            out.append(
                {
                    "type": "cold_chain",
                    "severity": "critical",
                    "box_code": code,
                    "temperature": temp,
                    "message": f"Thùng {code} đang {temp:g} °C, ngoài khoảng {TEMP_MIN_C:g}-{TEMP_MAX_C:g} °C.",
                }
            )
        if battery is not None and battery < LOW_BATTERY_PERCENT:
            out.append(
                {
                    "type": "cold_chain",
                    "severity": "warning",
                    "box_code": code,
                    "battery_level": battery,
                    "message": f"Thùng {code} sắp hết pin ({battery}%).",
                }
            )
    out.sort(key=_severity_rank)
    return out


def order_forecast(daily_counts, window: int = 7) -> dict:
    """Very simple volume estimate: mean of the last `window` full days, with a trend against the week before.

    daily_counts: orders per day, oldest first, ending with yesterday.
    """
    counts = [int(c) for c in daily_counts]
    if len(counts) < 3:
        return {"enough_data": False, "days_used": len(counts), "note": "Chưa đủ dữ liệu (cần ít nhất 3 ngày)."}
    recent = counts[-window:]
    expected = mean(recent)
    previous = counts[-2 * window : -window]
    trend = "flat"
    if len(previous) >= 3:
        base = mean(previous)
        if base > 0:
            change = (expected - base) / base
            if change > 0.2:
                trend = "up"
            elif change < -0.2:
                trend = "down"
        elif expected > 0:
            trend = "up"
    return {
        "enough_data": True,
        "days_used": len(recent),
        "expected_per_day": round(expected, 1),
        "trend": trend,
        "note": f"Ước tính đơn giản bằng trung bình {len(recent)} ngày gần nhất, chỉ để tham khảo.",
    }
