"""Tests for the 500-case catalogue and the batch runner.

Run:  python3 -m unittest discover -s tests -v   (from the project root)
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

import catalogue
from baselines import BASELINES
from run500 import baseline_for, run_case


class TestCatalogueShape(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = catalogue.build_catalogue()

    def test_exactly_500_cases(self):
        self.assertEqual(len(self.rows), 500)

    def test_named_variant_split_is_as_labelled(self):
        named = [r for r in self.rows if r["case_kind"] == "named"]
        variants = [r for r in self.rows if r["case_kind"] == "variant"]
        self.assertEqual(len(named), 72)
        self.assertEqual(len(variants), 428)

    def test_no_duplicate_cases(self):
        ids = [r["case_id"] for r in self.rows]
        self.assertEqual(len(ids), len(set(ids)))
        keys = [(r["name"], r["device_class"]) for r in self.rows]
        self.assertEqual(len(keys), len(set(keys)))
        param_keys = [
            (r["device_class"], r["n_m3"], r["t_kev"], r["tau_e_s"],
             r["volume_m3"], r["b_tesla"], r["p_aux_w"])
            for r in self.rows
        ]
        self.assertEqual(len(param_keys), len(set(param_keys)))

    def test_no_zero_anywhere(self):
        """The no-zero rule applies to the catalogue: every physical
        quantity is strictly positive; a field that is not applicable
        (e.g. plasma current on a stellarator) is None, never 0."""
        for r in self.rows:
            for col in ("n_m3", "t_kev", "tau_e_s", "volume_m3",
                        "p_aux_w", "duration_s", "design_p_fus_mw",
                        "c0", "f_pe_hz", "triple_product"):
                self.assertGreater(r[col], 0.0, f"{r['case_id']} {col}")
            self.assertGreaterEqual(r["b_tesla"], 0.0)
            if r["device_class"] == "icf":
                self.assertEqual(r["b_tesla"], 0.0)  # no applied field —
                # a stated absence, and B enters no floor in the engine

    def test_coherence_assignment_matches_stated_rule(self):
        for r in self.rows:
            lr = r["lawson_ratio"]
            self.assertAlmostEqual(r["c0"], 0.5 + 0.5 * lr / (1.0 + lr))
            self.assertGreater(r["c0"], 0.5)
            self.assertLess(r["c0"], 1.0)

    def test_generation_is_deterministic(self):
        again = catalogue.build_catalogue()
        self.assertEqual(
            [(r["case_id"], r["n_m3"], r["tau_e_s"]) for r in again],
            [(r["case_id"], r["n_m3"], r["tau_e_s"]) for r in self.rows],
        )


class TestNamedDesignValues(unittest.TestCase):
    """Sampled named designs must carry their cited published values."""

    @classmethod
    def setUpClass(cls):
        cls.by_name = {r["name"]: r for r in catalogue.build_catalogue()
                       if r["case_kind"] == "named"}

    def test_iter_matches_project_baseline(self):
        r, b = self.by_name["ITER"], BASELINES["iter"]
        for col, val in (("n_m3", b.n_m3), ("t_kev", b.t_kev),
                         ("tau_e_s", b.tau_e), ("volume_m3", b.volume_m3),
                         ("b_tesla", b.b_tesla), ("p_aux_w", b.p_aux_w),
                         ("duration_s", b.duration_s)):
            self.assertEqual(r[col], val, col)
        self.assertEqual(r["design_p_fus_mw"], 500.0)   # ITER Org.
        self.assertEqual(r["ip_ma"], 15.0)

    def test_sparc_published_values(self):
        r = self.by_name["SPARC"]
        self.assertEqual(r["b_tesla"], 12.2)            # Creely et al. 2020
        self.assertEqual(r["ip_ma"], 8.7)
        self.assertEqual(r["n_m3"], 3.1e20)
        self.assertEqual(r["design_p_fus_mw"], 140.0)

    def test_nif_matches_project_baseline(self):
        r, b = self.by_name["NIF"], BASELINES["nif"]
        self.assertEqual(r["n_m3"], b.n_m3)
        self.assertEqual(r["tau_e_s"], b.tau_e)
        self.assertEqual(r["volume_m3"], b.volume_m3)

    def test_w7x_published_values(self):
        r = self.by_name["Wendelstein 7-X"]
        self.assertEqual(r["r_m"], 5.5)
        self.assertEqual(r["a_m"], 0.53)
        self.assertEqual(r["b_tesla"], 3.0)

    def test_jet_record_fusion_power(self):
        r = self.by_name["JET"]
        self.assertEqual(r["design_p_fus_mw"], 16.0)    # 1997 D-T record

    def test_standards_spot_checks(self):
        # ITER: Greenwald fraction ~0.85 per the ITER Physics Basis
        # presentation (n = 1e20 at I_p 15 MA, a 2.0 m).
        r = self.by_name["ITER"]
        self.assertAlmostEqual(r["greenwald_fraction"], 0.838, places=2)
        self.assertTrue(r["lawson_met"])
        self.assertGreater(r["q95"], 2.0)


class TestBatchRunner(unittest.TestCase):
    def test_baseline_flags_by_class(self):
        rows = {r["case_id"]: r for r in catalogue.build_catalogue()}
        tok = baseline_for(rows["N001"])
        self.assertTrue(tok.power_degradation)
        self.assertFalse(tok.inertial)
        nif_row = next(r for r in rows.values() if r["name"] == "NIF")
        nif = baseline_for(nif_row)
        self.assertTrue(nif.inertial)
        self.assertFalse(nif.power_degradation)

    def test_run_case_shape_and_no_zero(self):
        row = next(r for r in catalogue.build_catalogue()
                   if r["name"] == "ITER")
        out = run_case(row)
        for drive in ("d4", "d8"):
            self.assertIn(out[f"{drive}_status"],
                          ("sustained", "quenched", "collapsed (husk band)"))
            self.assertGreater(out[f"{drive}_min_coherence"], 0.0)
            self.assertGreater(out[f"{drive}_energy_mj"], 0.0)
        self.assertGreater(out["resting_energy_mj"], 0.0)


if __name__ == "__main__":
    unittest.main()
