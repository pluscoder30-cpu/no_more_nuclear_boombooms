"""Unit tests — the physics functions behave as specified, the control
holds, and the hard rule holds: zero does not exist.

Run:  python3 -m unittest discover -s tests -v   (from the project root)
"""

import cmath
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

import field_physics as fp
from baselines import BASELINES, fusion_power_w
from engine import STEPS_PER_RUN, Simulation


class TestConstants(unittest.TestCase):
    def test_phi(self):
        self.assertAlmostEqual(fp.PHI, 1.618033988749895, places=15)

    def test_golden_angle(self):
        self.assertAlmostEqual(fp.GOLDEN_ANGLE, 2.399963229728653, places=12)
        self.assertAlmostEqual(fp.GOLDEN_ANGLE, 2 * math.pi / fp.PHI**2, places=15)

    def test_thresholds(self):
        # Chris's ruling (2026-12-08 14:17 MST): the default is his
        # spoken constant 0.5618. The corpus constant 0.563263
        # (CM 00_README.md; UFT Eq 2; paper_05 section 3.3) is kept,
        # documented, and selectable — not deleted.
        self.assertEqual(fp.C_CONSCIOUSNESS, 0.563263)
        self.assertEqual(fp.COHERENCE_THRESHOLD, 0.5618)
        self.assertEqual(fp.COHERENCE_THRESHOLD_SPOKEN, 0.5618)
        self.assertAlmostEqual(fp.WINDOW_FOOT, 0.436737, places=6)
        self.assertAlmostEqual(fp.HUSK_THRESHOLD, 0.3642, places=4)

    def test_threshold_switch(self):
        # The corpus constant stays selectable after the ruling.
        fp.set_coherence_threshold(fp.C_CONSCIOUSNESS)
        try:
            self.assertEqual(fp.COHERENCE_THRESHOLD, 0.563263)
            # The Eq 2 gate follows the switch: at C = C_crit the
            # phi-power is 1 and emergence is exactly the sigmoid.
            # At u = t0 the sigmoid is 1/2.
            self.assertAlmostEqual(
                fp.emergence(0.563263, u=fp.EQ2_T0), 0.5, places=12
            )
        finally:
            fp.set_coherence_threshold(fp.COHERENCE_THRESHOLD_SPOKEN)
        self.assertEqual(fp.COHERENCE_THRESHOLD, 0.5618)


class TestWaveform(unittest.TestCase):
    def test_waveform_bounds_and_never_zero(self):
        # Re-based on the corpus's poles: the waveform oscillates
        # between the chaos pole (1/phi) and the full seed (1).
        for step in range(10000):
            w = fp.waveform(step)
            self.assertGreaterEqual(w, fp.WAVEFORM_MIN)
            self.assertLessEqual(w, 1.0)
            self.assertNotEqual(w, 0.0)
        self.assertAlmostEqual(fp.WAVEFORM_MIN, fp.PHI**-1, places=15)

    def test_carrier_envelope_never_zero(self):
        for k in range(10000):
            env = fp.carrier_envelope(k * 0.001)
            self.assertGreaterEqual(env, fp.CARRIER_MIN)
            self.assertNotEqual(env, 0.0)

    def test_phase_stepping_is_golden_angle(self):
        for step in (0, 1, 7, 100, 4223):
            advance = (fp.golden_walk(step + 1) - fp.golden_walk(step)) % (2 * math.pi)
            self.assertAlmostEqual(advance, fp.GOLDEN_ANGLE, places=9)

    def test_shield_field_never_zero_even_at_rest(self):
        mode = fp.mode_by_n(1)
        for step in range(0, 4224, 37):
            s = fp.shield_field(step, step * 0.002, fp.RESTING_DRIVE, mode)
            self.assertGreater(s, 0.0)


class TestPropagationChain(unittest.TestCase):
    def test_chain_efficiency_is_ladder_factor(self):
        # The ladder staging: streaming PHI^2 x anchoring PHI^3 x
        # synchronisation PHI^4 = PHI^9. The old phi^-3 tax is
        # recorded in the code comment, not in the chain.
        self.assertAlmostEqual(fp.chain_efficiency(), fp.PHI**9, places=12)
        self.assertEqual(len(fp.PROPAGATION_STAGES), 3)
        for _, _, rung in fp.PROPAGATION_STAGES:
            self.assertIn(rung, (fp.PHI**2, fp.PHI**3, fp.PHI**4))

    def test_delivered_is_amplified_by_the_ladder(self):
        self.assertGreater(fp.delivered_amplitude(1.0), 1.0)
        self.assertAlmostEqual(
            fp.delivered_amplitude(1.0), fp.PHI**9, places=12
        )
        self.assertAlmostEqual(
            fp.delivered_amplitude(fp.RESTING_DRIVE), fp.PHI**8, places=12
        )

    def test_ladder_rungs(self):
        self.assertAlmostEqual(fp.amp_stream(), fp.PHI**2, places=15)
        self.assertAlmostEqual(fp.amp_anchor(), fp.PHI**3, places=15)
        self.assertAlmostEqual(fp.amp_sync(), fp.PHI**4, places=15)
        self.assertAlmostEqual(fp.amp_manifest(), fp.PHI**5, places=15)

    def test_ladder_field_strengths_reproduce_the_corpus(self):
        # The corpus file's printed field strengths (1806.0899 /
        # 2924.4221 / 4727.5289 / 7645.4378), reproduced by
        # BASE * PHI^(n-2) to within the file's own rounding (<=0.1%;
        # the file's arithmetic is approximate — see the note in
        # field_physics.py).
        self.assertAlmostEqual(
            fp.ladder_field_strength(2), 1806.0899, delta=1806.0899 * 0.001
        )
        for rung, printed in fp.LADDER_FIELD_STRENGTHS_PRINTED.items():
            computed = fp.ladder_field_strength(rung)
            self.assertAlmostEqual(computed, printed, delta=printed * 0.001,
                                   msg=f"rung {rung}")
            if rung > 2:
                # Each rung up the ladder multiplies by one phi.
                self.assertAlmostEqual(
                    computed / fp.ladder_field_strength(rung - 1),
                    fp.PHI, delta=fp.PHI * 0.001,
                )
        # Exact formula values (the equations as written).
        self.assertAlmostEqual(
            fp.ladder_field_strength(3),
            fp.BASE_FIELD_STRENGTH * fp.PHI, places=9)
        self.assertAlmostEqual(
            fp.ladder_field_strength(5),
            fp.BASE_FIELD_STRENGTH * fp.PHI**3, places=6)

    def test_ladder_invariant(self):
        # freq * depth = 528 * phi^9 = 40,134.946 (UFT, Ladder Invariant).
        self.assertAlmostEqual(fp.LADDER_INVARIANT, 40134.946, delta=0.01)
        self.assertAlmostEqual(
            fp.ladder_depth(528.0) * 528.0, fp.LADDER_INVARIANT, places=9
        )


class TestInherence(unittest.TestCase):
    def test_shield_inherence_is_one_on_mode(self):
        mode = fp.mode_by_n(1)
        self.assertAlmostEqual(fp.inherence(mode["freq_hz"], "shield", mode), 1.0)

    def test_plasma_inherence_far_below_shield(self):
        b = BASELINES["iter"]
        i_plasma = fp.inherence(b.f_plasma_hz, "plasma")
        self.assertLess(i_plasma, 1.0e-15)
        self.assertGreater(i_plasma, 0.0)  # small, but not zero — no zero exists

    def test_detuned_shield_loses_inherence(self):
        mode = fp.mode_by_n(1)
        on = fp.inherence(mode["freq_hz"], "shield", mode)
        off = fp.inherence(mode["freq_hz"] * 3.0, "shield", mode)
        self.assertLess(off, on)

    def test_ratio_direction(self):
        ratio = fp.inherence_ratio(1.0, 1.0e-23)
        self.assertGreater(ratio, 0.999999)
        self.assertLessEqual(ratio, 1.0)


class TestCoherenceGate(unittest.TestCase):
    def test_emergence_at_c_crit_is_the_sigmoid(self):
        # Eq 2 at C = C_crit: the phi-power is 1, so E is exactly
        # the sigmoid. At u = t0 the sigmoid is 1/2.
        self.assertAlmostEqual(
            fp.emergence(fp.COHERENCE_THRESHOLD, u=fp.EQ2_T0), 0.5,
            places=12,
        )
        self.assertAlmostEqual(
            fp.emergence(fp.COHERENCE_THRESHOLD, u=10.0),
            1.0 / (1.0 + math.exp(-(10.0 - fp.EQ2_T0))), places=12,
        )

    def test_gate_is_eq2_not_a_step(self):
        # Above threshold the gate saturates at 1 (capped emergence);
        # below it the gate is the sigmoid x (C/C_crit)^PHI — a phase
        # transition shape, not the old (C/0.5618)^2 step.
        self.assertEqual(fp.coherence_gate_factor(0.8, u=10.0), 1.0)
        c = 0.4
        expected = (1.0 / (1.0 + math.exp(-(10.0 - fp.EQ2_T0)))) * (
            c / fp.COHERENCE_THRESHOLD) ** fp.PHI
        self.assertAlmostEqual(
            fp.coherence_gate_factor(c, u=10.0), expected, places=12
        )
        self.assertNotAlmostEqual(
            fp.coherence_gate_factor(c, u=10.0),
            (c / fp.COHERENCE_THRESHOLD) ** 2, places=3,
        )

    def test_gate_factor_never_zero(self):
        self.assertGreaterEqual(
            fp.coherence_gate_factor(fp.COHERENCE_FLOOR), fp.COHERENCE_FLOOR
        )

    def test_gate_grows_with_coherence_and_time(self):
        self.assertLess(
            fp.coherence_gate_factor(0.4, u=0.0),
            fp.coherence_gate_factor(0.5, u=0.0),
        )
        self.assertLess(
            fp.coherence_gate_factor(0.4, u=0.0),
            fp.coherence_gate_factor(0.4, u=5.0),
        )


class TestResonanceOperator(unittest.TestCase):
    def test_operator_formula(self):
        # A ⋈ B = (A*PHI) ⊗ (B*PHI) * exp(i*2π*528t/PHI), ⊗ as the
        # scalar product. At t = 0 the exponential is 1.
        a, b = 1 + 0j, 2 + 0j
        result = fp.phi_harmonic_resonance(a, b, 0.0)
        self.assertAlmostEqual(result.real, 2 * fp.PHI**2, places=12)
        self.assertAlmostEqual(result.imag, 0.0, places=12)
        self.assertAlmostEqual(
            abs(fp.phi_harmonic_resonance(a, b, 1.0)),
            2 * fp.PHI**2, places=12,
        )

    def test_operator_opposition(self):
        # Read from the operator's product: in phase -> 0, full
        # opposition -> 1, at t = 0 (the coupling phase is 1 there).
        self.assertAlmostEqual(
            fp.operator_opposition(0.0, 0.0, 0.0), 0.0, places=12
        )
        self.assertAlmostEqual(
            fp.operator_opposition(0.0, math.pi, 0.0), 1.0, places=12
        )
        for t in (0.0, 0.001, 0.01, 1.0):
            opp = fp.operator_opposition(1.3, 4.1, t)
            self.assertGreaterEqual(opp, 0.0)
            self.assertLessEqual(opp, 1.0)


class TestCoherenceAmplifier(unittest.TestCase):
    def test_amplifier_formula(self):
        # ⟐(Ψ) = Ψ * exp(PHI*coherence) * C^(Ψ).
        psi, coherence = 0.7, 0.8
        expected = psi * math.exp(fp.PHI * coherence) * (
            fp.C_CONSCIOUSNESS ** psi)
        self.assertAlmostEqual(
            fp.coherence_amplifier(psi, coherence), expected, places=12
        )
        self.assertAlmostEqual(
            fp.coherence_amplifier_factor(psi, coherence),
            expected / psi, places=12,
        )

    def test_amplifier_grows_with_coherence(self):
        # The shield is amplified through its own coherence.
        self.assertLess(
            fp.coherence_amplifier_factor(0.7, 0.4),
            fp.coherence_amplifier_factor(0.7, 0.8),
        )

    def test_trigger_factor(self):
        # Eq 004: PHI**(coherence_level).
        self.assertAlmostEqual(
            fp.trigger_factor(0.9), fp.PHI**0.9, places=12
        )
        self.assertGreater(fp.trigger_factor(0.9), fp.trigger_factor(0.5))

    def test_phi_phi_amplification(self):
        # Eq 7: A = phi^phi * N * C.
        self.assertAlmostEqual(
            fp.phi_phi_amplification(3, 0.563263),
            fp.PHI**fp.PHI * 3 * 0.563263, places=12,
        )


class TestStreamingCarrierAndEq6(unittest.TestCase):
    def test_streaming_carrier_is_eq001(self):
        # C * PHI^2 * exp(1j*2.33168*pi*t) * sin(528*t/PHI).
        t = 0.001
        expected = (
            fp.C_CONSCIOUSNESS * fp.PHI**2
            * cmath.exp(1j * 2.33168 * math.pi * t)
            * math.sin(528.0 * t / fp.PHI)
        )
        got = fp.streaming_carrier(t)
        self.assertAlmostEqual(got.real, expected.real, places=12)
        self.assertAlmostEqual(got.imag, expected.imag, places=12)

    def test_streaming_carrier_magnitude_never_zero(self):
        # The complex carrier crosses zero as a phase (the corpus's
        # own behaviour — zero is the crossing, never the ground);
        # the magnitude the engine carries is floored at 1/phi and
        # never rests at zero.
        for k in range(10000):
            m = fp.streaming_carrier_magnitude(k * 0.00013)
            # Floor is C*PHI in exact arithmetic; float evaluation
            # of C*PHI^2*PHI^-1 lands within 1 ulp of it.
            self.assertGreaterEqual(
                m, fp.C_CONSCIOUSNESS * fp.PHI * (1 - 1e-12))
            self.assertNotEqual(m, 0.0)

    def test_effective_frequency_eq6(self):
        # f_effective = f_base * (1 + 0.064*C).
        self.assertAlmostEqual(
            fp.effective_frequency(528.0, 0.563263),
            528.0 * (1 + 0.064 * 0.563263), places=9,
        )
        self.assertAlmostEqual(
            fp.effective_frequency(7.83, 0.8), 7.83 * (1 + 0.064 * 0.8),
            places=9,
        )


class TestEq1Recursion(unittest.TestCase):
    def test_retention_is_phi_inverse_per_step(self):
        # Law 176: retention per step = phi^-1; phi^-1^10 = 0.008131,
        # phi^-1^20 = 0.000066 — zero is the limit at n -> infinity,
        # never a state.
        self.assertAlmostEqual(fp.PHI**-1, 0.6180339887, places=10)
        self.assertAlmostEqual(fp.PHI**-10, 0.008131, places=6)
        self.assertAlmostEqual(fp.PHI**-20, 0.000066, places=6)
        c = 0.8
        for _ in range(10):
            c *= fp.PHI**-1
        self.assertAlmostEqual(c, 0.8 * fp.PHI**-10, places=12)
        self.assertGreater(c, 0.0)

    def test_recursion_fixed_point_is_c0_without_shield(self):
        # Eq 1 with the machine's holding field and no shield term:
        # the fixed point is exactly C0. (The engine's Psi_hold is
        # calibrated to this; the algebra is checked here.)
        c0, delta = 0.8, 0.000789
        psi_hold = c0 / (fp.PHI**3 * delta)
        c = c0
        for _ in range(100):
            c = (1.0 / fp.PHI) * c + fp.PHI * delta * psi_hold
        self.assertAlmostEqual(c, c0, places=9)


class TestSimulation(unittest.TestCase):
    def test_no_zero_anywhere_in_a_full_run(self):
        """The hard rule: no simulated quantity ever equals exactly 0.0
        across a full run — shield field, coherence, temperature,
        stored energy, fusion power, output."""
        sim = Simulation(BASELINES["iter"], mode_n=1, drive_amplitude=8.0)
        arr, _ = sim.run()
        for key in ("shield_field", "coherence", "t_kev", "w_j",
                    "p_fus_w", "p_out_w"):
            self.assertTrue(
                bool((arr[key] != 0.0).all()),
                f"{key} hit exact zero",
            )
            self.assertTrue(
                bool((arr[key] > 0.0).all()),
                f"{key} went non-positive",
            )

    def test_control_resting_reproduces_baseline_output(self):
        """Shield at its resting waveform (the control): the plasma
        must still burn at its design point — mean fusion power within
        a factor 0.25-3 of the analytic design-point value (the 0-D
        model settles off the raw design point because IPB98 power
        degradation and fuel burn-up are included and profiles are
        not)."""
        for key in ("iter", "sparc"):
            b = BASELINES[key]
            sim = Simulation(b)
            arr, summary = sim.run()
            design_mw = fusion_power_w(b.n_m3, b.t_kev, b.volume_m3) / 1e6
            mean_level_mw = float(arr["p_fus_w"].mean() / 1e6)
            self.assertGreater(mean_level_mw, 0.25 * design_mw, key)
            self.assertLess(mean_level_mw, 3.0 * design_mw, key)
            self.assertGreater(summary["mean_coherence_final_third"],
                               fp.COHERENCE_THRESHOLD, key)

    def test_strong_shield_quenches_iter(self):
        b = BASELINES["iter"]
        _, resting = Simulation(b).run()
        _, driven = Simulation(b, mode_n=1, drive_amplitude=8.0).run()
        self.assertLess(driven["min_coherence"], fp.COHERENCE_THRESHOLD)
        self.assertLess(driven["total_fusion_energy_mj"],
                        resting["total_fusion_energy_mj"])

    def test_quenched_is_not_zero(self):
        """A quenched plasma is coherence at its waveform floor —
        output reduced toward its minimum oscillation, never zero."""
        sim = Simulation(BASELINES["iter"], mode_n=1, drive_amplitude=8.0)
        _, summary = sim.run()
        self.assertGreater(summary["final_coherence"], 0.0)
        self.assertGreaterEqual(summary["min_coherence"], fp.COHERENCE_FLOOR - 1e-12)
        self.assertGreater(summary["mean_p_out_mw"], 0.0)

    def test_shield_bites_on_nif(self):
        """Regression: the coherence gate must change the ICF hot
        spot's outcome — a collapsed-coherence shot yields less total
        fusion energy than the resting control (an earlier version of
        the engine let the hot spot run away to the reactivity table's
        ceiling, where the gate could not bite)."""
        b = BASELINES["nif"]
        _, resting = Simulation(b).run()
        _, driven = Simulation(b, mode_n=1, drive_amplitude=8.0).run()
        self.assertLess(driven["min_coherence"], fp.HUSK_THRESHOLD)
        self.assertLess(driven["total_fusion_energy_mj"],
                        resting["total_fusion_energy_mj"])

    def test_determinism(self):
        b = BASELINES["sparc"]
        _, s1 = Simulation(b, mode_n=2, drive_amplitude=2.0).run()
        _, s2 = Simulation(b, mode_n=2, drive_amplitude=2.0).run()
        self.assertEqual(s1, s2)

    def test_run_length(self):
        sim = Simulation(BASELINES["nif"], mode_n=1, drive_amplitude=4.0)
        arr, _ = sim.run()
        self.assertEqual(len(arr["coherence"]), STEPS_PER_RUN)


if __name__ == "__main__":
    unittest.main()
