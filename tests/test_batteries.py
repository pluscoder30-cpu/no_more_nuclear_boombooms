"""Tests for the corporate test batteries (src/batteries.py).

The registry must cover exactly the census's convertible set — a
battery can never silently drift from the checklist — and every test
record must carry the full naming schema.

Run:  python3 -m unittest discover -s tests -v   (from the project root)
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "src"))

import batteries as B


class TestRegistry(unittest.TestCase):
    def test_registry_matches_census(self):
        convertible, doc_only = B.parse_census()
        self.assertEqual(set(B.REGISTRY), set(convertible),
                         f"missing: "
                         f"{sorted(set(convertible) - set(B.REGISTRY))}, "
                         f"extra: "
                         f"{sorted(set(B.REGISTRY) - set(convertible))}")
        self.assertEqual(len(B.REGISTRY), 92)
        self.assertEqual(len(doc_only), 43)


class TestRecords(unittest.TestCase):
    def test_record_schema(self):
        ctx = B.Ctx(1, "SF-1", "title", "P1, P15")
        ctx.add("a test", "a case", "a setting", "expected", "actual",
                True)
        (r,) = ctx.records
        for field in ("battery", "census_no", "standard", "title",
                      "test_id", "test", "properties", "case", "setting",
                      "expected", "actual", "result", "category",
                      "detail"):
            self.assertIn(field, r)
        self.assertEqual(r["test_id"], "B01-T001")
        self.assertEqual(r["result"], "PASS")

    def test_smoke_battery(self):
        convertible, _ = B.parse_census()
        number, title, props = convertible[22]  # SSG-39: fast
        ctx = B.Ctx(22, number, title, props)
        B.b_ssg39(ctx)
        self.assertGreaterEqual(len(ctx.records), 4)
        for r in ctx.records:
            self.assertIn(r["result"], ("PASS", "FAIL"))


if __name__ == "__main__":
    unittest.main()
