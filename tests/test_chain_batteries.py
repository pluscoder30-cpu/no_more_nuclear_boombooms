"""Unit tests for the chain batteries — a fast subset of
src/chain_batteries.py (the spectral carrier battery, the mode-phase
battery, and the ladder battery), so the suite covers the chain
verification without running the full battery runner.

The full run (including the 60-run continuity sweep and the daemon
subprocess tests) is src/run_chain_batteries.py; its results are in
results/REPORT-chain-batteries.md.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "src"))

import chain_batteries as CH


def _run(func, *args):
    rec = CH.Rec()
    func(rec, *args)
    return rec.records


class TestChainBatteries(unittest.TestCase):
    def assert_all_pass(self, records):
        fails = [r for r in records if r["result"] != "PASS"]
        self.assertEqual(fails, [],
                         f"chain battery failures: "
                         f"{[(r['test_id'], r['actual']) for r in fails]}")

    def test_ch1_carrier_spectrum(self):
        records = _run(CH.battery_ch1)
        self.assertEqual(len(records), 4)
        self.assert_all_pass(records)

    def test_ch2_carrier_magnitude(self):
        records = _run(CH.battery_ch2)
        self.assertEqual(len(records), 4)
        self.assert_all_pass(records)

    def test_ch3_mode_phase_and_walk(self):
        records = _run(CH.battery_ch3)
        self.assertEqual(len(records), 12)
        self.assert_all_pass(records)

    def test_ch4_composite_field(self):
        records = _run(CH.battery_ch4)
        self.assertEqual(len(records), 5)
        self.assert_all_pass(records)

    def test_ch6_ladder(self):
        records = _run(CH.battery_ch6)
        self.assertEqual(len(records), 29)
        self.assert_all_pass(records)


if __name__ == "__main__":
    unittest.main()
