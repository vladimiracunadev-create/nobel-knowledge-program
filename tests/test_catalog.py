import json
import unittest
from pathlib import Path
from unittest.mock import patch
from nobel_program.api import fetch_all
from nobel_program.catalog import normalize, coverage

class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payload = json.loads((Path(__file__).parent / "fixtures/api_sample.json").read_text(encoding="utf-8"))

    def test_shared_prize_not_double_counted(self):
        cat = normalize(self.payload["nobelPrizes"], self.payload["laureates"], "2026-10-13T00:00:00Z")
        self.assertEqual(len(cat["premios"]), 4)
        peace = next(p for p in cat["premios"] if p["id"] == "2014-pea")
        self.assertEqual(len(peace["asignaciones"]), 2)

    def test_no_economics_before_1969(self):
        rows = coverage({"premios": []}, 1970)
        self.assertFalse(any(x["categoria"] == "eco" and x["anio"] < 1969 for x in rows))
        self.assertTrue(any(x["id"] == "1969-eco" for x in rows))

    def test_absent_not_equivalent_to_not_awarded(self):
        rows = coverage({"premios": []}, 1901)
        self.assertEqual(len(rows), 5)
        self.assertTrue(all(x["estado"] == "sin_registro_verificado" for x in rows))

    def test_pagination(self):
        def fake(_, limit, offset):
            return {"nobelPrizes": [{"awardYear": "1901"},{"awardYear": "1902"}][offset:offset+limit]}
        with patch("nobel_program.api.get_page", side_effect=fake):
            self.assertEqual(len(fetch_all("nobelPrizes", limit=1)), 2)

    def test_unknown_category_fails(self):
        with self.assertRaises(ValueError):
            normalize([{"awardYear": "2026", "category": {"en": "Astronomy"}}], [])

if __name__ == "__main__":
    unittest.main()
