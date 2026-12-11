"""STATIC-FORM COPY — AEGIS STATIC|MOTION RERUN, 2026-12-10.

THIS IS NOT THE STANDING ENGINE. This copy lives only in
~/workspace/fusion-shield/static-motion-rerun-2026-12-10/static-src/
and exists for one paired rerun of the corporate battery suite.
In this copy, Simulation.step() is FROZEN at the design point:
it returns the step-0 / design-point state at every step and no
trajectory ever evolves (see Simulation._frozen_state and
Simulation.step below for the exact definition). Every other file
in this copy is byte-identical to the standing src/ at copy time.
Never copy this engine back over the standing src/engine.py and
never mistake a result produced by it for a standing-engine result.

---

The simulation engine — one stepper, used by the sweep harness
(src/simulate.py) and by the daemon (src/shield_daemon.py).

Per step, in order:
  1. the shield waveform is generated at the CPU, carried through the
     amplification ladder (streaming PHI^2 -> anchoring PHI^3 ->
     synchronisation PHI^4, net PHI^9), amplified through its own
     coherence by Operator 004, and evaluated at the cavity on Eq
     001's streaming carrier;
  2. the plasma's phase is taken at its own dominant frequency;
  3. cancellation: the two waveforms interact through the
     PHI-Harmonic Resonance Operator (001) — the phase opposition is
     read from the operator's product — and coherence is updated by
     the Eq 1 carrier recursion (see step 3-4 below);
  4. the machine's holding field enters the recursion as Psi (Eq 1's
     field term): restoration is the recursion's own retention, not a
     separate linear pull toward C0;
  5. confinement time is coherence-gated by Eq 2's emergence
     (sigmoid x (C/C_crit)^PHI, capped at 1) instead of the old hard
     gate (x IPB98 power degradation on tokamaks);
  6. stored energy, temperature, fusion power update; fusion power is
     the corporate formula (n, T, reactivity) living on the gated
     confinement, and the burn output oscillates as a waveform with
     the plasma's own phase.

HARD RULE (Chris, 2026-12-08): zero does not exist; it is a dynamic
binary waveform. Every floor below is a waveform minimum, commented as
such. Nothing in a run is ever exactly 0.0 — a unit test asserts it.
"""

import math

import numpy as np

import field_physics as fp
from baselines import (
    ALPHA_FRACTION,
    KEV_J,
    bremsstrahlung_w,
    fusion_power_w,
    reactivity_dt,
)

STEPS_PER_RUN = 4224  # 528 x 8 — the field clock, sampled 8x


class Simulation:
    """One baseline plasma under one shield setting, stepped in time."""

    def __init__(self, baseline, mode_n=None, drive_amplitude=None):
        """mode_n=None is the resting state: the shield at its resting
        waveform (drive = RESTING_DRIVE). That is this project's 'off' —
        the field is never zeroed, because zero does not exist."""
        self.baseline = baseline
        self.mode = fp.mode_by_n(mode_n) if mode_n is not None else fp.mode_by_n(1)
        self.driven = mode_n is not None
        self.drive = fp.RESTING_DRIVE if drive_amplitude is None else drive_amplitude

        b = baseline
        self.dt = b.duration_s / STEPS_PER_RUN
        self.step_index = 0

        # Inherence is a property of the two waveforms, fixed per run:
        # the shield on its mode, golden-angle stepped (I = 1); the
        # plasma at its plasma frequency, imposed (I ~ 1e-23).
        self.i_shield = fp.inherence(self.mode["freq_hz"], "shield", self.mode)
        self.i_plasma = fp.inherence(b.f_plasma_hz, "plasma")
        self.ratio = fp.inherence_ratio(self.i_shield, self.i_plasma)

        # State. Initial values are the baseline's design point and its
        # assigned coherence — all strictly positive by construction.
        self.coherence = b.c0
        self.w = b.w0_j
        self.t_kev = b.t_kev
        self.fuel = 1.0  # fraction of the design fuel density remaining
        self.p_fus_w = fusion_power_w(b.n_m3, b.t_kev, b.volume_m3)
        self.shield = fp.shield_field(0, 0.0, self.drive, self.mode)

    # -- one step (STATIC FORM — frozen at the design point) ------------

    def _frozen_state(self):
        """The frozen design-point state, computed once, lazily, on the
        first step() call — so battery-side mode variants applied after
        construction (detune / Q scaling, which replace self.mode) and
        battery-side field-physics patches active during the run are
        reflected in the step-0 evaluation exactly as they are in the
        standing engine's first step.

        Definition (the static form, in full):
          coherence   = baseline.c0 (the design point; any value a
                        battery forced onto sim.coherence is NOT used —
                        the design point is C0 by definition here)
          w_j         = baseline.w0_j (design stored energy)
          t_kev       = baseline.t_kev (design temperature)
          p_fus_w     = fusion_power_w(n, T, V) at the design point
          p_out_w     = the same design-point fusion power (at step 0
                        the plasma phase is 0, so the burn waveform
                        factor is exactly 1, as in the standing
                        engine's step-0 geometry)
          shield_field = fp.shield_field evaluated at step 0, t = 0,
                        with the step-0 effective drive (the Eq 004
                        trigger factor applies when driven, exactly as
                        in the standing engine's step 0) and with
                        coherence = C0
          opposition  = fp.operator_opposition as computed at step 0,
                        t = 0 (shield phase at step 0 with coherence
                        C0, plasma phase at t = 0)
        Mid-run changes a battery makes (drive cuts, power cycling,
        forced coherence) do not move this state: there is no
        trajectory to move. That is the point of the static form.
        """
        if getattr(self, "_static_frozen", None) is None:
            b = self.baseline
            c0 = b.c0
            drive_eff = self.drive
            if self.driven:
                drive_eff = self.drive * fp.trigger_factor(c0)
            shield0 = fp.shield_field(0, 0.0, drive_eff, self.mode, c0)
            theta_s = fp.shield_phase(0, 0.0, self.mode, c0)
            theta_p = fp.plasma_phase(0.0, b.f_plasma_hz)
            opposition0 = fp.operator_opposition(theta_s, theta_p, 0.0)
            p_fus0 = fusion_power_w(b.n_m3, b.t_kev, b.volume_m3)
            self._static_frozen = {
                "shield_field": shield0,
                "coherence": c0,
                "t_kev": b.t_kev,
                "w_j": b.w0_j,
                "p_fus_w": p_fus0,
                "p_out_w": p_fus0,
                "opposition": opposition0,
            }
        return self._static_frozen

    def step(self):
        """STATIC FORM: return the frozen design-point state.

        The step counter and the time coordinate still advance
        (step = k, t_s = k * dt, step_index increments) so callers,
        summaries and the daemon see the same run length and sampling
        as in the motion form — but no physical quantity evolves:
        no Eq 1 recursion, no Eq 2 gating, no fuel burn, no
        temperature or power update. The object's own state
        attributes are likewise held at the design point.
        """
        k = self.step_index
        frozen = self._frozen_state()
        self.coherence = frozen["coherence"]
        self.w = frozen["w_j"]
        self.t_kev = frozen["t_kev"]
        self.fuel = 1.0
        self.p_fus_w = frozen["p_fus_w"]
        self.shield = frozen["shield_field"]
        self.step_index += 1
        return {
            "step": k,
            "t_s": k * self.dt,
            "shield_field": frozen["shield_field"],
            "coherence": frozen["coherence"],
            "t_kev": frozen["t_kev"],
            "w_j": frozen["w_j"],
            "p_fus_w": frozen["p_fus_w"],
            "p_out_w": frozen["p_out_w"],
            "opposition": frozen["opposition"],
        }

    # -- a full run ------------------------------------------------------

    def run(self, steps=STEPS_PER_RUN):
        rows = [self.step() for _ in range(steps)]
        arr = {key: np.array([r[key] for r in rows], dtype=float)
               for key in rows[0]}
        return arr, summarize(self.baseline, arr)


def summarize(baseline, arr):
    """Run summary from the recorded arrays."""
    c = arr["coherence"]
    p_out = arr["p_out_w"]
    dt = baseline.duration_s / STEPS_PER_RUN
    final_third = slice(2 * len(c) // 3, len(c))
    return {
        "baseline": baseline.name,
        "mean_p_out_mw": float(np.mean(p_out) / 1.0e6),
        "mean_p_out_final_third_mw": float(np.mean(p_out[final_third]) / 1.0e6),
        "total_fusion_energy_mj": float(np.sum(p_out) * dt / 1.0e6),
        "min_coherence": float(np.min(c)),
        "final_coherence": float(c[-1]),
        "mean_coherence_final_third": float(np.mean(c[final_third])),
        "frac_time_below_threshold": float(
            np.mean(c < fp.COHERENCE_THRESHOLD)
        ),
        "frac_time_in_collapse_band": float(np.mean(c < fp.HUSK_THRESHOLD)),
    }


def classify(summary, resting_summary):
    """Status of a driven run against its baseline's resting run.

    sustained — coherence held at/above threshold and output kept
    quenched  — coherence driven below the run's threshold
               (default 0.5618, Chris's spoken constant, per his
               ruling of 2026-12-08; the corpus constant 0.563263
               stays selectable) and output cut by half+
    collapsed — coherence driven into the sub-0.3642 husk band
    """
    if summary["min_coherence"] < fp.HUSK_THRESHOLD:
        return "collapsed (husk band)"
    cut = summary["total_fusion_energy_mj"] < 0.5 * resting_summary[
        "total_fusion_energy_mj"
    ]
    if summary["mean_coherence_final_third"] < fp.COHERENCE_THRESHOLD or cut:
        return "quenched"
    return "sustained"
