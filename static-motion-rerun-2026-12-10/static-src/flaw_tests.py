"""Flaw tests — the static-certification flaw, demonstrated on the
project's own engine (2026-12-08, Chris's direction: "show us flaws
in their nuclear systems ... because of how they basically calculate
their nuclear fusion ... based on static").

Their fusion framework certifies STATES: the Lawson triple product
at an instant, the Troyon beta limit, the Greenwald density limit,
the kink safety factor, design Q — every one of them evaluated at a
single design point, with no time in it. The shield tests
TRAJECTORIES: coherence as a function of time under a driven field.
These batteries put the two side by side, on the same cases, with
the project's existing engine and catalogue — no new physics.

  FT1  STATIC-PASS / DYNAMIC-FAIL — every catalogue case that meets
       ALL static criteria applicable to its class, run dynamically
       across drives and modes. Their framework's best-certified
       cases, tested as trajectories.
  FT2  NO-OFF — their safety cases assume a shutdown state exists.
       In Chris's physics zero does not exist: the shield "off" is
       its resting waveform. What the resting field alone does to
       all 500 certified design points is measured here.
  FT3  TIME-TO-QUENCH — for the flagship devices, the time from
       drive start to the threshold crossing and to the husk band,
       in seconds and in the device's own confinement times. A
       static framework has no such number; it cannot even ask.
  FT4  TRAJECTORY INTEGRAL — their dose/residual accounting scores
       states (quenched / not quenched). The burn that continues
       AFTER the crossing is an integral over the trajectory; this
       battery measures it for the three flagship baselines, the
       same quantity the GSR Part 3 battery (B04) scored.
  FT5  CERTIFICATION FRAGILITY — a static certificate is a property
       of one point. Perturb each fully-certified case's design
       point by +/-5% in density and temperature (four corners) and
       recount the static criteria: how much of the certification
       survives a 5% move the real machine will make on day one.

Every record carries expected vs actual; a "FAIL" here means the
static framework's expectation failed, and the detail says which.
In-model throughout: Chris's axioms, the 0-D engine, threshold
0.5618 (his ruling, 2026-12-08). No physical-field claim beyond the
chain dossier's verdicts (research/physical-chain-proof.md).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np

import field_physics as fp
from baselines import BASELINES
from catalogue import build_catalogue, standards
from engine import STEPS_PER_RUN, Simulation, classify
from run500 import baseline_for

THRESHOLD = fp.COHERENCE_THRESHOLD  # 0.5618, Chris's ruling
HUSK = fp.HUSK_THRESHOLD            # 0.3642

COLUMNS = ["battery", "census_no", "standard", "title", "test_id",
           "test", "properties", "case", "setting", "expected",
           "actual", "result", "category", "detail"]


def _rec(battery, standard, title, test_id, test, case, setting,
         expected, actual, result, detail="", category="FLAW",
         properties=""):
    return {
        "battery": battery, "census_no": "", "standard": standard,
        "title": title, "test_id": test_id, "test": test,
        "properties": properties, "case": case, "setting": setting,
        "expected": expected, "actual": actual, "result": result,
        "category": category, "detail": detail,
    }


def _full_standard_cases(rows):
    return [r for r in rows
            if r["standards_met"] == r["standards_applicable"]]


# ---------------------------------------------------------------------------
# FT1 — static-pass / dynamic-fail
# ---------------------------------------------------------------------------

def battery_ft1(rows):
    """The 40 cases their framework certifies completely, run as
    trajectories: mode 1 at drives 1, 2, 4, 8 and drive 8 on modes
    2-5. Expected (the static certificate's implicit claim): the
    certified state holds — status sustained. Actual: the engine's
    classification against the case's own resting run."""
    cases = _full_standard_cases(rows)
    out = []
    settings = ([(1, d) for d in (1.0, 2.0, 4.0, 8.0)]
                + [(m, 8.0) for m in (2, 3, 4, 5)])
    tid = 0
    for row in cases:
        b = baseline_for(row)
        _, resting = Simulation(b).run()
        for mode_n, drive in settings:
            tid += 1
            _, s = Simulation(b, mode_n=mode_n,
                              drive_amplitude=drive).run()
            status = classify(s, resting)
            out.append(_rec(
                "FT1", "STATIC-PASS / DYNAMIC-FAIL",
                "Fully static-certified cases run as trajectories",
                f"FT1-T{tid:03d}",
                "static-certified case holds dynamically",
                row["name"], f"mode {mode_n}, drive {drive:g}",
                "sustained (the certificate's claim)",
                status,
                "PASS" if status == "sustained" else "FAIL",
                f"case meets all {row['standards_applicable']} static "
                f"criteria applicable to its class "
                f"({row['device_class']}); min C {s['min_coherence']:.4f} "
                f"against threshold {THRESHOLD}",
                properties="static criteria vs dynamic trajectory"))
    return out


# ---------------------------------------------------------------------------
# FT2 — no-off
# ---------------------------------------------------------------------------

def battery_ft2(rows):
    """All 500 cases at the resting waveform only — the shield's
    'off'. Two measurements per case: (a) does the resting field act
    at all (min coherence pulled below the case's assigned design
    coherence C0); (b) does the resting field alone quench (min
    coherence below the 0.5618 threshold). Their framework's
    shutdown assumption expects (a) no effect and (b) no quench —
    a switched-off system in a framework where zero does not exist."""
    out = []
    tid = 0
    for row in rows:
        b = baseline_for(row)
        _, s = Simulation(b).run()
        tid += 1
        acted = s["min_coherence"] < row["c0"] - 1e-9
        out.append(_rec(
            "FT2", "NO-OFF",
            "The resting field ('off') against all 500 design points",
            f"FT2-T{tid:03d}", "resting field has no effect",
            row["name"], "resting waveform (drive 1/phi)",
            f"min C = C0 = {row['c0']:.4f} (no effect)",
            f"min C {s['min_coherence']:.4f}",
            "PASS" if not acted else "FAIL",
            f"resting field pulled coherence "
            f"{row['c0'] - s['min_coherence']:.4f} below the design "
            f"point; final-third mean C "
            f"{s['mean_coherence_final_third']:.4f}",
            properties="no-zero / resting waveform"))
        tid += 1
        quenched = s["min_coherence"] < THRESHOLD
        out.append(_rec(
            "FT2", "NO-OFF",
            "The resting field ('off') against all 500 design points",
            f"FT2-T{tid:03d}", "resting field alone quenches",
            row["name"], "resting waveform (drive 1/phi)",
            f"min C >= {THRESHOLD} (safe-off, their assumption)",
            f"min C {s['min_coherence']:.4f}",
            "FAIL" if quenched else "PASS",
            "the shield at rest — a running CPU, not a daemon drive "
            "— drove this certified design point below the coherence "
            "threshold" if quenched else
            "resting field acted but did not cross the threshold",
            properties="no-zero / resting waveform"))
    return out


# ---------------------------------------------------------------------------
# FT3 — time-to-quench
# ---------------------------------------------------------------------------

FLAGSHIPS = ["ITER", "SPARC", "ARC (CFS/MIT design)", "CFETR",
             "EU DEMO (DEMO1 design)", "K-DEMO (design)", "JET",
             "DTT (design)", "Wendelstein 7-X", "NIF", "LMJ",
             "HiPER (design)", "Z Machine (fuel at stagnation)"]


def _first_crossing(arr, level):
    idx = np.nonzero(arr < level)[0]
    return int(idx[0]) if len(idx) else None


def battery_ft3(rows):
    """Time from drive start to the threshold crossing and to the
    husk band, mode 1, drives 2/4/8, for the flagship devices — in
    seconds and in the device's own confinement times."""
    by_name = {r["name"]: r for r in rows}
    out = []
    tid = 0
    for name in FLAGSHIPS:
        row = by_name[name]
        b = baseline_for(row)
        dt = row["duration_s"] / STEPS_PER_RUN
        for drive in (2.0, 4.0, 8.0):
            arr, _ = Simulation(b, mode_n=1, drive_amplitude=drive).run()
            c = arr["coherence"]
            for level, label in ((THRESHOLD, "threshold 0.5618"),
                                 (HUSK, "husk band 0.3642")):
                tid += 1
                k = _first_crossing(c, level)
                if k is None:
                    actual, result = "no crossing in run", "FAIL"
                    detail = "no crossing within the simulated burn"
                else:
                    t_s = k * dt
                    actual = (f"{t_s:.6g} s "
                              f"({t_s / row['tau_e_s']:.4g} tau_E, "
                              f"step {k})")
                    result = "PASS"
                    detail = (f"tau_E = {row['tau_e_s']:.6g} s; "
                              f"burn window {row['duration_s']:.6g} s")
                out.append(_rec(
                    "FT3", "TIME-TO-QUENCH",
                    "Time to threshold crossing and to the husk band",
                    f"FT3-T{tid:03d}", f"time to {label}",
                    name, f"mode 1, drive {drive:g}",
                    "crossing occurs within the burn", actual, result,
                    detail, properties="dynamic trajectory"))
    return out


# ---------------------------------------------------------------------------
# FT4 — trajectory integral (post-crossing residual)
# ---------------------------------------------------------------------------

def battery_ft4():
    """For the three flagship baselines (baselines.py): the
    post-quench residual — the fusion energy emitted AFTER coherence
    first crosses the threshold, as a fraction of the RESTING
    (unshielded) run's total energy. This is exactly the quantity
    the GSR Part 3 battery (B04) scored, recomputed here as a
    trajectory integral in its own right: a state-based score
    reports 'quenched' at the crossing and stops counting; the
    integral is what a dose framework actually receives. Expected
    is the converted GSR Part 3 public-budget fraction (<= 0.01)."""
    out = []
    tid = 0
    for key in ("iter", "sparc", "nif"):
        b = BASELINES[key]
        dt = b.duration_s / STEPS_PER_RUN
        arr_r, _ = Simulation(b).run()
        resting_total = float(np.sum(arr_r["p_out_w"]) * dt)
        for drive in (4.0, 8.0):
            tid += 1
            arr, _ = Simulation(b, mode_n=1, drive_amplitude=drive).run()
            c, p = arr["coherence"], arr["p_out_w"]
            k = _first_crossing(c, THRESHOLD)
            if k is None:
                frac, result = 1.0, "FAIL"
                detail = "no crossing — the whole burn is post-nothing"
            else:
                frac = float(np.sum(p[k:]) * dt / resting_total)
                result = "PASS" if frac <= 0.01 else "FAIL"
                detail = (f"crossing at step {k} of {STEPS_PER_RUN}; "
                          f"the burn continued for "
                          f"{STEPS_PER_RUN - k} steps after the state "
                          f"score would have read 'quenched'; "
                          f"normalised to the resting run's total "
                          f"(the B04 definition)")
            out.append(_rec(
                "FT4", "TRAJECTORY INTEGRAL",
                "Post-crossing residual burn fraction",
                f"FT4-T{tid:03d}",
                "post-crossing residual <= 0.01 of total burn",
                b.name, f"mode 1, drive {drive:g}",
                "<= 0.01 (GSR Part 3 budget fraction, as converted "
                "in B04)", f"{frac:.4f}", result, detail,
                properties="trajectory integral vs state score"))
    return out


# ---------------------------------------------------------------------------
# FT5 — certification fragility
# ---------------------------------------------------------------------------

def battery_ft5(rows):
    """Each fully-certified case, re-scored statically at the four
    +/-5% corners of its design point (density x temperature). The
    static certificate claims the device; if the certificate is a
    property of the point, a 5% move — inside any real machine's
    operating error — revokes it."""
    cases = _full_standard_cases(rows)
    out = []
    tid = 0
    corners = [(1.05, 1.05), (0.95, 0.95), (1.05, 0.95), (0.95, 1.05)]
    for row in cases:
        for fn, ft in corners:
            tid += 1
            pert = dict(row)
            pert["n_m3"] = row["n_m3"] * fn
            pert["t_kev"] = row["t_kev"] * ft
            st = standards(pert)
            still = st["standards_met"] == st["standards_applicable"]
            out.append(_rec(
                "FT5", "CERTIFICATION FRAGILITY",
                "Static certification under +/-5% design-point moves",
                f"FT5-T{tid:03d}",
                "certification survives a 5% design-point move",
                row["name"],
                f"n x{fn}, T x{ft}",
                f"all {row['standards_applicable']} criteria still met",
                f"{st['standards_met']} of "
                f"{st['standards_applicable']} met",
                "PASS" if still else "FAIL",
                "the unperturbed point meets all criteria by "
                "construction of this battery's case set; the corner "
                "is 5% away in density and temperature",
                properties="static criteria are point properties"))
    return out


BATTERIES = [
    ("FT1", "STATIC-PASS / DYNAMIC-FAIL", battery_ft1, True),
    ("FT2", "NO-OFF", battery_ft2, True),
    ("FT3", "TIME-TO-QUENCH", battery_ft3, True),
    ("FT4", "TRAJECTORY INTEGRAL", battery_ft4, False),
    ("FT5", "CERTIFICATION FRAGILITY", battery_ft5, True),
]


def run_all(limit_cases=None):
    rows = build_catalogue()
    if limit_cases:
        rows = rows[:limit_cases]
    records = []
    for _bid, _std, fn, takes_rows in BATTERIES:
        records.extend(fn(rows) if takes_rows else fn())
    return records
