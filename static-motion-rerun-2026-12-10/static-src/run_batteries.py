"""Run the corporate test batteries — one battery per convertible
standard in research/nuclear-standards-census.md — and write the
battery report.

Chris's standing order (2026-12-08): rigorous test batteries like the
ones on all his work, every check counted. The 43 documentation-only
standards get no battery; they are listed as such in the report.

Outputs:
  results/battery-results.csv   — every test, named, pass/fail
  results/battery-summary.json  — totals, per-battery counts
  results/REPORT-batteries.md   — the report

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
import batteries as B

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
RESULTS = os.path.join(ROOT, "results")


def main():
    fp.set_coherence_threshold(fp.COHERENCE_THRESHOLD_SPOKEN)
    convertible, doc_only = B.parse_census()
    registry = B.REGISTRY

    mismatch = {
        "in_census_not_registry": sorted(set(convertible) - set(registry)),
        "in_registry_not_census": sorted(set(registry) - set(convertible)),
    }
    if mismatch["in_census_not_registry"] or mismatch["in_registry_not_census"]:
        print("REGISTRY/CENSUS MISMATCH:", mismatch)
        return 2

    all_records = []
    suite_results = OrderedDict()
    per_battery = OrderedDict()

    for no in sorted(registry):
        number, title, props = convertible[no]
        func, needs = registry[no]
        ctx = B.Ctx(no, number, title, props)
        try:
            if needs == "suite":
                func(ctx, suite_results)
            elif needs == "all":
                func(ctx, all_records)
            else:
                func(ctx)
        except Exception:
            tb = traceback.format_exc(limit=3).strip().splitlines()
            ctx.add("battery execution", number, "battery run",
                    "battery completes without raising",
                    "raised", False,
                    " | ".join(tb[-2:]), category="AOO")
        bid = f"B{no:02d}"
        suite_results[bid] = ctx.records
        all_records.extend(ctx.records)
        passed = sum(1 for r in ctx.records if r["result"] == "PASS")
        per_battery[bid] = {
            "census_no": no, "standard": number, "title": title,
            "properties": props, "tests": len(ctx.records),
            "pass": passed, "fail": len(ctx.records) - passed,
        }
        print(f"{bid} {number}: {len(ctx.records)} tests, "
              f"{passed} pass, {len(ctx.records) - passed} fail",
              flush=True)

    total = len(all_records)
    passed = sum(1 for r in all_records if r["result"] == "PASS")
    failures = [r for r in all_records if r["result"] == "FAIL"]

    os.makedirs(RESULTS, exist_ok=True)
    fields = ["battery", "census_no", "standard", "title", "test_id",
              "test", "properties", "case", "setting", "expected",
              "actual", "result", "category", "detail"]
    with open(os.path.join(RESULTS, "battery-results.csv"), "w",
              newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in all_records:
            w.writerow({k: r[k] for k in fields})

    summary = {
        "threshold": fp.COHERENCE_THRESHOLD,
        "threshold_name": "spoken (Chris's constant, ruling 2026-12-08)",
        "batteries_built": len(per_battery),
        "batteries_of_convertible_standards": len(convertible),
        "documentation_only_standards": len(doc_only),
        "total_tests": total,
        "pass": passed,
        "fail": len(failures),
        "per_battery": per_battery,
        "registry_census_mismatch": mismatch,
    }
    with open(os.path.join(RESULTS, "battery-summary.json"), "w") as f:
        json.dump(summary, f, indent=2)

    write_report(summary, per_battery, failures, doc_only, convertible)
    print(f"\nTOTAL: {total} tests, {passed} pass, {len(failures)} fail, "
          f"{len(per_battery)} batteries")
    return 0


def write_report(summary, per_battery, failures, doc_only, convertible):
    lines = []
    lines.append("# Corporate Test Batteries — Report")
    lines.append("")
    lines.append("2026-12-08. One battery per convertible standard in "
                 "`research/nuclear-standards-census.md`, built from each "
                 "standard's converted condition and run against the "
                 "shield as it now stands: Conscious Mathematics "
                 "equations incorporated, coherence threshold **0.5618** "
                 "(Chris's spoken constant, his ruling of 2026-12-08; "
                 "the corpus constant 0.563263 stays documented and "
                 "selectable), no-zero rule, inherence cancellation, "
                 "the φ-power ladder chain. Deterministic throughout; "
                 "the only randomness is the seeded ensemble "
                 "(seed 528, the field clock).")
    lines.append("")
    lines.append("This is in-model verification: the batteries test the "
                 "shield's mathematics against the converted conditions, "
                 "under Chris's axioms. The daemon generates a waveform "
                 "and numbers, not a physical field; no real-world "
                 "efficacy is claimed. Failures are reported in the "
                 "open with the model's reason — none massaged, none "
                 "rounded up.")
    lines.append("")
    lines.append("## Totals")
    lines.append("")
    lines.append(f"- Batteries built: **{summary['batteries_built']} of "
                 f"{summary['batteries_of_convertible_standards']}** "
                 f"convertible standards")
    lines.append(f"- Documentation-only standards (no battery, by the "
                 f"census's own conversion): **"
                 f"{summary['documentation_only_standards']}**")
    lines.append(f"- Individual tests run: **{summary['total_tests']}**")
    lines.append(f"- Pass: **{summary['pass']}** — Fail: "
                 f"**{summary['fail']}**")
    lines.append("")
    lines.append("## Per-battery results")
    lines.append("")
    lines.append("| Battery | Census # | Standard | Tests | Pass | Fail |")
    lines.append("|---|---|---|---|---|---|")
    for bid, pb in per_battery.items():
        lines.append(f"| {bid} | {pb['census_no']} | {pb['standard']} | "
                     f"{pb['tests']} | {pb['pass']} | {pb['fail']} |")
    lines.append("")
    lines.append("## Every failure, named")
    lines.append("")
    if not failures:
        lines.append("No failures.")
    for r in failures:
        lines.append(f"### {r['test_id']} — {r['standard']} "
                     f"(census #{r['census_no']}, {r['category']})")
        lines.append("")
        lines.append(f"- Test: {r['test']}")
        lines.append(f"- Case: {r['case']}")
        lines.append(f"- Setting: {r['setting']}")
        lines.append(f"- Expected: {r['expected']}")
        lines.append(f"- Actual: {r['actual']}")
        if r["detail"]:
            lines.append(f"- The model's reason: {r['detail']}")
        lines.append("")
    lines.append("## Documentation-only standards (no battery)")
    lines.append("")
    lines.append("These 43 standards' census conversions state plainly "
                 "that no testable condition exists for the shield in "
                 "the model (legal instruments, process frameworks, "
                 "management-system and reporting standards). They are "
                 "listed, not silently dropped:")
    lines.append("")
    for no in sorted(doc_only):
        number, title = doc_only[no]
        lines.append(f"- Census #{no} — {number}: {title}")
    lines.append("")
    lines.append("## Methods and adaptations")
    lines.append("")
    lines.append("- Each battery derives from its standard's converted "
                 "condition in the census (properties P1–P16); the "
                 "per-test record in `results/battery-results.csv` "
                 "carries standard, condition, case, setting, "
                 "expected, actual, and pass/fail for every test.")
    lines.append("- Where the 0-D engine cannot express a condition "
                 "literally (mode removal, hop failure, cavity "
                 "detuning, phase noise, amplitude jitter), the "
                 "perturbation is applied battery-side — perturbed "
                 "mode dictionaries, drive scaling, wrapped "
                 "field-physics functions. The engine itself is "
                 "untouched.")
    lines.append("- Dose batteries (P10 family): the unshielded "
                 "(resting) burn's time-integrated output is "
                 "normalised to 100 units; the standards' own limit "
                 "ratios give the budget fractions — public 0.01, "
                 "occupational 0.20, air-emission 0.001 (ICRP 103 / "
                 "GSR Part 3 / 10 CFR 20 structures). The quantity "
                 "tested is the post-quench residual fraction, per "
                 "the census conversions.")
    lines.append("- Pre-incorporation census language (the φ⁻³ chain "
                 "tax) is read through the incorporated ladder "
                 "(delivery × PHI⁹), as the Conscious Mathematics "
                 "addendum supersedes it; noted where it matters "
                 "(YVL C.1).")
    lines.append("- Cross-battery batteries (REGDOC-2.5.2, ENSI-A05, "
                 "YVL A.12, YVL B.3) read the suite's own records — "
                 "the claims they test are claims about this "
                 "battery suite's evidence, which is what those "
                 "standards' conversions specify.")
    lines.append("")
    lines.append("## Honest limits")
    lines.append("")
    lines.append("- 0-D energy-balance model, not MHD; the axioms are "
                 "Chris's mathematics, applied consistently.")
    lines.append("- The daemon generates a waveform and numbers, not "
                 "a physical field; no real-world efficacy is claimed.")
    lines.append("- Probabilities are ensemble fractions at the "
                 "recorded resolution (30 members per baseline), "
                 "never rounded up into a standard's band or class.")
    lines.append("- The 500-case catalogue is 72 named real designs "
                 "plus 428 parameterised variants (labelled as such, "
                 "seed 528).")
    with open(os.path.join(RESULTS, "REPORT-batteries.md"), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    sys.exit(main())
