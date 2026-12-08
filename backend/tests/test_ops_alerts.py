import os
import sys
import unittest
import uuid
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from flask_jwt_extended import create_access_token

from app import create_app
from app.core.passwords import hash_password
from app.extensions.db import db
from app.models.biz_order import BizOrder, BizSampleQueueItem
from app.models.lab_payables import LabPayableStatement
from app.models.transport_box import TransportBox
from app.models.user import User
from app.services import ops_alerts

NOW = datetime(2026, 12, 8, 12, 0, 0)


def _sample(code, stage, hours_ago):
    return SimpleNamespace(order_code=code, sample_code=f"S-{code}", stage=stage, collected_at=NOW - timedelta(hours=hours_ago), created_at=None)


class OpsAlertRulesTestCase(unittest.TestCase):
    def test_sample_delay_thresholds_and_completed_skipped(self):
        items = [
            _sample("A", "transport", 10),
            _sample("B", "transport", 30),
            _sample("C", "laboratory", 60),
            _sample("D", "completed", 100),
        ]
        out = ops_alerts.sample_delays(items, NOW)
        self.assertEqual([a["order_code"] for a in out], ["C", "B"])
        self.assertEqual([a["severity"] for a in out], ["critical", "warning"])

    def test_payables_are_applied_to_oldest_statements_first(self):
        labs = [
            {
                "name": "Lab X",
                "statements": [(NOW - timedelta(days=70), 1000), (NOW - timedelta(days=10), 500)],
                "paid": 1000,
            },
            {"name": "Lab Y", "statements": [(NOW - timedelta(days=45), 800)], "paid": 0},
            {"name": "Lab Z", "statements": [(NOW - timedelta(days=90), 800)], "paid": 800},
        ]
        out = ops_alerts.overdue_payables(labs, NOW)
        # Lab X: the 70-day-old statement is paid, the 10-day-old one is not yet overdue.
        # Lab Z is fully paid. Only Lab Y is overdue.
        self.assertEqual([a["lab"] for a in out], ["Lab Y"])
        self.assertEqual(out[0]["severity"], "warning")
        self.assertEqual(out[0]["outstanding"], 800)

    def test_old_unpaid_statement_is_critical(self):
        labs = [{"name": "Lab X", "statements": [(NOW - timedelta(days=70), 1000)], "paid": 300}]
        out = ops_alerts.overdue_payables(labs, NOW)
        self.assertEqual(out[0]["severity"], "critical")
        self.assertEqual(out[0]["outstanding"], 700)

    def test_cold_chain_temperature_and_battery(self):
        boxes = [
            SimpleNamespace(box_code="OK", temperature=4.0, battery_level=90),
            SimpleNamespace(box_code="HOT", temperature=12.5, battery_level=90),
            SimpleNamespace(box_code="COLD", temperature=0.5, battery_level=90),
            SimpleNamespace(box_code="LOW", temperature=4.0, battery_level=10),
        ]
        out = ops_alerts.cold_chain_issues(boxes)
        self.assertEqual([(a["box_code"], a["severity"]) for a in out], [("HOT", "critical"), ("COLD", "critical"), ("LOW", "warning")])

    def test_forecast_needs_data_and_reports_trend(self):
        self.assertFalse(ops_alerts.order_forecast([1, 2])["enough_data"])
        up = ops_alerts.order_forecast([2] * 7 + [4] * 7)
        self.assertEqual((up["expected_per_day"], up["trend"]), (4, "up"))
        down = ops_alerts.order_forecast([10] * 7 + [4] * 7)
        self.assertEqual(down["trend"], "down")
        flat = ops_alerts.order_forecast([5] * 14)
        self.assertEqual(flat["trend"], "flat")


def _headers(role):
    user = User(
        email=f"oa-{role.lower()}-{uuid.uuid4().hex[:8]}@test.local",
        role=role,
        password_hash=hash_password("Password123!"),
        is_active=True,
    )
    db.session.add(user)
    db.session.commit()
    token = create_access_token(identity=user.id, additional_claims={"role": user.role, "email": user.email})
    return {"Authorization": f"Bearer {token}"}


class OpsAlertsApiTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()
        self.ctx = self.app.app_context()
        self.ctx.push()
        db.create_all()
        now = datetime.utcnow()
        order = BizOrder(order_code="ORD-LATE", patient_code="P-1", patient_name="Test", status="paid", total_amount=1, created_at=now)
        db.session.add(order)
        db.session.flush()
        db.session.add(
            BizSampleQueueItem(order_id=order.id, order_code="ORD-LATE", stage="transport", collected_at=now - timedelta(hours=30))
        )
        db.session.add(TransportBox(box_code="BOX-HOT", temperature=11.0, battery_level=80))
        db.session.add(
            LabPayableStatement(
                organization_id="lab-1",
                statement_no="ST-1",
                period_start="2026-10-01",
                period_end="2026-10-31",
                total_amount=500000,
                status="open",
                created_at=now - timedelta(days=40),
            )
        )
        db.session.commit()
        self.admin = _headers("SUPER_ADMIN")

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.ctx.pop()

    def test_staff_sees_all_three_kinds_of_warning(self):
        res = self.client.get("/api/v1/ops-board/alerts", headers=self.admin)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        kinds = {a["type"] for a in data["alerts"]}
        self.assertEqual(kinds, {"sample_delay", "cold_chain", "lab_payable_overdue"})
        self.assertEqual(data["alerts"][0]["severity"], "critical")
        self.assertEqual(data["summary"]["critical"], 1)
        self.assertIn("forecast", data)

    def test_anonymous_is_refused(self):
        self.assertIn(self.client.get("/api/v1/ops-board/alerts").status_code, (401, 403))

    def test_non_staff_role_is_refused(self):
        headers = _headers("PATIENT")
        self.assertIn(self.client.get("/api/v1/ops-board/alerts", headers=headers).status_code, (401, 403))


if __name__ == "__main__":
    unittest.main()
