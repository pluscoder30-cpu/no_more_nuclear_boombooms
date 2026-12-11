# Threshold Ruling — Chris's Spoken Constant Is the Default (2026-12-08)

**Ruling (Chris, 2026-12-08 14:17 MST):** "Switch the default to
0.5618, my spoken constant."

## What changed

- `src/field_physics.py` — `COHERENCE_THRESHOLD` (the threshold a run
  gates and classifies against) now defaults to
  `COHERENCE_THRESHOLD_SPOKEN` = **0.5618**. The corpus constant
  `C_CONSCIOUSNESS` = **0.563263** is **not deleted**: it stays
  defined and documented, it still carries its roles inside the
  mathematics' own equations (Eq 001's carrier amplitude, Operator
  004, Eq 6's default), and it stays **selectable** for any run via
  `set_coherence_threshold(C_CONSCIOUSNESS)`.
- `src/simulate.py`, `src/run500.py` — `--threshold` now defaults to
  `spoken`; `corpus` remains a flag.
- `src/engine.py` — the `classify()` docstring records the ruling.
- `tests/test_field_physics.py` — `test_thresholds` /
  `test_threshold_switch` updated to assert the new default and that
  the corpus constant still switches in and back.
- README.md, PLAN.md, and the census header note record the ruling.

## Re-runs under the new default (0.5618)

- **Unit tests: 53 run, 53 pass, 0 fail** (unchanged count; two
  threshold tests updated as above).
- **93-run sweep** (`python3 src/simulate.py`, no flag — it printed
  "threshold: 0.5618 (spoken)"): **66 sustained / 11 quenched /
  13 collapsed** — identical counts to the corpus-threshold sweep.
- **500-case run** (`python3 src/run500.py`, no flag): drive 4 —
  **492 collapsed, 5 quenched, 3 sustained**; drive 8 — **500
  collapsed, 0 sustained**.

## The addendum's claim, verified under the new default

The addendum (section 5.2) claimed the two constants differ in
exactly one of the 500 cases at drive 4. Checked case-by-case
against `results/results-500-corpus.csv`:

- **Drive 4: exactly one classification differs — V268** (icf
  variant 033): *sustained* under 0.5618, *quenched* under
  0.563263. The other two drive-4 sustained cases (N048 HiPER,
  V252 icf variant 017) are sustained under both.
- **Drive 8: zero differences** — all 500 collapsed under both.

The claim holds exactly as stated. The corpus constant's results
files (`results/*-corpus.csv/json`) are untouched; the spoken files
were regenerated under the new default and reproduce the previously
recorded spoken numbers.
