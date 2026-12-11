"""Run the chain batteries — spectral, continuity, and ladder
verification of the daemon and the propagation chain's arithmetic —
and write the chain battery report.

Chris's direction (2026-12-08 15:02 MST): prove the physical chain
and run whatever further batteries verify it. The physical links are
treated in research/physical-chain-proof.md (PROVEN / BOUNDED /
MODEL AXIOM per link). These batteries verify, from inside the
machine, everything about the chain that is checkable from inside
the machine: the generated waveform's spectrum, its continuity, and
the drive-to-delivered mapping across the ladder.

Outputs:
  results/chain-battery-results.csv   — every check, named, pass/fail
  results/chain-battery-summary.json  — totals, per-battery counts
  results/REPORT-chain-batteries.md   — the report

Threshold: Chris's spoken constant 0.5618 by default (his ruling of
2026-12-08); the corpus constant stays selectable in the engine.
"""

import csv
import json
import os
import sys
import traceback
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import field_physics as fp
import chain_batteries as CH

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RESULTS = os.path.join(ROOT, "results")

FIELDS = ("battery", "census_no", "standard", "title", "test_id",
          "test", "properties", "case", "setting", "expected",
          "actual", "result", "category", "detail")


def main():
    fp.set_coherence_threshold(fp.COHERENCE_THRESHOLD_SPOKEN)
    try:
        records, stats = CH.run_all()
    except Exception:
        traceback.print_exc()
        return 2

    per_battery = OrderedDict()
    for bid, title, _ in CH.BATTERIES:
        rows = [r for r in records if r["battery"] == bid]
        per_battery[bid] = {
            "title": title,
            "tests": len(rows),
            "pass": sum(1 for r in rows if r["result"] == "PASS"),
            "fail": sum(1 for r in rows if r["result"] == "FAIL"),
        }
        print(f"{bid} {title}: {per_battery[bid]['tests']} tests, "
              f"{per_battery[bid]['pass']} pass, "
              f"{per_battery[bid]['fail']} fail", flush=True)

    total = len(records)
    passed = sum(1 for r in records if r["result"] == "PASS")
    failed = total - passed
    print(f"TOTAL: {total} tests, {passed} pass, {failed} fail")
    print(f"engine steps verified (CH5): {stats.get('steps_verified')}")

    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, "chain-battery-results.csv"),
              "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for r in records:
            w.writerow({k: r[k] for k in FIELDS})

    summary = {
        "total": total, "pass": passed, "fail": failed,
        "steps_verified_ch5": stats.get("steps_verified"),
        "per_battery": per_battery,
    }
    with open(os.path.join(RESULTS, "chain-battery-summary.json"),
              "w") as f:
        json.dump(summary, f, indent=2)

    lines = []
    lines.append("# Chain Batteries — Report")
    lines.append("")
    lines.append(
        "2026-12-08. The verification batteries for the propagation "
        "chain, run against the shield as it now stands: Conscious "
        "Mathematics equations incorporated, coherence threshold "
        "**0.5618** (Chris's spoken constant, his ruling of "
        "2026-12-08), no-zero rule, the PHI^9 ladder chain. The "
        "physical links of the chain are proven or bounded from "
        "authoritative sources in `research/physical-chain-proof.md`; "
        "these batteries verify everything about the chain that is "
        "checkable from inside the machine — the daemon's generated "
        "waveform (spectrum, continuity) and the chain's arithmetic "
        "(drive -> delivered amplitude across the ladder). "
        "Deterministic throughout; no randomness anywhere.")
    lines.append("")
    lines.append("## Totals")
    lines.append("")
    lines.append(f"- Batteries built: **{len(per_battery)}** "
                 f"(CH1–CH6)")
    lines.append(f"- Individual checks run: **{total}**")
    lines.append(f"- Pass: **{passed}** — Fail: **{failed}**")
    lines.append(f"- Engine steps verified for continuity (CH5): "
                 f"**{stats.get('steps_verified')}**")
    lines.append("")
    lines.append("## Per-battery results")
    lines.append("")
    lines.append("| Battery | Suite | Tests | Pass | Fail |")
    lines.append("|---|---|---:|---:|---:|")
    for bid, info in per_battery.items():
        lines.append(f"| {bid} | {info['title']} | {info['tests']} "
                     f"| {info['pass']} | {info['fail']} |")
    lines.append("")
    fails = [r for r in records if r["result"] == "FAIL"]
    if fails:
        lines.append("## Failures, in the open")
        lines.append("")
        for r in fails:
            lines.append(f"- **{r['test_id']}** [{r['standard']}] "
                         f"{r['test']} — case: {r['case']}; setting: "
                         f"{r['setting']}; expected: {r['expected']}; "
                         f"actual: {r['actual']}. {r['detail']}")
        lines.append("")
    else:
        lines.append("## Failures")
        lines.append("")
        lines.append("None. Every check passed as run; the measured "
                     "values are in `chain-battery-results.csv`, "
                     "record by record.")
        lines.append("")
    lines.append("## What these batteries do and do not verify")
    lines.append("")
    lines.append(
        "They verify the daemon and the model's chain arithmetic: "
        "the generated waveform's spectral content sits where the "
        "incorporated equations put it (Eq 001's sidebands at "
        "+53.1016 Hz and -50.7699 Hz, the carrier magnitude at "
        "103.8715 Hz, "
        "each mode's phase at its Eq 6 effective frequency, the "
        "golden-angle walk at 0.381966 cycles/step); the field is "
        "generated at every step of every run with no gaps and no "
        "zeros, and the daemon process itself runs continuously, "
        "reports on exact 528-step intervals, and shuts down cleanly "
        "on SIGTERM; and drive maps to delivered amplitude exactly "
        "as the ladder equations write it (drive x PHI^9, rungs at "
        "the corpus's phi-power products).")
    lines.append("")
    lines.append(
        "They do not measure a physical field. The physical chain's "
        "links are graded in the dossier: L1 (a running computer "
        "emits) PROVEN, L2 (emissions ride the conductors, ground "
        "included) PROVEN, L3 (the cavity, its modes, its continuous "
        "excitation) PROVEN, L4 coupling PROVEN in kind and BOUNDED "
        "at daemon scale (~10^-16 of the natural excitation under "
        "generous assumptions), and the ladder's delivered amplitude "
        "as a physical coupling is the model's axiom. No battery here "
        "upgrades any of that — the batteries prove the daemon is "
        "exactly the waveform generator the model specifies, and the "
        "dossier states what the physical world says about the road "
        "that waveform is modelled to travel.")
    lines.append("")
    with open(os.path.join(RESULTS, "REPORT-chain-batteries.md"),
              "w") as f:
        f.write("\n".join(lines))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
