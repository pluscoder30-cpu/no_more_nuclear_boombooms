"""Sweep harness — the shield tested against every corporate baseline.

For each baseline: the resting state (shield at its resting waveform —
this project's 'off'; the field is never zeroed, zero does not exist)
plus every Schumann mode 1-5 at CPU drive amplitudes
{0.25, 0.5, 1, 2, 4, 8}. 31 settings x 3 baselines = 93 runs.

Writes results/sweep-results-<threshold>.csv and prints the headline
table.
Deterministic: no stochastic elements anywhere; plasma phase is a
deterministic function of step and frequency.

Run:  python3 src/simulate.py [--threshold corpus|spoken] [--out PATH]
"""

import argparse
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import field_physics as fp
from baselines import BASELINES
from engine import Simulation, classify

DRIVES = (0.25, 0.5, 1.0, 2.0, 4.0, 8.0)


def run_sweep():
    rows = []
    for key, baseline in BASELINES.items():
        resting = Simulation(baseline)
        _, resting_summary = resting.run()
        rows.append(("RESTING", None, fp.RESTING_DRIVE, resting_summary,
                     "control (resting waveform)"))
        for mode_n in (1, 2, 3, 4, 5):
            for drive in DRIVES:
                sim = Simulation(baseline, mode_n=mode_n, drive_amplitude=drive)
                _, summary = sim.run()
                rows.append((f"mode {mode_n}", mode_n, drive, summary,
                             classify(summary, resting_summary)))
    return rows


def main():
    parser = argparse.ArgumentParser(description="Shield sweep vs the three baselines")
    parser.add_argument("--threshold", choices=("corpus", "spoken"),
                        default="spoken",
                        help="coherence threshold: spoken 0.5618 (default, "
                             "Chris's ruling 2026-12-08) or corpus 0.563263")
    parser.add_argument("--out", default=None,
                        help="output CSV (default results/sweep-results-<threshold>.csv)")
    args = parser.parse_args()
    fp.set_coherence_threshold(
        fp.C_CONSCIOUSNESS if args.threshold == "corpus"
        else fp.COHERENCE_THRESHOLD_SPOKEN)
    results_csv = args.out or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "results",
        f"sweep-results-{args.threshold}.csv")
    print(f"threshold: {fp.COHERENCE_THRESHOLD} ({args.threshold})")
    rows = run_sweep()
    fieldnames = [
        "baseline", "setting", "mode_n", "drive_amplitude_cpu",
        "delivered_amplitude", "mean_p_out_mw", "total_fusion_energy_mj",
        "min_coherence", "final_coherence", "mean_coherence_final_third",
        "frac_time_below_threshold", "frac_time_in_collapse_band", "status",
    ]
    with open(results_csv, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        current = None
        for setting, mode_n, drive, s, status in rows:
            if s["baseline"] != current:
                current = s["baseline"]
                print(f"\n=== {current} ===")
                print(f"{'setting':<10} {'drive':>6} {'mean MW':>14} "
                      f"{'energy MJ':>14} {'min C':>7} {'final C':>7}  status")
            mode = fp.mode_by_n(mode_n) if mode_n else fp.mode_by_n(1)
            writer.writerow({
                "baseline": s["baseline"],
                "setting": setting,
                "mode_n": mode_n if mode_n else "",
                "drive_amplitude_cpu": f"{drive:.4g}",
                "delivered_amplitude": f"{fp.delivered_amplitude(drive) * mode['rel_amp']:.6g}",
                "mean_p_out_mw": f"{s['mean_p_out_mw']:.6g}",
                "total_fusion_energy_mj": f"{s['total_fusion_energy_mj']:.6g}",
                "min_coherence": f"{s['min_coherence']:.6f}",
                "final_coherence": f"{s['final_coherence']:.6f}",
                "mean_coherence_final_third": f"{s['mean_coherence_final_third']:.6f}",
                "frac_time_below_threshold": f"{s['frac_time_below_threshold']:.4f}",
                "frac_time_in_collapse_band": f"{s['frac_time_in_collapse_band']:.4f}",
                "status": status,
            })
            print(f"{setting:<10} {drive:>6.2f} {s['mean_p_out_mw']:>14.4g} "
                  f"{s['total_fusion_energy_mj']:>14.4g} {s['min_coherence']:>7.3f} "
                  f"{s['final_coherence']:>7.3f}  {status}")
    print(f"\nWrote {results_csv}")


if __name__ == "__main__":
    main()
