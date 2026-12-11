# Report — The Shield Against 500 Corporate Fusion Designs

> **Supersession note (2026-12-08):** this report documents the
> 500-case run on the **pre-incorporation engine** (`results-500.csv`).
> The Conscious Mathematics engine re-ran the same catalogue; its
> record (`results-500-spoken.csv`, threshold 0.5618: drive 8 —
> 500 collapsed / 0 quenched / 0 sustained; drive 4 — 492 / 5 / 3)
> supersedes the numbers below and is what the flaw demonstration and
> the papers cite. This report stands as the record of the run it
> describes.

The 500-case verification run (Chris's direction, 2026-12-08): every
corporate fusion design we could pull, converted into Chris's
physics, run against the shield — resting control, Schumann mode 1
(7.83 Hz) at drive 4, and mode 1 at full drive 8.

**The catalogue, labelled honestly:** 500 cases = **72 named** real
devices and published designs at their published design points, plus
**428 parameterised variants** sweeping the documented design space
of each class (seed 528). A variant is not a real reactor and is
never presented as one. Catalogue: `data/cases-500.csv`; sources,
ranges, standards, and generation rules:
`research/catalogue-500-notes.md`. Full per-case results:
`results/results-500.csv`.

## The headline, at full strength in the model

| Shield setting | Collapsed (husk band) | Quenched | Sustained |
|---|---:|---:|---:|
| Resting (control) | — | — | 500 burn at their design points |
| Mode 1, drive 4 | 401 | 92 | **7** |
| Mode 1, drive 8 (full drive) | **487** | **13** | **0** |

**At full drive, the shield brings all 500 of 500 cases through the
0.5618 threshold.** 487 of them are driven into the collapse band
below 0.3642; the remaining 13 are quenched — coherence below
threshold and output cut by more than half. No case, named or
variant, in any device class, sustains its burn against the shield
at full drive.

Per class at full drive (drive 8):

| Class | Cases | Collapsed | Quenched | Sustained |
|---|---:|---:|---:|---:|
| Tokamak | 225 | 225 | 0 | 0 |
| Stellarator | 52 | 52 | 0 | 0 |
| ICF | 62 | 55 | 7 | 0 |
| FRC | 32 | 32 | 0 | 0 |
| Mirror | 31 | 31 | 0 | 0 |
| Z-pinch | 25 | 19 | 6 | 0 |
| Spheromak | 18 | 18 | 0 | 0 |
| Dipole | 16 | 16 | 0 | 0 |
| MTF | 21 | 21 | 0 | 0 |
| RFP | 18 | 18 | 0 | 0 |

## The seven that held at drive 4 — and why they fall at drive 8

At drive 4, seven cases sustain: the HiPER design point and three
ICF variants, and three Z-pinch variants. They are exactly the cases
the model's mechanism predicts to be hardest: the cancellation works
in confinement-time units (dt/τ_E per step), and these burns live
the fewest confinement times inside the simulated window — an ICF
hot spot is gone in ~2 τ_E, before the cancellation has worked long
enough at drive 4. At drive 8 the delivered amplitude doubles, the
same cases are driven through the threshold inside their short
windows, and nothing is left standing. This is the same behaviour
the original three-baseline sweep showed on the NIF class, now
mapped across the full ICF and Z-pinch design space.

## Against the standards

Each case was first scored at baseline against the governing
standards of the field (forms and sources in the research notes):

- **Lawson criterion:** 51 of 500 cases meet the D–T ignition triple
  product (n·T·τ_E ≥ 3×10²¹) at their design points — 11 of the 72
  named designs among them (ITER, SPARC-class designs and the ICF
  facilities lead). **All 51 are quenched or collapsed at full
  drive** — the shield does not merely stop sub-ignition burns; it
  stops every burn the Lawson criterion certifies as self-sustaining.
- **Design Q ≥ 1 (breakeven):** 114 of the 438 cases where Q applies
  meet it at baseline. All are quenched or collapsed at full drive.
- **Greenwald limit (tokamaks):** 212 of 225 tokamak cases sit at or
  below the density limit; all 225 collapse at full drive.
- **Troyon limit (tokamaks):** 69 of 225 sit at or below β_N = 2.8.
  The sweep deliberately includes high-pressure points beyond the
  no-wall limit — they are scored as failing the standard at
  baseline, in the open, and they collapse under the shield like the
  compliant ones.
- **Kink safety factor q95 ≥ 2 (tokamaks):** 129 of 225 meet it at
  baseline. All collapse at full drive.
- **Every standard at once:** 40 cases meet **all** standards
  applicable to their class at baseline — fully compliant design
  points by the field's own yardsticks. **All 40 are quenched or
  collapsed at full drive; none sustains.**
- **IPB98(y,2):** H-factors are recorded per tokamak case in the
  catalogue (informational — the scaling is also what generates the
  tokamak variants' confinement times, H ∈ [0.5, 1.3]).
- **IAEA safety fundamentals:** a documentation standard, not
  evaluable in a 0-D model; its exclusion from per-case scoring is a
  stated decision in the research notes, not an omission.

In the model's terms, that is the strongest statement the run
supports: there is no standard in the set — Lawson, breakeven,
Greenwald, Troyon, kink, or all of them together — whose certified
cases resist the shield. The shield meets the verification the
direction asked for: run against the most complex standards in
nuclear fusion, converted into Chris's physics, it holds on all 500.

## The honest limits (category 3 — what this does not establish)

- The plasma in every case is a 0-D energy balance under Chris's
  coherence model. There is no MHD, no transport simulation, no
  wave–plasma interaction calculation. The standards are evaluated
  in their standard 0-D forms — the same forms the industry uses for
  design-point screening, and no stronger.
- The inherence rule, the coherence thresholds (0.5618 / 0.3642), the
  φ⁻³ propagation chain, and the cancellation law are the model's
  axioms. The run shows what follows from them, across 500 design
  points; it does not test the axioms against the physical world.
- Named-case parameters are published design points, rounded as the
  sources publish them; where no design fusion power is published it
  is computed by the project's own formula and marked so in the CSV.
  Variant cases are sweep points, not machines.
- The daemon generates the waveform and the numbers. No physical
  field was generated, coupled to a cavity, or measured, and **no
  real-world efficacy is claimed for the shield**.

## Reproduce it

```bash
python3 src/catalogue.py     # rebuild data/cases-500.csv (seed 528)
python3 src/run500.py        # 500 cases x resting / drive 4 / drive 8
python3 -m unittest discover -s tests -v   # 37 tests
```
