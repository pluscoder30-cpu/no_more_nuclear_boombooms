"""Tests for the flaw-test batteries (src/flaw_tests.py).

Fast subsets only: the full batteries are run by
src/run_flaw_tests.py and recorded in results/flaw-test-results.csv.
These tests pin the record schema, the FT5 corner count, and the
FT4 normalisation (the B04 definition: post-crossing energy over
the RESTING run's total — the regression this file exists to hold,
after the first FT4 pass normalised to the driven run's own total
and had to be recomputed).

Run:  python3 -m unittest discover -s tests -v   (from the project root)
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "src"))

import numpy as np

import flaw_tests as ft
from catalogue import build_catalogue


class TestFlawTests(unittest.TestCase):
    def test_record_schema(self):
        rows = build_catalogue()[:3]
        for r in ft.battery_ft5(rows):
            self.assertEqual(list(r.keys()), ft.COLUMNS)
            self.assertIn(r["result"], ("PASS", "FAIL"))

    def test_ft5_full_standard_case_set(self):
        rows = build_catalogue()
        self.assertEqual(len(ft._full_standard_cases(rows)), 40)
        self.assertEqual(len(ft.battery_ft5(rows)), 160)

    def test_ft4_matches_b04_values(self):
        recs = {(r["case"], r["setting"]): r for r in ft.battery_ft4()}
        self.assertEqual(
            recs[("ITER-class tokamak", "mode 1, drive 8")]["actual"],
            "0.0755")
        self.assertEqual(
            recs[("SPARC-class compact high-field tokamak",
                  "mode 1, drive 8")]["actual"], "0.0164")
        self.assertTrue(all(r["result"] == "FAIL" for r in recs.values()))

    def test_ft3_first_crossing_helper(self):
        arr = np.array([0.9, 0.7, 0.5, 0.4])
        self.assertEqual(ft._first_crossing(arr, 0.5618), 2)
        self.assertIsNone(ft._first_crossing(arr, 0.3))


if __name__ == "__main__":
    unittest.main()
