"""Runner — the flaw-test batteries (src/flaw_tests.py).

Writes results/flaw-test-results.csv (one row per test, the same
record schema as results/battery-results.csv) and
results/flaw-test-summary.json (aggregates for
results/REPORT-flaw-tests.md).

Run:  python3 src/run_flaw_tests.py
Deterministic: the engine has no stochastic elements.
"""

import csv
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import flaw_tests as ft

RESULTS_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "results")


def main():
    t0 = time.time()
    records = ft.run_all()
    csv_path = os.path.join(RESULTS_DIR, "flaw-test-results.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=ft.COLUMNS)
        writer.writeheader()
        for r in records:
            writer.writerow(r)

    per = {}
    for r in records:
        p = per.setdefault(r["battery"], {
            "standard": r["standard"], "title": r["title"],
            "tests": 0, "pass": 0, "fail": 0})
        p["tests"] += 1
        p["pass" if r["result"] == "PASS" else "fail"] += 1

    def sub(recs, key):
        return [r for r in recs if r["battery"] == key]

    ft1 = sub(records, "FT1")
    ft2 = sub(records, "FT2")
    summary = {
        "threshold": ft.THRESHOLD,
        "total_tests": len(records),
        "pass": sum(1 for r in records if r["result"] == "PASS"),
        "fail": sum(1 for r in records if r["result"] == "FAIL"),
        "per_battery": per,
        "ft1_settings": len({r["setting"] for r in ft1}),
        "ft1_cases": len({r["case"] for r in ft1}),
        "ft1_sustained_settings": sum(
            1 for r in ft1 if r["result"] == "PASS"),
        "ft1_cases_sustaining_somewhere": sorted(
            {r["case"] for r in ft1 if r["result"] == "PASS"}),
        "ft2_resting_acted_cases": sum(
            1 for r in ft2 if r["test"] == "resting field has no effect"
            and r["result"] == "FAIL"),
        "ft2_resting_quenched_cases": sum(
            1 for r in ft2 if r["test"] == "resting field alone quenches"
            and r["result"] == "FAIL"),
        # No elapsed_s in the summary file: a results artifact must
        # be byte-reproducible — a wall-clock field made the JSON
        # differ on every run (judge-pass fix, 2026-12-08). The
        # elapsed time is printed to stdout below instead.
    }
    json_path = os.path.join(RESULTS_DIR, "flaw-test-summary.json")
    with open(json_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps({k: summary[k] for k in
                      ("total_tests", "pass", "fail", "per_battery",
                       "ft1_cases", "ft1_sustained_settings",
                       "ft2_resting_acted_cases",
                       "ft2_resting_quenched_cases")}, indent=2))
    print(f"elapsed: {time.time() - t0:.1f}s")
    print(f"Wrote {csv_path}")


if __name__ == "__main__":
    main()
