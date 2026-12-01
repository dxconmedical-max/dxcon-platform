import os
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from app import create_app
from app.core.rate_limit import rate_limiter
from app.extensions.db import db
from app.models.test_catalog import TestCatalog
from app.services import test_finder


class TestFinderRulesTestCase(unittest.TestCase):
    def test_normalize_removes_diacritics_and_d_bar(self):
        self.assertEqual(test_finder.normalize("Đường huyết  TIỂU ĐƯỜNG"), "duong huyet tieu duong")

    def test_matches_with_and_without_accents(self):
        for q in ("tiểu đường", "tieu duong", "Kiểm tra TIỂU ĐƯỜNG"):
            ids = [t["id"] for t in test_finder.match_topics(q)]
            self.assertIn("diabetes", ids, q)

    def test_short_keyword_matches_whole_word_only(self):
        self.assertIn("liver", [t["id"] for t in test_finder.match_topics("kiểm tra gan")])
        self.assertNotIn("liver", [t["id"] for t in test_finder.match_topics("ngan hang")])

    def test_unknown_query_returns_no_topics(self):
        self.assertEqual(test_finder.match_topics("zzzz qqqq"), [])

    def test_catalog_lookup_uses_normalised_names(self):
        rows = [
            SimpleNamespace(code="GLU", name="Đường huyết lúc đói", category="Sinh hóa", sample_type="Huyết thanh"),
            SimpleNamespace(code="TSH", name="TSH", category="Nội tiết", sample_type="Huyết thanh"),
        ]
        out = test_finder.search("tiểu đường", rows)
        names = [t["name"] for t in out["topics"][0]["catalog_tests"]]
        self.assertEqual(names, ["Đường huyết lúc đói"])
        self.assertIn("không thay thế", out["disclaimer"])
        self.assertIn("bác sĩ tư vấn trực tiếp", out["disclaimer"])
        self.assertIn("BHYT", out["bhyt_note"])
        self.assertTrue(out["topics"][0]["source"]["url"].startswith("https://"))
        self.assertNotIn("price", out["topics"][0]["catalog_tests"][0])


    def test_one_family_cannot_crowd_out_other_tests(self):
        rows = [
            SimpleNamespace(code=f"GLU{i}", name=f"Glucose sau ăn {i} giờ", category="a", sample_type="b")
            for i in range(1, 9)
        ]
        rows.append(SimpleNamespace(code="GLU", name="Glucose", category="a", sample_type="b"))
        rows.append(SimpleNamespace(code="A1C", name="HbA1c", category="a", sample_type="b"))
        names = [t["name"] for t in test_finder.search("tiểu đường", rows)["topics"][0]["catalog_tests"]]
        self.assertIn("HbA1c", names)
        self.assertIn("Glucose", names)
        self.assertLessEqual(len(names), 6)
        self.assertEqual(len(names), len(set(names)))


class TestFinderApiTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()
        self.ctx = self.app.app_context()
        self.ctx.push()
        db.create_all()
        rate_limiter.reset()
        db.session.add(TestCatalog(code="HBA1C", name="HbA1c", category="Sinh hóa", sample_type="Máu toàn phần", price=100))
        db.session.commit()

    def tearDown(self):
        rate_limiter.reset()
        db.session.remove()
        db.drop_all()
        self.ctx.pop()

    def test_public_search_returns_topics_without_price(self):
        r = self.client.get("/api/v1/public/test-finder?q=tiểu đường")
        self.assertEqual(r.status_code, 200)
        data = r.get_json()["data"]
        self.assertEqual(data["topics"][0]["id"], "diabetes")
        self.assertEqual(data["topics"][0]["catalog_tests"][0]["code"], "HBA1C")
        self.assertNotIn("price", data["topics"][0]["catalog_tests"][0])

    def test_too_short_query_rejected(self):
        self.assertEqual(self.client.get("/api/v1/public/test-finder?q=a").status_code, 400)

    def test_rate_limited_per_ip(self):
        for _ in range(30):
            self.assertEqual(self.client.get("/api/v1/public/test-finder?q=gan").status_code, 200)
        self.assertEqual(self.client.get("/api/v1/public/test-finder?q=gan").status_code, 429)


if __name__ == "__main__":
    unittest.main()
