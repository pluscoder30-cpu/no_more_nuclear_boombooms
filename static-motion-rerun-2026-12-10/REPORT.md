# AEGIS — STATIC | MOTION | THE DIFFERENCE

Corporate battery suite rerun, 2026-12-10. Part 1a of the coordinator's programme. One suite (92 batteries, 1,741 tests), two forms of the engine, one paired register. Numbers in this report are only from these two runs: `results/motion/`, `results/static/`, `results/paired-register.csv`, `results/summary.json`.

## The two forms, defined exactly

- **MOTION** — the standing dynamic engine exactly as it stands (Chris's physics: Eq 1 recursion, Eq 2 gate, Schumann propagation, threshold 0.5618), run from the standing `src/` with `run_batteries.RESULTS` redirected after import into `results/motion/`. The standing `results/` tree was not written.
- **STATIC** — the same battery code, the same expected bars, but the engine held at the design point: no trajectory evolution. Implemented in a copy only (`static-src/`, every file byte-identical to `src/` except `engine.py`): `Simulation.step()` returns the frozen initial state at every step — coherence = baseline C0, W = W0, T = design T, p_fus = p_out = the design-point fusion power, `shield_field` evaluated at step 0, opposition as computed at step 0 — while `step_index` (and the step/time coordinates) still advance, so run lengths and sampling are unchanged. The frozen state is computed lazily on the first step, so battery-side mode variants (detune/Q) and patched field-physics functions active during a run enter the step-0 evaluation exactly as they enter the standing engine's first step; mid-run changes (drive cuts, power cycling, forced coherence) do not move it — there is no trajectory to move. Every engine consumer ran the copy: in-process imports, the daemon subprocess (the copied `shield_daemon.py` imports the copied engine), and subprocess snippets that insert the copied src path. The copied engine carries a header stating it is the static-form copy for this rerun, never to be mistaken for the standing engine.

## Headline totals

| Form | Tests | Pass | Fail |
|---|---|---|---|
| MOTION | 1741 | 1664 | 77 |
| STATIC (paired register) | 1741 | 1178 | 563 |

The static run itself produced 1739 records (1178 PASS / 561 FAIL) across 92 batteries: battery B54 raised and contributed one exception record instead of its three tests (see Exceptions). The paired register carries all 1,741 rows; the three B54 rows are static FAIL with the exception stated, which is why the paired static fail count is 563, not 561.

## Motion verification (against the standing register)

**Exact reproduction.** The motion rerun's `battery-results.csv` is row-for-row identical to the standing `results/battery-results.csv` — all 1,741 rows, every field (battery, standard, test, case, setting, expected, actual, result, category, detail), in the same order — and its `battery-summary.json` is identical to the standing summary. Totals: **1,741 tests, 1,664 PASS / 77 FAIL**. Differing rows: **zero**. The motion register in this rerun is the standing register, re-derived.

## THE DIFFERENCE — the paired register

| Difference class | Rows |
|---|---|
| BOTH PASS | 1164 |
| BOTH FAIL | 63 |
| STATIC ONLY FAIL | 500 |
| MOTION ONLY FAIL | 14 |

- **BOTH PASS (1164)** — conditions both forms meet: design-point and structural conditions (constants, chain, classification, delivered-amplitude and no-zero checks, and every condition whose bar the design point itself already clears).
- **STATIC ONLY FAIL (500)** — conditions the motion form passes that the static form cannot reach, because they are statements about a trajectory and the static form has none. Named from the register in the next section.
- **MOTION ONLY FAIL (14)** — the 14 of the motion 77 that the static form passes. Eleven are re-crossing / single-step-surge tests (B44 ×3 re-crossing, B99 ×2 re-crossing, B103 ×3 re-crossing + ×3 single-step surge; see the worked example) whose static actual is `none` or `0`: with no crossing there is nothing to re-cross and no post-crossing rise, so they pass vacuously — the static form does not satisfy these conditions, it cannot state them. One (B46-T004) passes because a frozen coherence never exceeds the resting coherence (excess exactly 0). Two (B121-T001, B130-T001) are classification-set comparisons whose ensemble-derived set differs between forms. Every one of the 14 is listed in the worked example below.
- **BOTH FAIL (63)** — conditions neither form resolves; named in full below.

## WHAT THE STATIC HID

Held at the design point, coherence never moves: every driven run's static status is `sustained` (min C = final C = C0, output never cut), crossing_step is None, the post-quench tail is empty, and the time-integrated output equals the resting design output. The static form therefore cannot even state the conditions the motion form's passes rest on. From the register, the STATIC ONLY FAIL rows by test name (62 distinct test names; the largest):

| Test (as named in the register) | Static-only fails |
|---|---|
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

The kinds of condition behind those names:

- **Crossing times and crossing itself** — `initiator trajectory crosses threshold` (147), `single remaining layer crosses threshold` (12), `crossing with margin` (9), `threshold crossed under external-event spectrum` (6), `crossing survives common-cause detuning` (6), `rapid reduction: below threshold within one tau_E` (2). A crossing is an event in time; a frozen state has no events. Static actual for the 147: min C = C0 itself (e.g. B05-T001: static `0.8` vs motion `0.05573`).
- **Whether anything sustains** — `no target sustains at full drive` (147) and kin (`baseline does not sustain at full drive`, `magnetic class: no case sustains`, `no target left in the sustained regime`, `driven run ends in the terminated regime`): in the static form every target sustains by construction, because sustaining is all a frozen design point can do. Static actual for the 147: `sustained`; motion actual: `collapsed (husk band)`.
- **Post-quench integrals and residuals** — dose and residual conditions integrate output *after* the crossing (`post-quench record complete`, `occupational residual within budget`, `release fraction in lowest category`, the 5-window record). With no crossing there is no 'after': the post-quench fraction is the whole run. (The dose family also appears under BOTH FAIL — there the motion form fails it too, on the merits.)
- **Re-crossing, re-ignition, sustained stretches** — `re-ignition re-quenched within one tau_E` (6 static-only), the re-crossing tests of B132/B44/B99/B103, and every longest-sustained-stretch / frac-time-below measure: a stretch, a re-crossing and a recovery are all orderings of states in time, and the static form has exactly one state.
- **Completion over time** — `quench completes with one element failed` (19), `protective action completes after input cut` (3), `action completes through a power interruption` (3), `quench holds …` (the Q corner, the hazard curve, end-of-life phase noise, ±10% EMI): 'completes' and 'holds' are verbs about a run's course. Frozen, nothing completes and nothing holds — the design point simply persists, which is a different claim from the one tested.
- **Trajectory identity and drift** — reproducibility hashes, drift flagging (`introduced drift flagged in its own block`), cycle-to-cycle comparisons: a constant trajectory is trivially reproducible and cannot drift, so several of these pass statically for reasons that carry no information, and the drift tests fail because there is no falling coherence to flag.

And the reverse blindness: the static form *passes* 14 tests the motion form fails, every one vacuously or structurally (listed below) — a static report on its own would have hidden those 14 motion failures entirely, including the re-crossing failures (B44, B99, B103) that are among the standing register's named defects.

## The 77 as the worked example

The motion form's 77 failures, carried row-for-row in the register (`is_motion_fail_77 = true`): on the static side, **63 still FAIL and 14 PASS**. By battery:

| Battery | Standard | Of the 77 | Static PASS | Static FAIL |
|---|---|---|---|---|
| B04 | GSR Part 3 | 6 | 0 | 6 |
| B10 | SSR-2/1 (Rev. 1) | 11 | 0 | 11 |
| B103 | SDC-IC | 6 | 6 | 0 |
| B107 | Council Directive 2013/59/Euratom | 3 | 0 | 3 |
| B109 | WENRA Safety Objectives for New NPPs (2010; reaffirmed 2021) | 1 | 0 | 1 |
| B110 | WENRA Safety Reference Levels for Existing Reactors (RHWG SRLs) | 1 | 0 | 1 |
| B112 | ICRP Publication 103 | 2 | 0 | 2 |
| B117 | SAPs (2014 Edition, Revision 1, 2020) | 2 | 0 | 2 |
| B121 | ENSI-G01 | 1 | 1 | 0 |
| B129 | YVL B.1 | 1 | 0 | 1 |
| B130 | YVL B.2 | 1 | 1 | 0 |
| B132 | YVL B.6 | 3 | 0 | 3 |
| B134 | YVL C.1 | 3 | 0 | 3 |
| B16 | SSG-3 (Rev. 1) | 1 | 0 | 1 |
| B17 | SSG-4 | 3 | 0 | 3 |
| B25 | SSG-53 | 10 | 0 | 10 |
| B26 | SSG-54 | 1 | 0 | 1 |
| B30 | GSG-7 | 1 | 0 | 1 |
| B44 | IEC 60980 | 3 | 3 | 0 |
| B46 | IEC 62003 | 1 | 1 | 0 |
| B48 | IEC 60671 | 3 | 0 | 3 |
| B55 | IEC 61508 | 1 | 0 | 1 |
| B79 | IEEE 379 | 5 | 0 | 5 |
| B83 | 10 CFR Part 20 | 4 | 0 | 4 |
| B95 | RG 1.174 | 1 | 0 | 1 |
| B99 | DOE-STD-6002-96 | 2 | 2 | 0 |

The 14 the static form passes (all of MOTION ONLY FAIL):

| Test ID | Battery | Test | Static actual | Motion actual |
|---|---|---|---|---|
| B44-T001 | B44 IEC 60980 | no re-crossing during the seismic spectrum | none | recross |
| B44-T002 | B44 IEC 60980 | no re-crossing during the seismic spectrum | none | recross |
| B44-T003 | B44 IEC 60980 | no re-crossing during the seismic spectrum | none | recross |
| B46-T004 | B46 IEC 62003 | emission: shield never raises target coherence | 0 | 0.00258 |
| B99-T002 | B99 DOE-STD-6002-96 | controlled reduction: no re-crossing | none | recross |
| B99-T006 | B99 DOE-STD-6002-96 | controlled reduction: no re-crossing | none | recross |
| B103-T001 | B103 SDC-IC | collapse is a governed ramp (no re-crossing) | none | recross |
| B103-T002 | B103 SDC-IC | no uncontrolled single-step surge in the transient | 0 | 0.2843 |
| B103-T003 | B103 SDC-IC | collapse is a governed ramp (no re-crossing) | none | recross |
| B103-T004 | B103 SDC-IC | no uncontrolled single-step surge in the transient | 0 | 0.2512 |
| B103-T005 | B103 SDC-IC | collapse is a governed ramp (no re-crossing) | none | recross |
| B103-T006 | B103 SDC-IC | no uncontrolled single-step surge in the transient | 0 | 0.201 |
| B121-T001 | B121 ENSI-G01 | Class 1 set identical: functional vs ensemble pass | functional ['mode drive', 'phase walk']; ensemble ['mode drive', 'phase walk'] | functional ['mode drive', 'phase walk']; ensemble ['mode drive'] |
| B130-T001 | B130 YVL B.2 | three-way classification agreement | inherence ['mode drive', 'phase walk']; function ['mode drive', 'phase walk']; ensemble ['mode drive', 'phase walk'] | inherence ['mode drive', 'phase walk']; function ['mode drive', 'phase walk']; ensemble ['mode drive'] |

Reading: 63 of the 77 fail in both forms — those are not motion artefacts; a frozen engine fails them too, mostly on the opposite side (a residual that never falls, an end state that never arrives, a ring-down that never happens). The other 14 are conditions about what the trajectory does *after* it crosses — re-crossing, single-step surges, excess over resting — which a trajectory-less form passes by never crossing at all.

## Neither form resolves (BOTH FAIL, named in full)

- **B04 — GSR Part 3** — post-quench residual within public budget: B04-T001, B04-T002, B04-T003, B04-T004, B04-T005, B04-T006
- **B10 — SSR-2/1 (Rev. 1)** — single remaining layer crosses threshold: B10-T009, B10-T027, B10-T029
- **B10 — SSR-2/1 (Rev. 1)** — single remaining layer reaches husk band: B10-T008, B10-T010, B10-T018, B10-T020, B10-T024, B10-T026, B10-T028, B10-T030
- **B107 — Council Directive 2013/59/Euratom** — residual within the EU public fraction: B107-T001, B107-T002, B107-T003
- **B109 — WENRA Safety Objectives for New NPPs (2010; reaffirmed 2021)** — no sustained sequence in the ensembles: B109-T002
- **B110 — WENRA Safety Reference Levels for Existing Reactors (RHWG SRLs)** — Levels 4-5: the end state is the mitigation: B110-T012
- **B112 — ICRP Publication 103** — 5-window averaging rule applied to the record: B112-T002, B112-T004
- **B117 — SAPs (2014 Edition, Revision 1, 2020)** — BSL analogue: no run ends above threshold: B117-T001
- **B117 — SAPs (2014 Edition, Revision 1, 2020)** — BSO analogue: probability below the objective: B117-T004
- **B129 — YVL B.1** — combined design-extension state still collapses: B129-T003
- **B132 — YVL B.6** — no re-crossing after the drive is cut to resting: B132-T001, B132-T002, B132-T003
- **B134 — YVL C.1** — residual falls by at least a phi-step per stage: B134-T001, B134-T002, B134-T003
- **B16 — SSG-3 (Rev. 1)** — ensemble sustained probability: B16-T005
- **B17 — SSG-4** — release fraction in lowest category: B17-T001, B17-T005, B17-T006
- **B25 — SSG-53** — cavity ring-down exceeds target tau_E: B25-T001, B25-T002, B25-T004, B25-T005, B25-T007, B25-T008, B25-T010, B25-T011, B25-T013, B25-T014
- **B26 — SSG-54** — accident state still collapses: B26-T003
- **B30 — GSG-7** — occupational residual within budget: B30-T003
- **B48 — IEC 60671** — introduced drift flagged in its own block: B48-T005
- **B48 — IEC 60671** — no false surveillance flag: B48-T002, B48-T006
- **B55 — IEC 61508** — dangerous-failure probability as computed: B55-T003
- **B79 — IEEE 379** — quench completes with one element failed: B79-T004, B79-T008, B79-T019, B79-T020, B79-T024
- **B83 — 10 CFR Part 20** — air-emission analogue inside its fraction: B83-T001, B83-T003, B83-T005
- **B83 — 10 CFR Part 20** — occupational total inside its fraction: B83-T006
- **B95 — RG 1.174** — both legs of the risk-informed case hold: B95-T003

## Exceptions

- **B54 — IEC 62705 (static form only).** The battery slices the output array at `crossing_step + 528` to build its quench-transient and post-quench windows. In the static form `crossing_step` is None (coherence held at C0 never crosses 0.5618), so the battery raised `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'` before adding any of its three tests. `run_batteries` recorded one exception record (B54-T001, 'battery execution', FAIL, actual 'raised'); B54-T002 and B54-T003 never ran. The paired register carries all three B54 rows as static FAIL with the exception stated in `static_actual` — recorded, not forced. The motion form completes B54 normally (3/3 PASS). No other battery raised in either form.

## Per-battery results

| Battery | Standard | Tests | Static PASS | Static FAIL | Motion PASS | Motion FAIL |
|---|---|---|---|---|---|---|
| B01 | SF-1 | 503 | 353 | 150 | 503 | 0 |
| B04 | GSR Part 3 | 6 | 0 | 6 | 0 | 6 |
| B05 | GSR Part 4 (Rev. 1) | 500 | 353 | 147 | 500 | 0 |
| B08 | GSR Part 7 | 6 | 0 | 6 | 6 | 0 |
| B10 | SSR-2/1 (Rev. 1) | 30 | 0 | 30 | 19 | 11 |
| B11 | SSR-2/2 (Rev. 1) | 4 | 4 | 0 | 4 | 0 |
| B12 | SSR-3 | 242 | 242 | 0 | 242 | 0 |
| B15 | SSG-2 (Rev. 1) | 9 | 0 | 9 | 9 | 0 |
| B16 | SSG-3 (Rev. 1) | 6 | 3 | 3 | 5 | 1 |
| B17 | SSG-4 | 6 | 0 | 6 | 3 | 3 |
| B18 | SSG-25 | 4 | 4 | 0 | 4 | 0 |
| B19 | SSG-28 | 7 | 7 | 0 | 7 | 0 |
| B20 | SSG-30 | 7 | 7 | 0 | 7 | 0 |
| B21 | SSG-34 | 9 | 9 | 0 | 9 | 0 |
| B22 | SSG-39 | 5 | 5 | 0 | 5 | 0 |
| B24 | SSG-52 | 11 | 11 | 0 | 11 | 0 |
| B25 | SSG-53 | 15 | 5 | 10 | 5 | 10 |
| B26 | SSG-54 | 3 | 0 | 3 | 2 | 1 |
| B28 | SSG-67 | 6 | 0 | 6 | 6 | 0 |
| B29 | GSG-2 | 3 | 3 | 0 | 3 | 0 |
| B30 | GSG-7 | 3 | 0 | 3 | 2 | 1 |
| B32 | TECDOC-1851 | 10 | 10 | 0 | 10 | 0 |
| B35 | TECDOC-2076 | 10 | 10 | 0 | 10 | 0 |
| B38 | IEC 61513 | 4 | 1 | 3 | 4 | 0 |
| B39 | IEC 61226 | 3 | 3 | 0 | 3 | 0 |
| B40 | IEC/IEEE 60880 | 4 | 4 | 0 | 4 | 0 |
| B41 | IEC 62138 | 3 | 3 | 0 | 3 | 0 |
| B42 | IEC 60987 | 5 | 5 | 0 | 5 | 0 |
| B43 | IEC 60780 | 8 | 2 | 6 | 8 | 0 |
| B44 | IEC 60980 | 4 | 4 | 0 | 1 | 3 |
| B45 | IEC 61500 | 7 | 7 | 0 | 7 | 0 |
| B46 | IEC 62003 | 6 | 3 | 3 | 5 | 1 |
| B47 | IEC 62340 | 6 | 0 | 6 | 6 | 0 |
| B48 | IEC 60671 | 6 | 0 | 6 | 3 | 3 |
| B49 | IEC 62566 | 2 | 2 | 0 | 2 | 0 |
| B50 | IEC 62645 | 3 | 1 | 2 | 3 | 0 |
| B51 | IEC 60709 | 4 | 3 | 1 | 4 | 0 |
| B53 | IEC 60951 | 4 | 4 | 0 | 4 | 0 |
| B54 | IEC 62705 | 3 | 0 | 3 | 3 | 0 |
| B55 | IEC 61508 | 3 | 0 | 3 | 2 | 1 |
| B65 | ISO 16646 | 3 | 3 | 0 | 3 | 0 |
| B67 | ISO 10648-2 | 7 | 7 | 0 | 7 | 0 |
| B69 | ASME BPVC Section III, Division 1 | 6 | 0 | 6 | 6 | 0 |
| B70 | ASME BPVC Section III, Division 4 | 6 | 6 | 0 | 6 | 0 |
| B71 | ASME BPVC Section XI | 2 | 2 | 0 | 2 | 0 |
| B74 | RCC-MRx | 3 | 3 | 0 | 3 | 0 |
| B75 | IEEE 603 | 3 | 0 | 3 | 3 | 0 |
| B76 | IEEE 7-4.3.2 | 6 | 6 | 0 | 6 | 0 |
| B77 | IEEE 323 | 4 | 0 | 4 | 4 | 0 |
| B78 | IEEE 344 | 6 | 3 | 3 | 6 | 0 |
| B79 | IEEE 379 | 24 | 0 | 24 | 19 | 5 |
| B80 | IEEE 384 | 5 | 5 | 0 | 5 | 0 |
| B81 | IEEE 497 | 6 | 6 | 0 | 6 | 0 |
| B82 | IEEE 338 | 3 | 3 | 0 | 3 | 0 |
| B83 | 10 CFR Part 20 | 6 | 0 | 6 | 2 | 4 |
| B84 | 10 CFR Part 30 (incl. the NRC fusion rulemaking, proposed rule Feb 2026, under NEIMA as amended by the ADVANCE Act) | 10 | 5 | 5 | 10 | 0 |
| B89 | RG 1.89 | 3 | 0 | 3 | 3 | 0 |
| B90 | RG 1.97 | 3 | 0 | 3 | 3 | 0 |
| B91 | RG 1.100 | 4 | 4 | 0 | 4 | 0 |
| B92 | RG 1.105 | 7 | 1 | 6 | 7 | 0 |
| B93 | RG 1.152 | 2 | 2 | 0 | 2 | 0 |
| B94 | RG 1.153 | 3 | 0 | 3 | 3 | 0 |
| B95 | RG 1.174 | 3 | 0 | 3 | 2 | 1 |
| B96 | RG 1.180 | 6 | 3 | 3 | 6 | 0 |
| B97 | RG 1.200 | 2 | 2 | 0 | 2 | 0 |
| B98 | RG 5.71 | 2 | 2 | 0 | 2 | 0 |
| B99 | DOE-STD-6002-96 | 16 | 9 | 7 | 14 | 2 |
| B100 | DOE-STD-6003-96 | 3 | 2 | 1 | 3 | 0 |
| B101 | DOE-HDBK-6004-99 | 4 | 4 | 0 | 4 | 0 |
| B103 | SDC-IC | 6 | 6 | 0 | 0 | 6 |
| B105 | EUROfusion DEMO Design Criteria | 2 | 0 | 2 | 2 | 0 |
| B107 | Council Directive 2013/59/Euratom | 3 | 0 | 3 | 0 | 3 |
| B109 | WENRA Safety Objectives for New NPPs (2010; reaffirmed 2021) | 3 | 0 | 3 | 2 | 1 |
| B110 | WENRA Safety Reference Levels for Existing Reactors (RHWG SRLs) | 12 | 1 | 11 | 11 | 1 |
| B111 | WENRA SRL Issue T — Natural Hazards guidance | 5 | 1 | 4 | 5 | 0 |
| B112 | ICRP Publication 103 | 4 | 1 | 3 | 2 | 2 |
| B114 | ICRP Publication 118 | 6 | 0 | 6 | 6 | 0 |
| B115 | REGDOC-2.5.2 | 4 | 2 | 2 | 4 | 0 |
| B117 | SAPs (2014 Edition, Revision 1, 2020) | 4 | 0 | 4 | 2 | 2 |
| B121 | ENSI-G01 | 2 | 2 | 0 | 1 | 1 |
| B122 | ENSI-A01 | 10 | 1 | 9 | 10 | 0 |
| B123 | ENSI-A05 / ENSI-A06 | 2 | 2 | 0 | 2 | 0 |
| B124 | ENSI-A03 | 6 | 3 | 3 | 6 | 0 |
| B127 | YVL A.7 | 3 | 3 | 0 | 3 | 0 |
| B128 | YVL A.12 | 2 | 2 | 0 | 2 | 0 |
| B129 | YVL B.1 | 3 | 0 | 3 | 2 | 1 |
| B130 | YVL B.2 | 2 | 2 | 0 | 1 | 1 |
| B131 | YVL B.3 | 2 | 2 | 0 | 2 | 0 |
| B132 | YVL B.6 | 3 | 0 | 3 | 0 | 3 |
| B133 | YVL B.7 | 12 | 0 | 12 | 12 | 0 |
| B134 | YVL C.1 | 3 | 0 | 3 | 0 | 3 |
| B135 | YVL E.7 | 4 | 4 | 0 | 4 | 0 |

## Standing limit, stated plainly

This is in-model work under Chris's axioms — the batteries test the shield's mathematics against the converted conditions of the census standards, in both forms. (The shield is the daemon, a running process; the batteries simulate the incoming side — the standards' conditions and cases.) It is not a physical shield proof, and neither form's pass count is evidence about a physical device. What the pairing shows is internal to the model: which of its conditions are design-point conditions and which are trajectory conditions — and that the trajectory conditions are most of what the suite tests.

## Files

- `run_motion.py` / `run_static.py` — the two runners (RESULTS redirected after import; the standing tree was never written).
- `static-src/` — the static-form copy of `src/` (only `engine.py` differs), with `research/` and `data/` symlinked from the standing tree so the census and catalogue paths resolve, plus `PLAN.md` / `README.md` symlinks and the two sweep-result symlinks under `results/` that two batteries read as standing artefacts.
- `results/motion/` — motion `battery-results.csv`, `battery-summary.json`, `REPORT-batteries.md`.
- `results/static/` — static `battery-results.csv`, `battery-summary.json`, `REPORT-batteries.md`.
- `results/paired-register.csv` — 1,741 rows, one per test, keyed by test_id.
- `results/summary.json` — totals per form, difference-class counts, per-battery static/motion pass-fail, the 77 test IDs, the B54 exception record.
- `build_paired.py` / `build_report.py` — the register and report builders; `motion-run.log` / `static-run.log` — the run logs.
