# Operator's Manual — the Fusion Shield

**PHI AEGIS™** — the Schumann Coherence Shield · **No More Nuclear Boom Booms™**
Chris Ayotte, Galactic Phi Federation — livingphiphysics.com · 2026-12-08

This manual covers running the system as it exists in `src/` —
the daemon, the sweep, the 500-case run, the batteries, and the
flaw tests — and reading what they produce. Every command below is
as the code defines it. For what the system *is*, read the README's
"How the system works"; for what may be relied on, read
`DISCLAIMER.md` first.

**Requirements:** Python 3, numpy. Run everything from the project
root.

---

## 1. The daemon

The daemon is the deliverable program. It generates the shield
waveform and holds it against one target baseline continuously,
until stopped.

```bash
# Standard run — ITER-class target, mode 1, drive 4, until stopped:
python3 src/shield_daemon.py --target iter --mode 1 --drive 4

# Bounded run (smoke test / batch) — stops after 1056 steps:
python3 src/shield_daemon.py --target sparc --mode 1 --drive 8 --steps 1056
```

| Flag | Values | Default | Meaning |
|---|---|---|---|
| `--target` | `iter` · `sparc` · `nif` | `iter` | the baseline plasma the shield is held against |
| `--mode` | 1–5 | 1 | the Schumann mode the shield is driven on |
| `--drive` | any float | 4.0 | CPU drive amplitude; delivered at the cavity = drive × PHI⁹ (≈ 76.0132) × the mode's relative amplitude |
| `--steps` | integer | 0 | stop after N steps; **0 = run until signalled** (the normal mode) |
| `--status-every` | integer | 528 | print a status line every N steps — 528 steps is one field-clock second |

**Stopping.** Ctrl-C or SIGTERM. The daemon catches both, finishes
the current step, and prints its closing line
(`shield daemon stopped cleanly at step N: …`). If it is signalled
before the first step it says so. There is no kill-state and no
"off" flag: stopping the process is the only stop, and the model's
resting state (below) is a harness setting, not a daemon switch.

**The startup banner** prints, in order: the target's name; the
propagation chain with the ladder factor (PHI⁹ = 76.0132); the
shield line — mode number and frequency, CPU drive, and the
delivered amplitude for that mode; the inherence line — shield
inherence vs plasma inherence and their ratio; and the target's
starting coherence C0 against the threshold (0.5618) and the husk
band (< 0.3642). Read the inherence line first: if the ratio is not
overwhelmingly in the shield's favour, the setting is wrong for the
target.

**The status line**, every 528 steps — this one verbatim from a
recorded run (`--target sparc --mode 1 --drive 8 --steps 1056`):

```
  step    1056  t=1.249 s  delivered field 1155.0938  target coherence 0.3072  T 1.954 keV  P_out 1.049 MW
```

- `step` — engine steps since start. A full baseline window is
  4,224 steps (528 × 8); an unbounded daemon keeps stepping past
  the window until signalled.
- `t=` — seconds into the target's burn window (ITER-class 10 s,
  SPARC-class 5 s, NIF-class 2×10⁻¹⁰ s — NIF times print in
  scientific notation; that is the shot's real timescale).
- `delivered field` — the shield waveform's current value at the
  cavity (ladder-delivered, mode-weighted, amplified through the
  shield's own coherence by Operator 004). It oscillates; it is
  never zero.
- `target coherence` — the number the whole system turns on. Above
  **0.5618** the burn holds; below it, quenched; below **0.3642**,
  collapsed into the husk band.
- `T` / `P_out` — the target's temperature and fusion output as the
  coherence gate closes on its confinement.

## 2. Choosing modes and drives

| Mode | Frequency | Relative amplitude | Cavity Q |
|---|---|---|---|
| 1 | 7.83 Hz | 1.00 | 4.7 |
| 2 | 14.3 Hz | 0.45 | 5.1 |
| 3 | 20.8 Hz | 0.22 | 5.4 |
| 4 | 27.3 Hz | 0.11 | 5.6 |
| 5 | 33.8 Hz | 0.06 | 5.8 |

Delivered amplitude scales with the mode's relative amplitude, so
higher modes deliver proportionally less cancellation: in the
record, modes 1–3 cross the threshold on every baseline, and no
single higher mode collapses every baseline (the B10 battery
finding, `results/REPORT-batteries.md`). Mode 1 at drive 4 quenches
the ITER-class baseline; drive 8 collapses all three baselines and,
in the 500-case run, all 500 cases. Drive is the operator's one
strength control — there is no other gain knob, by design.

**The resting state** is not a daemon setting. In the sweep and the
500-case run, "resting" is a run with no mode selected: the drive
falls to the resting waveform, φ⁻¹ ≈ 0.618 — a running CPU at rest,
the cavity never silent. That is the project's "off", and it is not
zero: the resting field alone quenches 444 of the 500 catalogue
cases (flaw test FT2). Do not look for an off switch; the physics
does not contain one.

## 3. The sweep

Shield vs the three baselines — resting state plus modes 1–5 ×
drives {0.25 … 8}:

```bash
python3 src/simulate.py                      # spoken threshold (default)
python3 src/simulate.py --threshold corpus   # the mathematics' constant
python3 src/simulate.py --out PATH           # override the output file
```

The first line printed is the threshold in force
(`threshold: 0.5618 (spoken)`). Output lands in
`results/sweep-results-spoken.csv` or
`results/sweep-results-corpus.csv` — the file name carries the
threshold, so the two records never overwrite each other.

## 4. The 500-case catalogue and run

```bash
# (Re)generate the catalogue — 72 named + 428 variants, seed 528:
python3 src/catalogue.py            # writes data/cases-500.csv

# Run every case (resting / mode 1 drive 4 / mode 1 drive 8):
python3 src/run500.py                          # spoken (default)
python3 src/run500.py --threshold corpus
python3 src/run500.py --limit 25               # first 25 cases only (smoke)
python3 src/run500.py --out PATH --summary-out PATH
```

Progress prints every 25 cases. Outputs:
`results/results-500-<threshold>.csv` and
`results/summary-500-<threshold>.json`, with per-case status at
drive 4 and drive 8 and tallies by device class. Current record
(spoken): drive 4 — 492 collapsed / 5 quenched / 3 sustained;
drive 8 — **500 collapsed**.

## 5. The batteries

Three battery suites, all run with no arguments, all writing their
own results and reports:

```bash
python3 src/run_batteries.py         # the corporate test batteries
python3 src/run_chain_batteries.py   # the chain batteries
python3 src/run_flaw_tests.py        # the flaw tests
```

- **Corporate batteries** — one battery per convertible standard
  from the census (92 batteries). Writes `results/battery-results.csv`
  (every test named, pass/fail), `results/battery-summary.json`,
  and `results/REPORT-batteries.md`. Record: **1,741 tests, 1,664
  pass, 77 scored fail** — the 77 are the static form's scores
  against the trajectory, named in the report with the model's
  reasons and read there STATIC | MOTION | WHAT THE STATIC HID
  (see §7). Exit code 2 with a
  `REGISTRY/CENSUS MISMATCH` message means the battery registry and
  the census disagree — an operator-side defect: the two must be
  edited together, never one alone.
- **Chain batteries** — the daemon-side verification of the
  propagation chain: spectral (the waveform sits where the
  equations put it), continuity (253,440 engine steps, no gaps, no
  zeros; the daemon reports on exact 528-step intervals and shuts
  down cleanly on SIGTERM), and ladder arithmetic (drive maps to
  delivered amplitude exactly as PHI⁹ writes it). **118 checks, 118
  pass.** Writes `results/chain-battery-results.csv`,
  `results/chain-battery-summary.json`, `results/REPORT-chain-batteries.md`.
- **Flaw tests** — the batteries against the static certification
  framework (FT1–FT5). Writes `results/flaw-test-results.csv` and
  `results/flaw-test-summary.json`; the narrative is
  `results/REPORT-flaw-tests.md`. **Read the polarity correctly:**
  in this suite PASS means the static framework's expectation held
  and FAIL means it failed — 445 held / 1,119 failed is the
  demonstration working, not a broken run.

## 6. The unit tests

```bash
python3 -m unittest discover -s tests -v
```

65 tests: constants, the waveform, inherence, the control runs,
determinism — and the no-zero assertion, which checks that no
simulated quantity ever equals exactly 0.0 across a full run. A
failure here is a defect in the build, full stop; do not run the
suites over a failing unit suite.

## 7. Reading results

Every driven run is classified against its baseline's resting run
(`src/engine.py`, `classify`):

- **collapsed (husk band)** — minimum coherence fell below
  **0.3642**. The burn is in the collapse band, oscillating at its
  waveform floor (φ⁻⁶ ≈ 0.0557) — never at zero.
- **quenched** — not collapsed, and either the mean coherence over
  the final third of the run is below the threshold in force, or
  the run's total fusion energy is less than half the resting run's.
- **sustained** — neither: coherence held at/above threshold and
  output kept.

**Thresholds.** The default is Chris's spoken constant **0.5618**
(his ruling, 2026-12-08). The corpus constant **0.563263** stays
selectable on the sweep and the 500-case run (`--threshold
corpus`); the batteries run at the spoken default. The two
constants were run side by side: they differ in exactly one of the
500 cases at drive 4 and in no sweep classification
(`results/threshold-ruling-2026-12-08.md`). When comparing two
result files, check the threshold in the file name and in the
summary JSON before comparing a single number.

**The batteries' 77 are the static form's scores, not the
shield's failures.** Each battery's condition was converted from
a static standard — a predicate on a state — and the register
scores the trajectory against it; where the score is fail, the
static form could not state what the trajectory did. The 77
cluster into recorded families — the post-quench residual (the
trajectory integral a state-score never counts) against the
tightest dose fractions, worst on NIF, whose shot completes
before a quench can land; weak single modes 4–5 asked to do
alone what the composed field does; re-crossing at marginal
settings (a collapsed state does not persist on the resting
field alone — the daemon must keep driving); the NIF ensemble
at drive ~4; the SSG-53 ring-down premise; the IEC 60671
surveillance predicate; the ENSI/YVL classification
disagreement. Each is written up in
`results/REPORT-batteries.md`, whose reading note (2026-12-10)
states the whole 77 in the form STATIC | MOTION | WHAT THE
STATIC HID. A battery that suddenly passes one of these has
changed the model, not fixed a bug — treat it as a defect until
the change is understood and recorded.

## 8. Troubleshooting — the recorded failure modes

| Symptom | What it is | Action |
|---|---|---|
| `REGISTRY/CENSUS MISMATCH`, exit 2 | battery registry and census edited out of step | reconcile `src/batteries.py` with `research/nuclear-standards-census.md`; re-run |
| Daemon prints "stopped before the first step" | signalled during startup | restart; no state was produced |
| A run's numbers differ from the recorded results | the tree changed, or the threshold differs | check the `threshold:` line and the file suffix first; if the tree changed, the difference is a defect to record — the recorded results are byte-reproducible from the clean tree (review campaign, nine of nine files) |
| NIF output all scientific notation, run over instantly | correct — the window is 2×10⁻¹⁰ s | none |
| Modes 4–5 don't quench ITER | the record, not a fault — relative amplitudes 0.11 / 0.06 deliver proportionally less | use mode 1–3, or raise drive |
| Flaw tests "fail" 1,119 of 1,564 | the suite's polarity (§5) — FAIL is the static framework failing | none |
| Coherence re-crosses the threshold after a crossing | recorded model behaviour at marginal settings (B99/B103/B132) | raise drive; keep the daemon driving — persistence is the daemon's, not the field's alone |

## 9. Record-keeping discipline

- **Results files are the record.** Suites write CSV + JSON +
  report under `results/`; nothing there is edited by hand. A
  correction lands as a new run and a written note (the FT4
  correction in `results/REPORT-flaw-tests.md` is the pattern), and
  a superseded record is kept and labelled, never rewritten — the
  pre-incorporation engine's numbers still stand in the README and
  `results/REPORT-500.md`, marked as its record.
- **Determinism is the integrity check.** The engine has no
  stochastic elements; re-running any suite from the clean tree
  reproduces its recorded files byte for byte. The review campaign
  verified nine of nine. A mismatch is a defect — stop and record
  it before trusting anything downstream.
- **Threshold discipline.** Every results file name and summary
  carries its threshold. The ruling that set the default is itself
  a record (`results/threshold-ruling-2026-12-08.md`); a future
  change of default is a new ruling, written the same way, never a
  silent edit to a constant.
- **Where the reports live:** `results/REPORT.md` (the sweep and
  the limits), `REPORT-500.md`, `REPORT-batteries.md`,
  `REPORT-chain-batteries.md`, `REPORT-flaw-tests.md`,
  `ADDENDUM-conscious-mathematics-2026-12-08.md` (the
  incorporation), `REVIEW-CAMPAIGN-2026-12-08.md` (the audit of
  all of it), and `PROVENANCE.md` (who, when, in what order).
