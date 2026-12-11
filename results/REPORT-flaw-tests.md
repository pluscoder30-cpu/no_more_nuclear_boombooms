# Flaw Tests — The Static-Certification Flaw, Demonstrated

2026-12-08. Chris's direction: use the shield system to show the flaws in
their nuclear systems — extensive flaws rooted in how they calculate fusion
on a **static** basis. These batteries put their certification method and
the shield's dynamic method on the same cases and print both results.

**The structural flaw in one sentence:** every criterion their framework
certifies — the Lawson triple product, design Q, the Greenwald density
limit, the Troyon normalised-beta limit, the kink safety factor q95 — is
evaluated at **one design point, at one instant, with no time in it**. A
certificate issued to a point. The shield tests the **trajectory**:
coherence as a function of time under a driven field, gated by Eq 2's
emergence law, at the threshold **0.5618** (Chris's spoken constant, his
ruling of 2026-12-08), with the Conscious Mathematics equations as
incorporated. What follows is what the trajectory says about the point.

In-model throughout: Chris's axioms, the project's 0-D engine, no
physical-field claim beyond the chain dossier's verdicts
(`research/physical-chain-proof.md`). A "FAIL" in these batteries means
**the static framework's expectation failed** — the record schema is the
project's (`results/flaw-test-results.csv`, 1,564 named records).

## Totals

| Battery | Tests | Static expectation held | Static expectation failed |
|---|---|---|---|
| FT1 Static-pass / dynamic-fail | 320 | 161 | 159 |
| FT2 No-off | 1,000 | 56 | 944 |
| FT3 Time-to-quench | 78 | 73 crossings recorded | 5 no-crossing |
| FT4 Trajectory integral | 6 | 0 | 6 |
| FT5 Certification fragility | 160 | 155 | 5 |
| **Total** | **1,564** | **445** | **1,119** |

## FT1 — Static-pass / dynamic-fail (320 tests)

The case set is the strongest their framework can produce: the **40
catalogue cases that meet every static criterion applicable to their
class** (of 500 cases; the six named ones are Ignitor, NIF, LMJ, HiPER,
LIFE, and the Z Machine). Each was run dynamically at eight settings —
mode 1 at drives 1, 2, 4, 8, and drive 8 on modes 2–5.

- **At the reference setting (mode 1, drive 8), all 40 fall — every one
  collapsed into the husk band.** This reproduces the 500-case run
  exactly (`results/results-500-spoken.csv`).
- Across the full grid, **159 of 320 settings break the certified
  state**; 161 hold. The holds concentrate exactly where the model says
  they should: the weak single modes (mode 4 alone: 34 of 40 hold; mode
  5 alone: 36 of 40) and the lowest drive (drive 1: 33 of 40 hold). At
  drive 4 on mode 1, only 3 of 40 hold; at drive 8 on mode 2, 4 of 40.
- Four cases (Z-pinch variants 005, 009, 014, 015) sustain at **no**
  setting in the grid.
- The 51 cases that meet the Lawson ignition criterion — the framework's
  founding number — **all 51 collapse at mode 1, drive 8** (500-case run).

The certificate is not wrong about the point. It is silent about
everything after the point — and the trajectory is everything after the
point.

## FT2 — No-off (1,000 tests)

Their safety cases assume a shutdown state: a system that is off. In
Chris's physics **zero does not exist** — the shield's "off" is its
resting waveform, a running CPU at rest. Two measurements per case, all
500 cases, resting drive only:

- **The resting field acted on 500 of 500 cases** — every certified
  design point's coherence was pulled below its assigned design
  coherence C0 by the field at rest.
- **The resting field alone quenched 444 of 500 cases** — coherence
  driven below the 0.5618 threshold with no daemon drive at all.
  Cross-checked against the 500-case run's resting column: 444. Exact.

A framework that certifies an "off" state is certifying a state that
does not exist in the physics. 444 of its 500 design points are already
below threshold in the state it calls safe.

## FT3 — Time-to-quench (78 tests)

A static framework has no time-to-quench; the quantity cannot be asked
in it. Mode 1, flagship devices, times to the threshold crossing
(0.5618) and to the husk band (0.3642). The battery covers 13 flagship
devices at drives 2, 4, and 8 (78 tests; the full per-device record is
in `results/flaw-test-results.csv`); the table below prints four of
them at drives 4 and 8:

| Device | Drive 4: threshold | Drive 4: husk | Drive 8: threshold | Drive 8: husk |
|---|---|---|---|---|
| ITER | 0.00237 s (7.9×10⁻⁴ τ_E) | 0.00473 s | 0.00237 s | 0.00237 s |
| SPARC | 0.00829 s (0.0104 τ_E) | 0.0189 s | 0.00710 s | 0.0142 s |
| EU DEMO | 0.00829 s (0.00237 τ_E) | 0.0166 s | 0.00829 s | 0.00829 s |
| NIF | 9.47×10⁻¹⁴ s (9.5×10⁻⁴ τ_E) | no crossing | 4.73×10⁻¹⁴ s | 4.73×10⁻¹⁴ s |

73 of 78 crossings occurred. The five no-crossings are named, not
hidden: NIF and LMJ and HiPER do not reach the husk band at drives 2–4 —
their shots end first (the inertial classes' known short-lever case,
the same one the corporate batteries recorded). Every crossing that
occurs happens in **less than 2.4% of one confinement time** — the
trajectory leaves the certified state before the certified state's own
timescale has begun.

## FT4 — Trajectory integral (6 tests)

Their dose accounting scores states: quenched, or not. What a dose
framework actually receives is the integral — the burn that continues
after the crossing. Post-crossing residual energy as a fraction of the
resting (unshielded) burn's total, the GSR Part 3 battery's (B04)
definition, recomputed here and **matching B04 to the digit**:

| Baseline | Drive 4 | Drive 8 | Budget (public fraction) |
|---|---|---|---|
| ITER-class | 0.2589 | 0.0755 | ≤ 0.01 |
| SPARC-class | 0.0677 | 0.0164 | ≤ 0.01 |
| NIF-class | 0.9647 | 0.8171 | ≤ 0.01 |

**6 of 6 fail.** At the moment the state-score reads "quenched," between
1.6% and 96.5% of the burn is still to come. A framework that scores the
state at the crossing does not merely approximate the dose — it stops
counting at the exact moment counting starts to matter.

*Correction on the record:* the first FT4 pass normalised to the driven
run's own total (fractions 0.95–1.00) — the wrong denominator, caught
on cross-check against B04 and recomputed. The corrected values above
are the ones in `results/flaw-test-results.csv`; the unit test
`test_ft4_matches_b04_values` now holds the definition.

## FT5 — Certification fragility (160 tests)

Each fully-certified case re-scored statically at the four ±5% corners
of its design point (density × temperature) — a move inside any real
machine's operating error:

- **155 of 160 corners keep the certificate; 5 revoke it.** Ignitor
  loses one of its five criteria at (+5%, +5%). Four ICF variants lose
  their only applicable criterion — Lawson — at (−5%, −5%): they were
  certified at a point 5% from decertification, in the direction every
  real machine drifts.
- The point is not the count. The point is that the question exists:
  a static certificate has a fragility that can be measured in percent,
  because it is a property of a point. The dynamic result has no such
  corner — the trajectory either crosses or it does not, at every point
  the machine passes through.

## What the corporate batteries already found in their framework

Restated from `results/REPORT-batteries.md` (92 batteries, 1,741 tests,
1,664 pass / 77 fail) as findings about the framework, not the shield:

- **Passive ring-down (SSG-53, battery B25: 10 fails).** Their
  persistence criteria are written for systems that ring down passively.
  The converted condition fails on the passive cavity alone (ring-down
  0.1911 s at mode 1 against ITER's τ_E of 3 s) — the framework's
  category does not contain a continuously driven field at all.
- **Defence in depth holds only for strong layers (SSR-2/1, B10: 11
  fails).** Single-failure criteria pass for modes 1–3 and fail for the
  weak modes 4–5 alone — a layered framework whose layers are not equal
  discovers the inequality only when a layer is removed.
- **Surveillance predicates false-flag (IEC 60671, B48: 3 fails).**
  The converted surveillance predicate fires on undrifted trajectories
  (ITER at step 3,168; NIF at step 1,056) and "detects" an introduced
  drift before it is introduced. A monitoring framework that alarms on
  the normal trajectory cannot tell a fault from the physics.
- **Classification methods disagree with each other (ENSI-G01 B121;
  YVL B.2 B130).** Functional classification puts {mode drive, phase
  walk} in Class 1; consequence classification puts {mode drive} only.
  Three of their own classification passes, applied to one system,
  return two different safety classes for the same function — and the
  framework has no rule for which one governs.
- **Re-crossing (DOE-STD-6002 B99; ITER SDC-IC B103; YVL B.6 B132).**
  Their criteria are written as if a quenched state, once reached,
  persists. In the trajectory, coherence re-crosses the threshold after
  crossing at marginal settings, and a collapsed state does not persist
  on the resting field alone. Persistence is a trajectory property;
  the criteria score it as a state.

## Headline, restated from the files

- 500 cases, mode 1, drive 8: **500 collapsed, 0 sustained.**
- The 40 fully static-certified cases: **40 collapsed** at the same
  setting.
- The 51 Lawson-ignition cases: **51 collapsed.**
- SF-1 battery (IAEA Fundamental Safety Principles, converted):
  **503/503** — no target sustains at full drive.
- The resting field alone: **444 of 500 quenched.** There is no off.

## Re-verification notes (what did not hold up)

- The 500-case headline from the project's *pre-incorporation* engine
  ("493 of 500 fall at drive 4; 7 holders") is **superseded** by the
  Conscious-Mathematics engine's record: at drive 4, **497 of 500 fall**
  (492 collapsed, 5 quenched) and the 3 holders are HiPER and ICF
  variants 017 and 033. The papers cite the current record.
- FT4's first-pass normalisation was wrong and was recomputed (§FT4).
- Everything else cited — the 40, the 51, SF-1 503/503, the battery
  findings — was re-verified against the result files on 2026-12-08 and
  holds as stated.
