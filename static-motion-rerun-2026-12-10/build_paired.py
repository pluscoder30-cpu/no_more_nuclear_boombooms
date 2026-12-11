"""Build the paired register and summary for the AEGIS STATIC|MOTION
rerun (2026-12-10) from results/motion/battery-results.csv and
results/static/battery-results.csv.

One row per test (1,741), keyed by test_id, in motion-run order.
The B54 exception: the static run of battery B54 (IEC 62705) raised
(TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
— the battery slices p_out at crossing_step + 528, and crossing_step
is None in the static form because coherence, held at C0, never
crosses the threshold). run_batteries recorded one exception record
(B54-T001, "battery execution", FAIL/raised) and the battery's
remaining two tests never ran. In this register all three B54 rows
carry static_result FAIL with the exception stated in static_actual
— the exception is recorded, not forced into a verdict the static
form never produced on the merits.
"""
import csv
import json
import os
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
MOTION = os.path.join(HERE, "results", "motion", "battery-results.csv")
STATIC = os.path.join(HERE, "results", "static", "battery-results.csv")
OUT_CSV = os.path.join(HERE, "results", "paired-register.csv")
OUT_JSON = os.path.join(HERE, "results", "summary.json")

B54_EXCEPTION = (
    "BATTERY EXCEPTION (static form): battery B54 raised "
    "TypeError: unsupported operand type(s) for +: 'NoneType' and "
    "'int' — crossing_step is None because static coherence (C0) "
    "never crosses the threshold; no static verdict on the merits"
)


def load(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def main():
    motion = load(MOTION)
    static_rows = load(STATIC)
    static = {r["test_id"]: r for r in static_rows}
    motion_fails = [r["test_id"] for r in motion if r["result"] == "FAIL"]
    fail77 = set(motion_fails)
    assert len(motion) == 1741 and len(fail77) == 77

    fields = ["battery", "standard", "test_id", "test", "case",
              "setting", "expected", "static_actual", "static_result",
              "motion_actual", "motion_result", "difference_class",
              "is_motion_fail_77"]
    paired = []
    classes = Counter()
    per_battery = OrderedDict()
    static_pass = static_fail = 0
    for m in motion:
        tid = m["test_id"]
        s = static.get(tid)
        if m["battery"] == "B54":
            s_actual, s_result = B54_EXCEPTION, "FAIL"
        elif s is None:
            s_actual, s_result = "NO STATIC RECORD", "FAIL"
        else:
            s_actual, s_result = s["actual"], s["result"]
        if s_result == "PASS":
            static_pass += 1
        else:
            static_fail += 1
        if s_result == "PASS" and m["result"] == "PASS":
            cls = "BOTH PASS"
        elif s_result == "FAIL" and m["result"] == "FAIL":
            cls = "BOTH FAIL"
        elif s_result == "FAIL":
            cls = "STATIC ONLY FAIL"
        else:
            cls = "MOTION ONLY FAIL"
        classes[cls] += 1
        pb = per_battery.setdefault(m["battery"], {
            "standard": m["standard"], "tests": 0,
            "static_pass": 0, "static_fail": 0,
            "motion_pass": 0, "motion_fail": 0})
        pb["tests"] += 1
        pb["static_pass" if s_result == "PASS" else "static_fail"] += 1
        pb["motion_pass" if m["result"] == "PASS" else "motion_fail"] += 1
        paired.append({
            "battery": m["battery"], "standard": m["standard"],
            "test_id": tid, "test": m["test"], "case": m["case"],
            "setting": m["setting"], "expected": m["expected"],
            "static_actual": s_actual, "static_result": s_result,
            "motion_actual": m["actual"], "motion_result": m["result"],
            "difference_class": cls,
            "is_motion_fail_77": str(tid in fail77).lower(),
        })

    with open(OUT_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(paired)

    f77 = [p for p in paired if p["is_motion_fail_77"] == "true"]
    summary = {
        "suite": "AEGIS corporate battery suite (src/run_batteries.py + "
                 "src/batteries.py), STATIC|MOTION paired rerun, "
                 "2026-12-10",
        "threshold": 0.5618,
        "motion": {
            "tests": len(motion),
            "pass": sum(1 for r in motion if r["result"] == "PASS"),
            "fail": sum(1 for r in motion if r["result"] == "FAIL"),
            "batteries": 92,
            "verification_against_standing_register": (
                "results/motion/battery-results.csv is row-for-row "
                "identical to the standing results/battery-results.csv "
                "(all 1,741 rows, every field, same order); "
                "battery-summary.json identical to the standing summary; "
                "1,664 PASS / 77 FAIL reproduced exactly; zero differing "
                "rows"),
        },
        "static": {
            "records_produced_by_static_run": len(static_rows),
            "pass_in_static_run_records": sum(
                1 for r in static_rows if r["result"] == "PASS"),
            "fail_in_static_run_records": sum(
                1 for r in static_rows if r["result"] == "FAIL"),
            "batteries": 92,
            "paired_register_static_pass": static_pass,
            "paired_register_static_fail": static_fail,
            "note": ("Paired-register static totals count the three B54 "
                     "rows as FAIL (battery exception, recorded in the "
                     "register); the static run itself produced 1,739 "
                     "records (1,178 PASS / 561 FAIL) because B54 "
                     "contributed a single exception record instead of "
                     "its three tests."),
        },
        "difference_classes": dict(classes),
        "motion_fail_77": {
            "count": len(f77),
            "static_pass": sum(1 for p in f77
                               if p["static_result"] == "PASS"),
            "static_fail": sum(1 for p in f77
                               if p["static_result"] == "FAIL"),
            "test_ids": motion_fails,
        },
        "exceptions": [{
            "battery": "B54",
            "standard": "IEC 62705",
            "form": "static",
            "error": "TypeError: unsupported operand type(s) for +: "
                     "'NoneType' and 'int'",
            "cause": "b_iec62705 slices the output array at "
                     "crossing_step + 528; in the static form "
                     "crossing_step is None (coherence held at C0 "
                     "never crosses the 0.5618 threshold), so the "
                     "battery raises before adding any of its three "
                     "tests. run_batteries recorded one exception "
                     "record (B54-T001, 'battery execution', FAIL, "
                     "actual 'raised'). All three B54 rows are "
                     "carried in the paired register as static FAIL "
                     "with the exception stated in static_actual.",
            "tests_affected": ["B54-T001", "B54-T002", "B54-T003"],
        }],
        "per_battery": per_battery,
    }
    with open(OUT_JSON, "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps({"classes": dict(classes),
                      "static_paired": [static_pass, static_fail],
                      "f77_static": [summary["motion_fail_77"]["static_pass"],
                                     summary["motion_fail_77"]["static_fail"]]},
                     indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
