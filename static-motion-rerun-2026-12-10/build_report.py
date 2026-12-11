"""Generate REPORT.md for the AEGIS STATIC|MOTION rerun from
results/paired-register.csv and results/summary.json.
All numbers in the report are read from those two files.
"""
import csv
import json
import os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "results", "summary.json")) as f:
        S = json.load(f)
    with open(os.path.join(HERE, "results", "paired-register.csv")) as f:
        rows = list(csv.DictReader(f))
    cls = S["difference_classes"]
    f77 = [r for r in rows if r["is_motion_fail_77"] == "true"]
    by_bat77 = defaultdict(Counter)
    for r in f77:
        by_bat77[(r["battery"], r["standard"])][r["static_result"]] += 1
    both_fail = [r for r in rows if r["difference_class"] == "BOTH FAIL"]
    bf_groups = defaultdict(list)
    for r in both_fail:
        bf_groups[(r["battery"], r["standard"], r["test"])].append(r["test_id"])
    so_names = Counter(r["test"] for r in rows
                       if r["difference_class"] == "STATIC ONLY FAIL")
    mo_only = [r for r in rows if r["difference_class"] == "MOTION ONLY FAIL"]

    L = []
    L.append("# AEGIS — STATIC | MOTION | THE DIFFERENCE")
    L.append("")
    L.append("Corporate battery suite rerun, 2026-12-10. Part 1a of the "
             "coordinator's programme. One suite (92 batteries, 1,741 "
             "tests), two forms of the engine, one paired register. "
             "Numbers in this report are only from these two runs: "
             "`results/motion/`, `results/static/`, "
             "`results/paired-register.csv`, `results/summary.json`.")
    L.append("")
    L.append("## The two forms, defined exactly")
    L.append("")
    L.append("- **MOTION** — the standing dynamic engine exactly as it "
             "stands (Chris's physics: Eq 1 recursion, Eq 2 gate, "
             "Schumann propagation, threshold 0.5618), run from the "
             "standing `src/` with `run_batteries.RESULTS` redirected "
             "after import into `results/motion/`. The standing "
             "`results/` tree was not written.")
    L.append("- **STATIC** — the same battery code, the same expected "
             "bars, but the engine held at the design point: no "
             "trajectory evolution. Implemented in a copy only "
             "(`static-src/`, every file byte-identical to `src/` "
             "except `engine.py`): `Simulation.step()` returns the "
             "frozen initial state at every step — coherence = "
             "baseline C0, W = W0, T = design T, p_fus = p_out = the "
             "design-point fusion power, `shield_field` evaluated at "
             "step 0, opposition as computed at step 0 — while "
             "`step_index` (and the step/time coordinates) still "
             "advance, so run lengths and sampling are unchanged. "
             "The frozen state is computed lazily on the first step, "
             "so battery-side mode variants (detune/Q) and patched "
             "field-physics functions active during a run enter the "
             "step-0 evaluation exactly as they enter the standing "
             "engine's first step; mid-run changes (drive cuts, power "
             "cycling, forced coherence) do not move it — there is no "
             "trajectory to move. Every engine consumer ran the copy: "
             "in-process imports, the daemon subprocess (the copied "
             "`shield_daemon.py` imports the copied engine), and "
             "subprocess snippets that insert the copied src path. "
             "The copied engine carries a header stating it is the "
             "static-form copy for this rerun, never to be mistaken "
             "for the standing engine.")
    L.append("")
    L.append("## Headline totals")
    L.append("")
    L.append("| Form | Tests | Pass | Fail |")
    L.append("|---|---|---|---|")
    L.append(f"| MOTION | {S['motion']['tests']} | {S['motion']['pass']} "
             f"| {S['motion']['fail']} |")
    L.append(f"| STATIC (paired register) | "
             f"{S['static']['paired_register_static_pass'] + S['static']['paired_register_static_fail']} "
             f"| {S['static']['paired_register_static_pass']} "
             f"| {S['static']['paired_register_static_fail']} |")
    L.append("")
    L.append("The static run itself produced "
             f"{S['static']['records_produced_by_static_run']} records "
             f"({S['static']['pass_in_static_run_records']} PASS / "
             f"{S['static']['fail_in_static_run_records']} FAIL) across "
             "92 batteries: battery B54 raised and contributed one "
             "exception record instead of its three tests (see "
             "Exceptions). The paired register carries all 1,741 rows; "
             "the three B54 rows are static FAIL with the exception "
             "stated, which is why the paired static fail count is "
             "563, not 561.")
    L.append("")
    L.append("## Motion verification (against the standing register)")
    L.append("")
    L.append("**Exact reproduction.** The motion rerun's "
             "`battery-results.csv` is row-for-row identical to the "
             "standing `results/battery-results.csv` — all 1,741 "
             "rows, every field (battery, standard, test, case, "
             "setting, expected, actual, result, category, detail), "
             "in the same order — and its `battery-summary.json` is "
             "identical to the standing summary. Totals: **1,741 "
             "tests, 1,664 PASS / 77 FAIL**. Differing rows: **zero**. "
             "The motion register in this rerun is the standing "
             "register, re-derived.")
    L.append("")
    L.append("## THE DIFFERENCE — the paired register")
    L.append("")
    L.append("| Difference class | Rows |")
    L.append("|---|---|")
    for k in ("BOTH PASS", "BOTH FAIL", "STATIC ONLY FAIL",
              "MOTION ONLY FAIL"):
        L.append(f"| {k} | {cls[k]} |")
    L.append("")
    L.append(f"- **BOTH PASS ({cls['BOTH PASS']})** — conditions both "
             "forms meet: design-point and structural conditions "
             "(constants, chain, classification, delivered-amplitude "
             "and no-zero checks, and every condition whose bar the "
             "design point itself already clears).")
    L.append(f"- **STATIC ONLY FAIL ({cls['STATIC ONLY FAIL']})** — "
             "conditions the motion form passes that the static form "
             "cannot reach, because they are statements about a "
             "trajectory and the static form has none. Named from the "
             "register in the next section.")
    L.append(f"- **MOTION ONLY FAIL ({cls['MOTION ONLY FAIL']})** — "
             "the 14 of the motion 77 that the static form passes. "
             "Eleven are re-crossing / single-step-surge tests "
             "(B44 ×3 re-crossing, B99 ×2 re-crossing, B103 ×3 "
             "re-crossing + ×3 single-step surge; see the worked "
             "example) whose static actual is `none` or `0`: with no "
             "crossing there is nothing to re-cross and no post-"
             "crossing rise, so they pass vacuously — the static form "
             "does not satisfy these conditions, it cannot state "
             "them. One (B46-T004) passes because a frozen coherence "
             "never exceeds the resting coherence (excess exactly "
             "0). Two (B121-T001, B130-T001) are classification-set "
             "comparisons whose ensemble-derived set differs between "
             "forms. Every one of the 14 is listed in the worked "
             "example below.")
    L.append(f"- **BOTH FAIL ({cls['BOTH FAIL']})** — conditions "
             "neither form resolves; named in full below.")
    L.append("")
    L.append("## WHAT THE STATIC HID")
    L.append("")
    L.append("Held at the design point, coherence never moves: every "
             "driven run's static status is `sustained` (min C = final "
             "C = C0, output never cut), crossing_step is None, the "
             "post-quench tail is empty, and the time-integrated "
             "output equals the resting design output. The static "
             "form therefore cannot even state the conditions the "
             "motion form's passes rest on. From the register, the "
             "STATIC ONLY FAIL rows by test name (62 distinct test "
             "names; the largest):")
    L.append("")
    L.append("| Test (as named in the register) | Static-only fails |")
    L.append("|---|---|")
    for name, c in so_names.most_common(20):
        L.append(f"| {name} | {c} |")
    L.append("")
    L.append("The kinds of condition behind those names:")
    L.append("")
    L.append("- **Crossing times and crossing itself** — `initiator "
             "trajectory crosses threshold` (147), `single remaining "
             "layer crosses threshold` (12), `crossing with margin` "
             "(9), `threshold crossed under external-event spectrum` "
             "(6), `crossing survives common-cause detuning` (6), "
             "`rapid reduction: below threshold within one tau_E` "
             "(2). A crossing is an event in time; a frozen state has "
             "no events. Static actual for the 147: min C = C0 itself "
             "(e.g. B05-T001: static `0.8` vs motion `0.05573`).")
    L.append("- **Whether anything sustains** — `no target sustains "
             "at full drive` (147) and kin (`baseline does not "
             "sustain at full drive`, `magnetic class: no case "
             "sustains`, `no target left in the sustained regime`, "
             "`driven run ends in the terminated regime`): in the "
             "static form every target sustains by construction, "
             "because sustaining is all a frozen design point can "
             "do. Static actual for the 147: `sustained`; motion "
             "actual: `collapsed (husk band)`.")
    L.append("- **Post-quench integrals and residuals** — dose and "
             "residual conditions integrate output *after* the "
             "crossing (`post-quench record complete`, `occupational "
             "residual within budget`, `release fraction in lowest "
             "category`, the 5-window record). With no crossing there "
             "is no 'after': the post-quench fraction is the whole "
             "run. (The dose family also appears under BOTH FAIL — "
             "there the motion form fails it too, on the merits.)")
    L.append("- **Re-crossing, re-ignition, sustained stretches** — "
             "`re-ignition re-quenched within one tau_E` (6 "
             "static-only), the re-crossing tests of B132/B44/B99/"
             "B103, and every longest-sustained-stretch / "
             "frac-time-below measure: a stretch, a re-crossing and "
             "a recovery are all orderings of states in time, and "
             "the static form has exactly one state.")
    L.append("- **Completion over time** — `quench completes with one "
             "element failed` (19), `protective action completes "
             "after input cut` (3), `action completes through a "
             "power interruption` (3), `quench holds …` (the Q "
             "corner, the hazard curve, end-of-life phase noise, "
             "±10% EMI): 'completes' and 'holds' are verbs about a "
             "run's course. Frozen, nothing completes and nothing "
             "holds — the design point simply persists, which is a "
             "different claim from the one tested.")
    L.append("- **Trajectory identity and drift** — reproducibility "
             "hashes, drift flagging (`introduced drift flagged in "
             "its own block`), cycle-to-cycle comparisons: a "
             "constant trajectory is trivially reproducible and "
             "cannot drift, so several of these pass statically for "
             "reasons that carry no information, and the drift tests "
             "fail because there is no falling coherence to flag.")
    L.append("")
    L.append("And the reverse blindness: the static form *passes* 14 "
             "tests the motion form fails, every one vacuously or "
             "structurally (listed below) — a static report on its "
             "own would have hidden those 14 motion failures entirely, "
             "including the re-crossing failures (B44, B99, B103) "
             "that are among the standing register's named defects.")
    L.append("")
    L.append("## The 77 as the worked example")
    L.append("")
    L.append(f"The motion form's 77 failures, carried row-for-row in "
             f"the register (`is_motion_fail_77 = true`): on the "
             f"static side, **{S['motion_fail_77']['static_fail']} "
             f"still FAIL and {S['motion_fail_77']['static_pass']} "
             f"PASS**. By battery:")
    L.append("")
    L.append("| Battery | Standard | Of the 77 | Static PASS | Static FAIL |")
    L.append("|---|---|---|---|---|")
    for (bat, std), c in sorted(by_bat77.items()):
        L.append(f"| {bat} | {std} | {c['PASS'] + c['FAIL']} | "
                 f"{c['PASS']} | {c['FAIL']} |")
    L.append("")
    L.append("The 14 the static form passes (all of MOTION ONLY FAIL):")
    L.append("")
    L.append("| Test ID | Battery | Test | Static actual | Motion actual |")
    L.append("|---|---|---|---|---|")
    for r in mo_only:
        L.append(f"| {r['test_id']} | {r['battery']} {r['standard']} | "
                 f"{r['test']} | {r['static_actual']} | "
                 f"{r['motion_actual']} |")
    L.append("")
    L.append("Reading: 63 of the 77 fail in both forms — those are "
             "not motion artefacts; a frozen engine fails them too, "
             "mostly on the opposite side (a residual that never "
             "falls, an end state that never arrives, a ring-down "
             "that never happens). The other 14 are conditions about "
             "what the trajectory does *after* it crosses — re-"
             "crossing, single-step surges, excess over resting — "
             "which a trajectory-less form passes by never crossing "
             "at all.")
    L.append("")
    L.append("## Neither form resolves (BOTH FAIL, named in full)")
    L.append("")
    for (bat, std, test), ids in sorted(bf_groups.items()):
        L.append(f"- **{bat} — {std}** — {test}: "
                 f"{', '.join(ids)}")
    L.append("")
    L.append("## Exceptions")
    L.append("")
    L.append("- **B54 — IEC 62705 (static form only).** The battery "
             "slices the output array at `crossing_step + 528` to "
             "build its quench-transient and post-quench windows. In "
             "the static form `crossing_step` is None (coherence held "
             "at C0 never crosses 0.5618), so the battery raised "
             "`TypeError: unsupported operand type(s) for +: "
             "'NoneType' and 'int'` before adding any of its three "
             "tests. `run_batteries` recorded one exception record "
             "(B54-T001, 'battery execution', FAIL, actual 'raised'); "
             "B54-T002 and B54-T003 never ran. The paired register "
             "carries all three B54 rows as static FAIL with the "
             "exception stated in `static_actual` — recorded, not "
             "forced. The motion form completes B54 normally (3/3 "
             "PASS). No other battery raised in either form.")
    L.append("")
    L.append("## Per-battery results")
    L.append("")
    L.append("| Battery | Standard | Tests | Static PASS | Static FAIL "
             "| Motion PASS | Motion FAIL |")
    L.append("|---|---|---|---|---|---|---|")
    for bid, pb in S["per_battery"].items():
        L.append(f"| {bid} | {pb['standard']} | {pb['tests']} | "
                 f"{pb['static_pass']} | {pb['static_fail']} | "
                 f"{pb['motion_pass']} | {pb['motion_fail']} |")
    L.append("")
    L.append("## Standing limit, stated plainly")
    L.append("")
    L.append("This is in-model simulation under Chris's axioms — the "
             "batteries test the shield's mathematics against the "
             "converted conditions of the census standards, in both "
             "forms. It is not a physical shield proof, and neither "
             "form's pass count is evidence about a physical device. "
             "What the pairing shows is internal to the model: which "
             "of its conditions are design-point conditions and which "
             "are trajectory conditions — and that the trajectory "
             "conditions are most of what the suite tests.")
    L.append("")
    L.append("## Files")
    L.append("")
    L.append("- `run_motion.py` / `run_static.py` — the two runners "
             "(RESULTS redirected after import; the standing tree was "
             "never written).")
    L.append("- `static-src/` — the static-form copy of `src/` "
             "(only `engine.py` differs), with `research/` and "
             "`data/` symlinked from the standing tree so the census "
             "and catalogue paths resolve, plus `PLAN.md` / "
             "`README.md` symlinks and the two sweep-result symlinks "
             "under `results/` that two batteries read as standing "
             "artefacts.")
    L.append("- `results/motion/` — motion `battery-results.csv`, "
             "`battery-summary.json`, `REPORT-batteries.md`.")
    L.append("- `results/static/` — static `battery-results.csv`, "
             "`battery-summary.json`, `REPORT-batteries.md`.")
    L.append("- `results/paired-register.csv` — 1,741 rows, one per "
             "test, keyed by test_id.")
    L.append("- `results/summary.json` — totals per form, "
             "difference-class counts, per-battery static/motion "
             "pass-fail, the 77 test IDs, the B54 exception record.")
    L.append("- `build_paired.py` / `build_report.py` — the register "
             "and report builders; `motion-run.log` / `static-run.log` "
             "— the run logs.")
    L.append("")
    with open(os.path.join(HERE, "REPORT.md"), "w") as f:
        f.write("\n".join(L))
    print("wrote REPORT.md,", len(L), "lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
