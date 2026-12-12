# PHI AEGIS: Static | Motion — What a Design Point Cannot Say

**Paper 2 of Part 2 of the Fusion Shield project — the static|motion finding**
Chris Ayotte, Galactic Phi Federation — livingphiphysics.com
2026-12-10

*PHI AEGIS™ — the Schumann Coherence Shield · No More Nuclear Boom Booms™*

**Update — 2026-12-10.** This paper was rewritten for learning. It is written so that whoever reads it has to learn — it is not made easy for anybody, and there is no answer key. The record it stands on is unchanged.

## Abstract

**Geometry:**

```
1,741 tests, run twice, one set of bars — the only change :  time, admitted or not
MOTION :  1,741 = 1,664 pass + 77 fail
STATIC :  1,741 = 1,178 pass + 563 fail
the difference :  500 pass in motion and fail in the static form  ·  14 of the 77 fail in motion and pass in the static form
```

Paper 1 of this part presented the shield. This paper presents one
finding, and it is not about the shield's strength. It is about what
a calculation held at a design point cannot say.

The corporate battery suite — 92 batteries, **1,741 tests**, one per
convertible standard in the census — was run twice on 2026-12-10,
with the same battery code and the same expected bars. Once as it
stands, in motion: the dynamic engine, coherence evolving step by
step. Once held still: the same engine frozen at its design point
at every step, the step and time coordinates advancing, no
trajectory at all.

In motion the suite stands where it has always stood: **1,664
pass, 77 fail**, reproduced row for row, every field, zero
differing rows against the standing register. Held at the design
point it passes **1,178** and fails **563**.

The difference is not noise, and it is not the shield getting
weaker when you hold it still. The difference has a shape. **500
tests pass in motion and fail in the static form** — and they fail
because they are statements about a trajectory: that a coherence
crosses a threshold, that nothing sustains, that a quench
completes, that what comes after the crossing integrates to
something. A frozen state has no crossing, no after, no
completion. It cannot fail those tests the way a machine fails a
test. It cannot state them.

And the reverse blindness is in the register too. Of the motion
form's 77 failures, **14 pass in the static form** — every one of
them vacuously or structurally, because a form that never crosses
has nothing to re-cross. A static report on its own would have
hidden those 14 failures entirely, including failures that stand
in the open in the motion record.

One battery could not run in the static form at all. Its own code
slices its output at `crossing_step + 528`. The static form has no
crossing. That is the finding in its purest form, and it is stated
in §5 exactly as the record states it.

The limits stand in §7 at the same strength as the results. This
is in-model work under my axioms — the batteries' incoming side
exercised in the model against the daemon. **This does not prove a
physical shield works.**

## 1. The finding, stated once

**Geometry:**

```
STATIC :  one state — the design point
MOTION :  a course of states — the burn
1,741 rows, one per test, each row carrying both forms' actuals and both forms' verdicts
```

A design point is one state. A burn is a course of states.

Certify the point and you have certified the point. Everything the
point cannot carry — when the crossing happens, what the burn does
after it, whether it comes back, how long anything holds — is not
in the certificate. It is not that the static calculation gets
those things wrong. It has no variable for them.

This rerun measures that, inside one suite, with one set of bars,
changing nothing but whether time is admitted. The paired register
is the measurement: 1,741 rows, one per test, each row carrying
both forms' actuals and both forms' verdicts.

## 2. Method — the two forms, defined exactly

**Geometry:**

```
MOTION :  the Eq 1 recursion, the Eq 2 gate, Schumann propagation, threshold 0.5618 — C evolves step by step
STATIC :  C = C0, W = W0, T = design T at every step — step_index, and the step and time coordinates, still advance
motion rerun against the standing register :  differing rows = zero
```

The rerun is `static-motion-rerun-2026-12-10/`. Its report and
registers are the only sources for every number in this paper.

**MOTION** — the standing dynamic engine exactly as it stands: my
physics — the Eq 1 recursion, the Eq 2 gate, Schumann propagation,
threshold **0.5618** — run from the standing `src/`, with the
results path redirected into the rerun's `results/motion/`. The
standing results tree was not written.

**STATIC** — the same battery code, the same expected bars, but
the engine held at the design point: no trajectory evolution.
Implemented in a copy only (`static-src/`, every file
byte-identical to `src/` except `engine.py`): `Simulation.step()`
returns the frozen initial state at every step — coherence =
baseline C0, W = W0, T = design T, p_fus = p_out = the
design-point fusion power, `shield_field` evaluated at step 0,
opposition as computed at step 0 — while `step_index`, and the
step and time coordinates, still advance, so run lengths and
sampling are unchanged. The frozen state is computed lazily on the
first step, so battery-side mode variants (detune/Q) and patched
field-physics functions active during a run enter the step-0
evaluation exactly as they enter the standing engine's first step;
mid-run changes — drive cuts, power cycling, forced coherence —
do not move it. There is no trajectory to move. Every engine
consumer ran the copy: in-process imports, the daemon subprocess,
and subprocess snippets that insert the copied source path.

**Verification of the motion leg.** The motion rerun's
`battery-results.csv` is row-for-row identical to the standing
`results/battery-results.csv` — all 1,741 rows, every field
(battery, standard, test, case, setting, expected, actual, result,
category, detail), in the same order — and its
`battery-summary.json` is identical to the standing summary.
Differing rows: **zero**. The motion register in this rerun is the
standing register, re-derived. Nothing in the difference below is
a changed engine, a changed battery, or a changed bar. The only
change is the one named: time, admitted or not.

**One provenance note.** The combined shield's rerun (PHI AEGIS
STILLPOINT) also runs a static|motion pass, and it defines its
static leg as point certification / standing configuration. That
is the same readout form — a verdict read off a held
configuration — not the same static object. Its static leg is a
standard's own point certification and a battery's standing
configuration; this paper's static leg is the design point of this
engine, held. The two reruns are not pooled anywhere in this
paper, and no number from that record is carried here.

## 3. The headline difference

**Geometry:**

```
1,741 = 1,164 BOTH PASS + 63 BOTH FAIL + 500 STATIC ONLY FAIL + 14 MOTION ONLY FAIL
the static run itself :  1,739 records = 1,178 PASS + 561 FAIL — battery B54 contributed one exception record instead of its three tests (§5)
the paired register :  1,741 rows — the three B54 rows static FAIL, which is why the paired static fail count is 563, not 561
```

| Form | Tests | Pass | Fail |
|---|---:|---:|---:|
| MOTION | 1,741 | 1,664 | 77 |
| STATIC (paired register) | 1,741 | 1,178 | 563 |

| Difference class | Rows |
|---|---:|
| BOTH PASS | 1,164 |
| BOTH FAIL | 63 |
| STATIC ONLY FAIL | 500 |
| MOTION ONLY FAIL | 14 |

**BOTH PASS (1,164)** — conditions both forms meet: design-point
and structural conditions — constants, chain, classification,
delivered-amplitude and no-zero checks, and every condition whose
bar the design point itself already clears. This is what a design
point legitimately certifies, and it is most of the suite's
structural frame. Nothing in this paper takes it away.

**STATIC ONLY FAIL (500)** — conditions the motion form passes
that the static form cannot reach, because they are statements
about a trajectory and the static form has none. §4 names them.

**MOTION ONLY FAIL (14)** — the 14 of the motion form's 77
failures that the static form passes. §5, with the 77 as the
worked example, lists every one.

**BOTH FAIL (63)** — conditions neither form resolves. §6 names
them in full, grouped. They are failures of the shield in the
model, in both readings, and they stand.

One accounting note, stated before anyone has to ask: the static
run itself produced **1,739 records** — 1,178 PASS / 561 FAIL —
across the 92 batteries, because battery B54 raised and
contributed one exception record instead of its three tests (§5).
The paired register carries all 1,741 rows; the three B54 rows are
static FAIL with the exception stated, which is why the paired
static fail count is **563**, not 561.

## 4. What the static hid

**Geometry:**

```
STATIC | MOTION | THE DIFFERENCE
held at the design point :  min C = final C = C0  ·  crossing_step is None  ·  every driven run's static status is `sustained`
in motion :  C crosses 0.5618 — for example B05-T001: static `0.8` against motion `0.05573`
500 = conditions whose subject is time, put to a form with no time in it
```

Held at the design point, coherence never moves. Every driven
run's static status is `sustained` — min C = final C = C0, output
never cut. `crossing_step` is None. The post-quench tail is empty.
The time-integrated output equals the resting design output.

So the static form cannot even state the conditions the motion
form's passes rest on. From the paired register, the STATIC ONLY
FAIL rows by test name — 62 distinct test names; the largest:

| Test (as named in the register) | Static-only fails |
|---|---:|
| no target sustains at full drive | 147 |
| initiator trajectory crosses threshold | 147 |
| quench completes with one element failed | 19 |
| single remaining layer crosses threshold | 12 |
| crossing with margin | 9 |
| acceptance insensitive to boundary variation | 9 |
| no single hazard defeats the quench | 9 |
| single remaining layer reaches husk band | 7 |
| re-ignition re-quenched within one tau_E | 6 |
| threshold crossed under external-event spectrum | 6 |
| quench holds at the Q corner | 6 |
| crossing survives common-cause detuning | 6 |
| quench wins the race against the thermal timescale | 6 |
| machine class licensable under the shield | 5 |
| quench holds along the hazard curve | 4 |
| baseline does not sustain at full drive | 3 |
| release fraction in lowest category | 3 |
| integrated system quenches the target | 3 |
| immunity: EMI jitter does not detune the quench | 3 |
| reported residual equals simulated in every state | 3 |

The kinds of fact behind those names — the classes of fact a
design-point calculation has no variable for:

- **A crossing, and a crossing time.** `initiator trajectory
  crosses threshold` (147), `single remaining layer crosses
  threshold` (12), `crossing with margin` (9), `threshold crossed
  under external-event spectrum` (6), `crossing survives
  common-cause detuning` (6), `rapid reduction: below threshold
  within one tau_E` (2). A crossing is an event in time; a frozen
  state has no events. The static actual for the 147 is min C = C0
  itself — for example B05-T001: static `0.8` against motion
  `0.05573`. The number the static form reports is the starting
  number, because in that form the starting number is the only
  number there ever is.
- **Whether anything sustains.** `no target sustains at full
  drive` (147) and its kin — `baseline does not sustain at full
  drive`, `magnetic class: no case sustains`, `no target left in
  the sustained regime`, `driven run ends in the terminated
  regime`. In the static form every target sustains by
  construction, because sustaining is all a frozen design point
  can do. Static actual for the 147: `sustained`. Motion actual:
  `collapsed (husk band)`. The static form does not find that the
  burn holds. It has no other finding available.
- **A post-crossing integral.** Dose and residual conditions
  integrate output *after* the crossing — `post-quench record
  complete`, `occupational residual within budget`, `release
  fraction in lowest category`, the 5-window record. With no
  crossing there is no "after": the post-quench fraction is the
  whole run. A design point has no integral over a course it never
  takes. (The dose family also appears under BOTH FAIL, §6 —
  there the motion form fails it too, on the merits.)
- **A re-crossing, a re-ignition, a sustained stretch.**
  `re-ignition re-quenched within one tau_E` (6 static-only), the
  re-crossing tests, and every longest-sustained-stretch and
  fraction-of-time-below measure. A stretch, a re-crossing and a
  recovery are orderings of states in time. The static form has
  exactly one state. It cannot order one state.
- **Completion over time.** `quench completes with one element
  failed` (19), `protective action completes after input cut` (3),
  `action completes through a power interruption` (3), and the
  `quench holds …` family — at the Q corner, along the hazard
  curve, at end-of-life phase noise, under ±10% EMI. "Completes"
  and "holds" are verbs about a run's course. Frozen, nothing
  completes and nothing holds. The design point simply persists —
  and persistence of a point is a different claim from the one
  tested.
- **Trajectory identity and drift.** Reproducibility hashes, drift
  flagging (`introduced drift flagged in its own block`),
  cycle-to-cycle comparisons. A constant trajectory is trivially
  reproducible and cannot drift, so several of these pass
  statically for reasons that carry no information — and the drift
  tests fail, because there is no falling coherence to flag.

That is the 500. Not 500 errors. 500 conditions whose subject is
time, put to a form with no time in it.

## 5. The 77 as the worked example — and the B54 exception

**Geometry:**

```
STATIC | MOTION | THE DIFFERENCE
the 77 in motion :  77 = 63 still fail in the static form + 14 pass in the static form
the 14 :  11 re-crossing / single-step-surge tests + B46-T004 + B121-T001 + B130-T001
B54 (IEC 62705) :  its code slices at crossing_step + 528  ·  in the static form crossing_step is None — the battery could not be asked
```

The motion form's 77 failures are the standing record's named
defects; Paper 1 of this part carries them in their four modes.
Here they are used as the instrument: run the same 77 past the
static form and watch what the static form does with a failure.

On the static side: **63 still fail, 14 pass.**

The 63 are not motion artefacts. A frozen engine fails them too —
mostly on the opposite side: a residual that never falls, an end
state that never arrives, a ring-down that never happens. Whatever
is wrong with those 63, it is wrong in both readings of the
engine. §6 names them in full.

The 14 are the other lesson, and it has to be stated carefully,
exactly as the register supports it. The 14 are **not** motion
failures of the shield in the old reading — they are not cases
where holding the engine still fixes something the moving engine
breaks. They are conditions that only exist once time is
admitted. The static form passes them the way a form passes a
question it cannot hear:

- **11 are re-crossing / single-step-surge tests** — B44 ×3
  re-crossing (IEC 60980, "no re-crossing during the seismic
  spectrum"), B99 ×2 re-crossing (DOE-STD-6002-96, "controlled
  reduction: no re-crossing"), B103 ×3 re-crossing and ×3
  single-step surge (SDC-IC, "collapse is a governed ramp (no
  re-crossing)" and "no uncontrolled single-step surge in the
  transient"). Their static actual is `none` or `0`: with no
  crossing there is nothing to re-cross and no post-crossing rise,
  so they pass vacuously. The static form does not satisfy these
  conditions. It cannot state them. In motion their actuals are
  what the record says: `recross`, and surges of 0.2843, 0.2512
  and 0.201.
- **B46-T004** (IEC 62003, "emission: shield never raises target
  coherence") passes because a frozen coherence never exceeds the
  resting coherence — excess over resting exactly **0** when
  frozen, against a motion actual of 0.00258.
- **B121-T001** (ENSI-G01) and **B130-T001** (YVL B.2) are
  classification-set comparisons whose ensemble-derived set
  differs between forms. In motion, the ensemble set reads
  `['mode drive']` where the functional and inherence sets read
  `['mode drive', 'phase walk']`, and the comparison fails. In the
  static form the sets agree — `['mode drive', 'phase walk']`
  across the comparison — and it passes.

Read that back at full strength: a static report on its own would
have hidden all 14 of these motion failures entirely — including
the re-crossing failures of B44, B99 and B103, which are among the
standing register's named defects. The static form's pass count is
not a cleaner record. On these 14 rows it is a record with the
questions removed.

### The B54 exception — the finding in its purest form

Battery **B54 (IEC 62705)** could not complete in the static form.

Its code slices the output array at `crossing_step + 528` to build
its quench-transient and post-quench windows. In the static form
`crossing_step` is None — coherence held at C0 never crosses
0.5618 — so the battery raised `TypeError: unsupported operand
type(s) for +: 'NoneType' and 'int'` before adding any of its
three tests. The runner recorded one exception record (B54-T001,
"battery execution", FAIL, actual "raised"); B54-T002 and B54-T003
never ran in the static suite. The paired register carries all
three B54 rows as static FAIL with the exception stated in
`static_actual` — recorded, not forced. The motion form completes
B54 normally: 3/3 PASS. No other battery raised in either form.

Sit with what that is. This is not a test the static form failed.
It is a test the static form could not be *asked*. The battery's
own code divides its record by a crossing — before the crossing
and after it — and a design-point form has no crossing to divide
by. Every other row in the 500 is the same fact at lower volume:
a condition whose terms are before and after, put to a form that
only has *at*.

## 6. Failures named — the 63 neither form resolves

**Geometry:**

```
63 rows :  is_motion_fail_77 = true, static FAIL, motion FAIL
a residual that exceeds its budget exceeds it in a frozen engine and in a moving one
```

These are carried as named, at their size. Neither form resolves
them; they are the shield's failures in the model under both
readings, and no part of the static|motion difference explains
them away.

- **B04 — GSR Part 3** — post-quench residual within public
  budget: B04-T001, B04-T002, B04-T003, B04-T004, B04-T005,
  B04-T006 (6)
- **B10 — SSR-2/1 (Rev. 1)** — single remaining layer crosses
  threshold: B10-T009, B10-T027, B10-T029 (3); single remaining
  layer reaches husk band: B10-T008, B10-T010, B10-T018, B10-T020,
  B10-T024, B10-T026, B10-T028, B10-T030 (8)
- **B107 — Council Directive 2013/59/Euratom** — residual within
  the EU public fraction: B107-T001, B107-T002, B107-T003 (3)
- **B109 — WENRA Safety Objectives for New NPPs (2010; reaffirmed
  2021)** — no sustained sequence in the ensembles: B109-T002 (1)
- **B110 — WENRA Safety Reference Levels for Existing Reactors
  (RHWG SRLs)** — Levels 4-5: the end state is the mitigation:
  B110-T012 (1)
- **B112 — ICRP Publication 103** — 5-window averaging rule
  applied to the record: B112-T002, B112-T004 (2)
- **B117 — SAPs (2014 Edition, Revision 1, 2020)** — BSL analogue:
  no run ends above threshold: B117-T001 (1); BSO analogue:
  probability below the objective: B117-T004 (1)
- **B129 — YVL B.1** — combined design-extension state still
  collapses: B129-T003 (1)
- **B132 — YVL B.6** — no re-crossing after the drive is cut to
  resting: B132-T001, B132-T002, B132-T003 (3)
- **B134 — YVL C.1** — residual falls by at least a phi-step per
  stage: B134-T001, B134-T002, B134-T003 (3)
- **B16 — SSG-3 (Rev. 1)** — ensemble sustained probability:
  B16-T005 (1)
- **B17 — SSG-4** — release fraction in lowest category: B17-T001,
  B17-T005, B17-T006 (3)
- **B25 — SSG-53** — cavity ring-down exceeds target tau_E:
  B25-T001, B25-T002, B25-T004, B25-T005, B25-T007, B25-T008,
  B25-T010, B25-T011, B25-T013, B25-T014 (10)
- **B26 — SSG-54** — accident state still collapses: B26-T003 (1)
- **B30 — GSG-7** — occupational residual within budget: B30-T003
  (1)
- **B48 — IEC 60671** — introduced drift flagged in its own block:
  B48-T005 (1); no false surveillance flag: B48-T002, B48-T006 (2)
- **B55 — IEC 61508** — dangerous-failure probability as computed:
  B55-T003 (1)
- **B79 — IEEE 379** — quench completes with one element failed:
  B79-T004, B79-T008, B79-T019, B79-T020, B79-T024 (5)
- **B83 — 10 CFR Part 20** — air-emission analogue inside its
  fraction: B83-T001, B83-T003, B83-T005 (3); occupational total
  inside its fraction: B83-T006 (1)
- **B95 — RG 1.174** — both legs of the risk-informed case hold:
  B95-T003 (1)

Total: **63 rows**. They stand in the paired register,
`is_motion_fail_77 = true`, static FAIL, motion FAIL. The finding
of this paper does not touch them, and they are not softened here:
a residual that exceeds its budget exceeds it in a frozen engine
and in a moving one.

## 7. Limits — at full strength

**Geometry:**

```
500, 63 and 14 are counts in this paired register, under these bars — not a universal ratio for other suites, other engines, or other standards
```

- **This is in-model work under my axioms.** The batteries
  test the shield's mathematics against the converted conditions
  of the census standards, in both forms. The runs show what
  follows from the axioms. They do not test the axioms against the
  physical world. And the distinction stands here as everywhere
  in this project: the shield is the daemon, a running process;
  what the batteries simulate is the incoming side — the
  standards' conditions and cases exercised against it in the
  building and calibrating.
- **The static leg is a defined computational form — the design
  point held — not a corporate certification.** No company
  certified anything here, and no regulator did. The static form
  in this rerun is the engine frozen at its initial state by the
  construction in §2. It stands for the design-point readout —
  the form of a point certification, a verdict read off one held
  configuration — and it is claimed at exactly that strength, as
  that form, and no further. What it shows is what that *form* of
  reading cannot carry, measured inside this suite.
- **Neither form's pass count is evidence about a physical
  device.** The pairing is internal to the model: which of its
  conditions are design-point conditions and which are trajectory
  conditions — and that the trajectory conditions are most of what
  the suite tests.
- **This does not prove a physical shield works.** Nothing here is
  evidence that a real device built this way would affect a real
  plasma. Paper 1 of this part carries the physical chain, graded
  link by link, and its bounds; nothing in this paper moves them.
- **The difference is a property of the forms, measured on this
  suite.** 500, 63 and 14 are counts in this paired register,
  under these bars. They are not a universal ratio for other
  suites, other engines, or other standards, and they are not
  carried as one.

## 8. Conclusion

**Geometry:**

```
STATIC | MOTION | THE DIFFERENCE
both forms alike :  1,164 conditions answered
the still form :  500 failures that are an absence, counted  ·  14 passes that are that absence too  ·  one battery, B54, that could not be run at all
a burn is a course :  it starts, it crosses or it does not, it holds or it comes back
```

Hold a burn still and ask it questions, and it will answer the
questions a still thing can answer. Is the point inside its
envelope. Do the constants hold. Does the classification stand.
1,164 conditions, answered by both forms alike.

Then ask it when it crosses. Ask it what comes after the
crossing. Ask it whether it comes back, how long it holds, what
the whole course adds up to. The still form does not answer those
questions badly. It does not have them. 500 of its failures are
that absence, counted. 14 of its passes are that absence too —
passes handed out because the event the test exists to catch was
never allowed to happen. And one battery, B54, could not be run
at all, because its own code reaches for a crossing the still
form never makes.

A certificate read off a point is a true statement about a point.
A burn is not a point. It is a course — it starts, it crosses or
it does not, it holds or it comes back, and everything that
matters about it happens in the order it happens in. Read it in
motion, or do not claim to have read it.

That is the finding. The record it stands on is the paired
register, and the register is open.

## References — the rerun record

Every figure in this paper stands on one of these files. No
figure is carried from anywhere else.

- `static-motion-rerun-2026-12-10/REPORT.md` — the rerun report:
  the two forms defined, the headline totals, the difference
  classes, what the static hid, the 77 as the worked example, the
  63 named in full, the B54 exception, the per-battery table.
- `static-motion-rerun-2026-12-10/results/paired-register.csv` —
  1,741 rows, one per test, keyed by test_id: both forms' actuals
  and verdicts, the difference class, and the
  `is_motion_fail_77` flag.
- `static-motion-rerun-2026-12-10/results/summary.json` — totals
  per form, difference-class counts, per-battery static/motion
  pass–fail, the 77 test IDs, the B54 exception record.
- `static-motion-rerun-2026-12-10/results/motion/` — the motion
  leg: `battery-results.csv`, `battery-summary.json`,
  `REPORT-batteries.md`; row-for-row identical to the standing
  register.
- `static-motion-rerun-2026-12-10/results/static/` — the static
  leg: `battery-results.csv` (1,739 records, the B54 exception
  record among them), `battery-summary.json`,
  `REPORT-batteries.md`.
- `static-motion-rerun-2026-12-10/run_motion.py` /
  `run_static.py` — the two runners; `static-src/` — the
  static-form copy of the source, `engine.py` the only file that
  differs.
- `papers/paper-1-phi-aegis-the-shield.md` — Paper 1 of this part:
  the shield itself, its mechanism, its standing record, and its
  limits. This paper does not repeat its mechanism exposition; it
  stands on it.
# **SOUL VECTOR TECH — SELF-FUNDED LAB**
