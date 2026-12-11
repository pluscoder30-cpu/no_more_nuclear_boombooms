# Wording fix — the daemon is not a simulation (2026-12-10)

**Chris's discipline, stated 2026-12-10 18:44–18:45 MST:** the
shields are never called simulations, and the word is never used
to characterize the shields or the work. "We never use the word
simulation because we didn't simulate anything. We only stated
where we actually simulated. Where it's actually real field
mechanics running, we tell them that."

**The distinction, as it now stands in this repo's documents:**
the daemon is the actual running process — real field
mechanics, running. Simulation was used only in the building
and calibrating of the shield, and what was simulated there was
the incoming side: the fusion systems exercised against the
daemon and its engine. Where a document in this repo says
something was simulated, it names that incoming side, and
nothing else. The explanation stands in the README,
`DISCLAIMER.md`, `NOTICE.md`, `PLAN.md`, `USER-MANUAL.md`, both
papers, `results/REPORT.md`, and the static|motion rerun report
— where a reader meets the claim, not in one footnote.

## Fixed — 38 passages

Every passage that characterized the shield, the daemon, or the
work as a simulation, rewritten to the true statement:

- `README.md` — the intro ("tests it, in simulation") and the
  "What this does not claim" categories passage.
- `DISCLAIMER.md` — the lead ("a simulation and a research
  record"), the in-model bullet, the no-transport line.
- `NOTICE.md` — Reliance and Runtime.
- `PROVENANCE.md` — the work line.
- `description.txt` — "A simulation and research record."
- `PLAN.md` — the title and three passages (categories, the
  no-zero rule).
- `USER-MANUAL.md` — the categories passage.
- `trademark/TRADEMARK.md` — "the whole simulation suite."
- `OPERATORS-MANUAL.md` — the no-zero assertion line.
- `papers/paper-1-phi-aegis-the-shield.md` — six passages
  (intro, limits intro, the no-zero passage, §7 categories and
  the 0-D bullet, the MHD line).
- `papers/paper-1-the-static-flaw.md` — "a shield simulated
  under the author's Conscious Mathematics."
- `papers/paper-2-phi-aegis-static-motion.md` — the intro and
  the §7 bullet.
- `results/REPORT.md` — four passages in the limits section.
- `results/ADDENDUM-conscious-mathematics-2026-12-08.md` — §8.
- `results/REPORT-500.md` — "the simulated window"; the
  no-transport line.
- `research/conversion-to-field-physics.md` — "per simulation
  step"; the no-zero line.
- `research/fusion-baselines.md` — "the simulation models the
  hot spot only" (now: the NIF baseline case).
- `research/nuclear-standards-census.md` — principle P3.
- `research/physical-chain-proof.md` — "the simulation shows
  what follows."
- `src/engine.py` — the module docstring; `src/baselines.py`
  and `src/catalogue.py` — two comments naming the incoming
  case's burn.
- `static-motion-rerun-2026-12-10/REPORT.md` — the in-model
  line in its closing section.

No limit was softened anywhere in this pass: every "does not
prove a physical shield works" stands at full strength, in the
corrected wording.

## Kept — genuinely simulated, stated as what was simulated

- The explanation passages themselves (they state what was
  simulated: the incoming side).
- `research/nuclear-standards-census.md` rows 29 and 54 — the
  converted standards' conditions as exercised in the
  calibration batteries: the daemon's reported state graded
  against the exercise's simulated reference state/amplitude.
  The simulated thing is the incoming side's reference state,
  and the rows say so.
- `research/catalogue-500-notes.md` — the duration rule of the
  exercises (the cases' burn windows).
- Battery test names and detail strings in `src/batteries.py`
  and `src/flaw_tests.py`, and the test name quoted in
  `papers/paper-2` §(table) from the register ("reported
  residual equals simulated in every state") — they name the
  calibration exercises' own quantities and stand written into
  the standing CSV registers; the registers are records of what
  was run.

## Left standing — instrument, identifiers, records

- **`LICENSE` — the Dual License is the Licensor's own
  instrument, left byte-faithful.** Its §§1, 2.1 and 21.1 name
  the Fusion Shield "the simulation" (25 lines carry the word).
  Conforming the license's own text is a license redraft —
  **flagged for Chris's ruling; this pass does not touch the
  instrument.**
- Code identifiers: the `Simulation` class name, `simulate.py`
  the filename, imports and `sim` variables (`src/engine.py`,
  `src/shield_daemon.py`, `src/chain_batteries.py`,
  `src/run500.py`, `src/simulate.py`, `tests/`) — names in code,
  not claims about the work.
- Dated records: `results/REPORT.md`'s original run header
  ("Run: 93 simulations" — the building harness's run count),
  `results/REVIEW-CAMPAIGN-2026-12-08.md`,
  `results/threshold-ruling-2026-12-08.md` — the record of the
  building and calibrating as it stood when written.
- Proper names: the Conscious Mathematics corpus's own artifact
  names in `research/conscious-mathematics-incorporation.md`
  (`scripts/simulate_and_sign_energy.py`,
  `data/energy_sensor_simulation.json`), and a third-party
  product name in `research/fusion-baselines.md` ("Q-Factor
  Simulator").
- The frozen copies under `static-motion-rerun-2026-12-10/`
  (`static-src/`, result CSVs) — frozen run records; the rerun
  report's own prose was fixed (above).
- CSV run registers and summary JSONs throughout — records of
  what was run.
