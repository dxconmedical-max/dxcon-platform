import os
import sys
import unittest
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from flask_jwt_extended import create_access_token

from app import create_app
from app.core.passwords import hash_password
from app.extensions.db import db
from app.models.user import User
from app.services import result_quick_check as rqc


class QuickCheckRulesTestCase(unittest.TestCase):
    def test_parse_range_forms(self):
        self.assertEqual(rqc.parse_range("4.0-6.0"), (4.0, 6.0))
        self.assertEqual(rqc.parse_range("4,0 – 6,0"), (4.0, 6.0))
        self.assertEqual(rqc.parse_range("<5.7"), (None, 5.7))
        self.assertEqual(rqc.parse_range(">=40"), (40.0, None))
        self.assertEqual(rqc.parse_range("âm tính"), (None, None))
        self.assertEqual(rqc.parse_range("6-4"), (None, None))

    def test_status_and_critical(self):
        base = {"test": "K+", "reference": "3.5-5.0", "panic_low": 2.5, "panic_high": 6.5}
        self.assertEqual(rqc.review_item({**base, "value": "4,2"})["status"], "normal")
        self.assertEqual(rqc.review_item({**base, "value": 5.4})["status"], "high")
        self.assertEqual(rqc.review_item({**base, "value": 3.0})["status"], "low")
        self.assertEqual(rqc.review_item({**base, "value": 7.0})["status"], "critical_high")
        self.assertEqual(rqc.review_item({**base, "value": 2.0})["status"], "critical_low")

    def test_non_numeric_and_missing_reference(self):
        text = rqc.review_item({"test": "HBsAg", "value": "Dương tính", "reference": "Âm tính"})
        self.assertEqual(text["status"], "unknown")
        self.assertTrue(text["notes"])
        no_ref = rqc.review_item({"test": "Glucose", "value": 5.5})
        self.assertEqual(no_ref["status"], "unknown")

    def test_delta_against_previous(self):
        jump = rqc.review_item({"test": "Creatinine", "value": 150, "previous": 90, "reference": "60-110"})
        self.assertTrue(jump["delta"]["exceeded"])
        self.assertAlmostEqual(jump["delta"]["change_percent"], 66.7, places=1)
        steady = rqc.review_item({"test": "Creatinine", "value": 95, "previous": 90, "reference": "60-110"})
        self.assertFalse(steady["delta"]["exceeded"])
        from_zero = rqc.review_item({"test": "X", "value": 3, "previous": 0, "reference": "0-5"})
        self.assertTrue(from_zero["delta"]["exceeded"])
        self.assertIsNone(from_zero["delta"]["change_percent"])

    def test_attention_order_puts_critical_first(self):
        out = rqc.review(
            [
                {"test": "A", "value": 5.5, "reference": "3.5-5.0"},
                {"test": "B", "value": 7.0, "reference": "3.5-5.0", "panic_high": 6.5},
                {"test": "C", "value": 4.0, "reference": "3.5-5.0"},
                {"test": "D", "value": 95, "previous": 50, "reference": "60-110"},
            ]
        )
        self.assertEqual(out["attention"], ["B", "A", "D"])
        self.assertEqual(out["counts"]["normal"], 2)
        self.assertIn("bác sĩ", out["disclaimer"])


def _token(role):
    user = User(
        email=f"qc-{role.lower()}-{uuid.uuid4().hex[:8]}@test.local",
        role=role,
        password_hash=hash_password("Password123!"),
        is_active=True,
    )
    db.session.add(user)
    db.session.commit()
    return {"Authorization": "Bearer " + create_access_token(identity=user.id, additional_claims={"role": role, "email": user.email})}


class QuickCheckApiTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()
        self.ctx = self.app.app_context()
        self.ctx.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.ctx.pop()

    def test_doctor_can_check_values(self):
        res = self.client.post(
            "/api/v1/quick-result-check",
            json={"items": [{"test": "K+", "value": "7.0", "reference": "3.5-5.0", "panic_high": 6.5}]},
            headers=_token("DOCTOR"),
        )
        self.assertEqual(res.status_code, 200)
        data = res.get_json()["data"]
        self.assertEqual(data["items"][0]["status"], "critical_high")

    def test_empty_and_oversized_lists_are_rejected(self):
        headers = _token("DOCTOR")
        self.assertEqual(self.client.post("/api/v1/quick-result-check", json={"items": []}, headers=headers).status_code, 400)
        too_many = [{"test": "x", "value": 1}] * (rqc.MAX_ITEMS + 1)
        self.assertEqual(self.client.post("/api/v1/quick-result-check", json={"items": too_many}, headers=headers).status_code, 400)

    def test_anonymous_and_unrelated_roles_refused(self):
        body = {"items": [{"test": "x", "value": 1}]}
        self.assertIn(self.client.post("/api/v1/quick-result-check", json=body).status_code, (401, 403))
        self.assertIn(self.client.post("/api/v1/quick-result-check", json=body, headers=_token("PATIENT")).status_code, (401, 403))


if __name__ == "__main__":
    unittest.main()
