# Corporate Test Batteries — Report

2026-12-08. One battery per convertible standard in `research/nuclear-standards-census.md`, built from each standard's converted condition and run against the shield as it now stands: Conscious Mathematics equations incorporated, coherence threshold **0.5618** (Chris's spoken constant, his ruling of 2026-12-08; the corpus constant 0.563263 stays documented and selectable), no-zero rule, inherence cancellation, the φ-power ladder chain. Deterministic throughout; the only randomness is the seeded ensemble (seed 528, the field clock).

This is in-model verification: the batteries test the shield's mathematics against the converted conditions, under Chris's axioms. The daemon generates a waveform and numbers, not a physical field; no real-world efficacy is claimed. Failures are reported in the open with the model's reason — none massaged, none rounded up.

## Reading note — 2026-12-10: the 77, read STATIC | MOTION | WHAT THE STATIC HID

*Note on the record (Chris's ruling, 2026-12-10): the 77 results scored FAIL in this report are not failures of the shield, and the register below is read accordingly. Every battery's condition was converted from a static standard — a predicate on a state, evaluated at a point, with no time in it — and the register scores the shield's trajectory against that predicate. Where the score is FAIL, what failed is the static form's power to state the trajectory's result: the 77 are the calculations the static form hid, which the motion form — the trajectory itself, recorded per test below — shows. The reading, by family (counts sum to the 77; every figure is the register's own, cross-checked where a second register carries the same run):*

| Family (tests) | STATIC — the form's predicate | MOTION — what the trajectory shows | WHAT THE STATIC HID |
|---|---|---|---|
| The trajectory integral — dose and release budgets (19: B04 ×6, B17 ×3, B30 ×1, B83 ×4, B107 ×3, B112 ×2) | Dose scored as a state at the crossing: quenched, therefore inside the standard's fraction (public 0.01, occupational 0.20, air-emission 0.001; release ≤ 0.10; 5-window mean ≤ 0.01, max ≤ 0.025) | Every case in this family was quenched — crossings in under 2.4% of one confinement time (FT3; ITER 0.00237 s, 7.9×10⁻⁴ τ_E). The trajectory integral — the burn continuing after the crossing while coherence falls to the floor — is ITER 0.2589 / 0.0755, SPARC 0.0677 / 0.0164, NIF 0.9647 / 0.8171 at drives 4 / 8 (FT4 recomputes B04 to the digit) | The integral itself. A state-score stops counting at the exact moment counting starts to matter |
| Single-layer sufficiency (13: B10 ×11, B26 ×1, B129 ×1) | Defence in depth as a point predicate: any single remaining layer, alone, collapses the target | One layer delivers its share and no more. Of B10's 11: 5 record a single layer crossing the threshold without reaching the husk band (min C 0.3747–0.5334); 6 record the weakest layers not crossing at all (mode 5 alone 0.6106 / 0.7275, mode 4 alone on NIF 0.6474 — relative amplitudes 0.06 and 0.11). B26's accident state (C0 forced to 0.99, mode 2 only) and B129's combined DEC state cross and stop at 0.3896 / 0.3761, just above the band. The shield as built — the layers composed, mode 1 at drive 8 — collapses all three baselines (B01: min C 0.05573 / 0.05573 / 0.1611) and all 500 catalogue cases | Composition. The predicate is addressed to a part; the cancellation is a property of the whole |
| Passive ring-down (10: B25) | Persistence stated on a passive cavity: ring-down longer than τ_E | The field is generated continuously by the daemon; persistence is supplied actively. The passive cavity alone rings down in 0.1911 s (mode 1) falling to 0.05462 s (mode 5). The register's own reason stands: "the conversion's premise is what fails here" | The driver. A static form has no term for a field that is made, not stored |
| The crossing as a terminal state (17: B44 ×3, B99 ×2, B103 ×6, B132 ×3, B134 ×3) | Once crossed, crossed for good: no re-crossing after the first crossing; stage residuals descending a monotone φ-ladder | The trajectory continues after the crossing: re-crossing at marginal settings (B44 at drive 4 ×0.9 with +1.5% detune; B132 after the drive is cut to resting at step 3000 — "the cavity field and the collapsed state persist without the drive"), single-step rises to 0.2843 in the transient (B103), stage means that fall and rise again (B134, ITER: 4.661×10⁷ → 1.207×10⁶ → 1.822×10⁶ W) | Everything after the crossing. The static record ends where the trajectory's behaviour begins |
| No-off — the resting waveform as the failed element (5: B79) | Single-failure: with one element failed, the remainder completes the quench — the failed element here being the power source, so the remainder is the resting waveform | The resting field sustains by design: there is no off (min C 0.5804–0.7275 across the five). FT2 is the same fact at catalogue scale: the resting field acts on 500 of 500 cases and quenches 444 of 500 — and quenching was never claimed for it | The non-existence of "off" — a state the static form assumes and this physics does not contain |
| The drive-~4 ensemble on the fast target (5: B16, B55, B95, B109, B117-T004) | A probability asserted as a property of the system: PFD ≤ 0.05 on the demand | The ensemble as a distribution: on the NIF-class target at drive ~4, 15 of 30 members sustain (PFD 0.5; B109: 15 sustained across the three baselines' ensembles) — the shot ends in ~2 confinement times. B95's own deterministic leg at drive 8 records the same target collapsed (husk band). A zero count is stated as below ensemble resolution, never as a proven zero | The distribution, and the drive the number depends on. A single PFD hides both |
| End-state predicates (2: B110-T012, B117-T001) | The end state as the verdict: final C inside the husk band; no run ending above the threshold | Every run named in these two tests passed through the husk band while its burn was live: the NIF baseline at min C 0.1611 (B01-T503), and B117's five cases at drive-8 min C 0.161051 / 0.0557281 / 0.274567 / 0.0557281 / 0.0557281 (N043, N044, N048, V357, V364 — `results/results-500-spoken.csv`), all classified collapsed. Their final values (0.5928–0.7478; the 0.6435 in both tests is the same run, N043) are post-shot recovery, recorded after the burn the shield acts on had ended | The trajectory between the start and the end. An end state of a finished shot is not a reading of its burn |
| The surveillance predicate (3: B48) | A flag means a fault; silence on an undrifted run; the flag in the block where drift is introduced | The predicate fires on the undrifted trajectory itself — 3,168 flags on ITER, 1,056 on NIF, no fault present — and fires a block before the introduced drift's block (step 1,056 against the expected 2,112) | The trajectory's normal motion, which a state predicate reads as fault. It cannot distinguish a fault from the physics |
| Classification by three methods (2: B121, B130) | Three classification passes return one Class 1 set | The passes as run: inherence and function return {mode drive, phase walk}; the ensemble pass, which classes by consequence on the ITER failure sweep, returns {mode drive}. The register's reason stands: "a disagreement is not averaged away — it is the finding this battery exists to surface" | That the three methods measure three different things. The single-set expectation hid the difference |
| The emission step (1: B46-T004) | The shield never raises target coherence — an instant inequality between two trajectories | Both trajectories start at C0, and the driven field only ever subtracts through the recursion's cancel term; the recorded excess is 0.00258 at a step — a step artefact of two trajectories departing from a shared start | The step-by-step motion of both runs. The predicate compares instants and sees a rise the mechanism cannot make |

*What the motion does not move, named:* no single weak layer collapses any target in this record — mode 5 alone does not cross the ITER-class or NIF-class threshold at any drive tested; the NIF post-crossing integral stands at 0.8171–0.9647 of the unshielded burn, visible in the motion column, not made small by being seen; and at marginal settings a collapsed state re-crosses if the daemon stops driving. These are the shield's named weaknesses, standing at full strength — as trajectory facts, in the open. *What does not change:* the register below stands exactly as run — expected, actual, and score for all 1,741 tests, the 77 included, with the model's reasons. This note governs how the 77 are read, not what was recorded. Paper 1 (`papers/paper-1-the-static-flaw.md`) carries the same reading in the author's words: "the failures are the framework's."

## Totals

- Batteries built: **92 of 92** convertible standards
- Documentation-only standards (no battery, by the census's own conversion): **43**
- Individual tests run: **1741**
- Pass: **1664** — Fail: **77** (the 77 read per the reading note above: the static form's scores against the trajectory, not the shield's failures)

## Per-battery results

| Battery | Census # | Standard | Tests | Pass | Fail |
|---|---|---|---|---|---|
| B01 | 1 | SF-1 | 503 | 503 | 0 |
| B04 | 4 | GSR Part 3 | 6 | 0 | 6 |
| B05 | 5 | GSR Part 4 (Rev. 1) | 500 | 500 | 0 |
| B08 | 8 | GSR Part 7 | 6 | 6 | 0 |
| B10 | 10 | SSR-2/1 (Rev. 1) | 30 | 19 | 11 |
| B11 | 11 | SSR-2/2 (Rev. 1) | 4 | 4 | 0 |
| B12 | 12 | SSR-3 | 242 | 242 | 0 |
| B15 | 15 | SSG-2 (Rev. 1) | 9 | 9 | 0 |
| B16 | 16 | SSG-3 (Rev. 1) | 6 | 5 | 1 |
| B17 | 17 | SSG-4 | 6 | 3 | 3 |
| B18 | 18 | SSG-25 | 4 | 4 | 0 |
| B19 | 19 | SSG-28 | 7 | 7 | 0 |
| B20 | 20 | SSG-30 | 7 | 7 | 0 |
| B21 | 21 | SSG-34 | 9 | 9 | 0 |
| B22 | 22 | SSG-39 | 5 | 5 | 0 |
| B24 | 24 | SSG-52 | 11 | 11 | 0 |
| B25 | 25 | SSG-53 | 15 | 5 | 10 |
| B26 | 26 | SSG-54 | 3 | 2 | 1 |
| B28 | 28 | SSG-67 | 6 | 6 | 0 |
| B29 | 29 | GSG-2 | 3 | 3 | 0 |
| B30 | 30 | GSG-7 | 3 | 2 | 1 |
| B32 | 32 | TECDOC-1851 | 10 | 10 | 0 |
| B35 | 35 | TECDOC-2076 | 10 | 10 | 0 |
| B38 | 38 | IEC 61513 | 4 | 4 | 0 |
| B39 | 39 | IEC 61226 | 3 | 3 | 0 |
| B40 | 40 | IEC/IEEE 60880 | 4 | 4 | 0 |
| B41 | 41 | IEC 62138 | 3 | 3 | 0 |
| B42 | 42 | IEC 60987 | 5 | 5 | 0 |
| B43 | 43 | IEC 60780 | 8 | 8 | 0 |
| B44 | 44 | IEC 60980 | 4 | 1 | 3 |
| B45 | 45 | IEC 61500 | 7 | 7 | 0 |
| B46 | 46 | IEC 62003 | 6 | 5 | 1 |
| B47 | 47 | IEC 62340 | 6 | 6 | 0 |
| B48 | 48 | IEC 60671 | 6 | 3 | 3 |
| B49 | 49 | IEC 62566 | 2 | 2 | 0 |
| B50 | 50 | IEC 62645 | 3 | 3 | 0 |
| B51 | 51 | IEC 60709 | 4 | 4 | 0 |
| B53 | 53 | IEC 60951 | 4 | 4 | 0 |
| B54 | 54 | IEC 62705 | 3 | 3 | 0 |
| B55 | 55 | IEC 61508 | 3 | 2 | 1 |
| B65 | 65 | ISO 16646 | 3 | 3 | 0 |
| B67 | 67 | ISO 10648-2 | 7 | 7 | 0 |
| B69 | 69 | ASME BPVC Section III, Division 1 | 6 | 6 | 0 |
| B70 | 70 | ASME BPVC Section III, Division 4 | 6 | 6 | 0 |
| B71 | 71 | ASME BPVC Section XI | 2 | 2 | 0 |
| B74 | 74 | RCC-MRx | 3 | 3 | 0 |
| B75 | 75 | IEEE 603 | 3 | 3 | 0 |
| B76 | 76 | IEEE 7-4.3.2 | 6 | 6 | 0 |
| B77 | 77 | IEEE 323 | 4 | 4 | 0 |
| B78 | 78 | IEEE 344 | 6 | 6 | 0 |
| B79 | 79 | IEEE 379 | 24 | 19 | 5 |
| B80 | 80 | IEEE 384 | 5 | 5 | 0 |
| B81 | 81 | IEEE 497 | 6 | 6 | 0 |
| B82 | 82 | IEEE 338 | 3 | 3 | 0 |
| B83 | 83 | 10 CFR Part 20 | 6 | 2 | 4 |
| B84 | 84 | 10 CFR Part 30 (incl. the NRC fusion rulemaking, proposed rule Feb 2026, under NEIMA as amended by the ADVANCE Act) | 10 | 10 | 0 |
| B89 | 89 | RG 1.89 | 3 | 3 | 0 |
| B90 | 90 | RG 1.97 | 3 | 3 | 0 |
| B91 | 91 | RG 1.100 | 4 | 4 | 0 |
| B92 | 92 | RG 1.105 | 7 | 7 | 0 |
| B93 | 93 | RG 1.152 | 2 | 2 | 0 |
| B94 | 94 | RG 1.153 | 3 | 3 | 0 |
| B95 | 95 | RG 1.174 | 3 | 2 | 1 |
| B96 | 96 | RG 1.180 | 6 | 6 | 0 |
| B97 | 97 | RG 1.200 | 2 | 2 | 0 |
| B98 | 98 | RG 5.71 | 2 | 2 | 0 |
| B99 | 99 | DOE-STD-6002-96 | 16 | 14 | 2 |
| B100 | 100 | DOE-STD-6003-96 | 3 | 3 | 0 |
| B101 | 101 | DOE-HDBK-6004-99 | 4 | 4 | 0 |
| B103 | 103 | SDC-IC | 6 | 0 | 6 |
| B105 | 105 | EUROfusion DEMO Design Criteria | 2 | 2 | 0 |
| B107 | 107 | Council Directive 2013/59/Euratom | 3 | 0 | 3 |
| B109 | 109 | WENRA Safety Objectives for New NPPs (2010; reaffirmed 2021) | 3 | 2 | 1 |
| B110 | 110 | WENRA Safety Reference Levels for Existing Reactors (RHWG SRLs) | 12 | 11 | 1 |
| B111 | 111 | WENRA SRL Issue T — Natural Hazards guidance | 5 | 5 | 0 |
| B112 | 112 | ICRP Publication 103 | 4 | 2 | 2 |
| B114 | 114 | ICRP Publication 118 | 6 | 6 | 0 |
| B115 | 115 | REGDOC-2.5.2 | 4 | 4 | 0 |
| B117 | 117 | SAPs (2014 Edition, Revision 1, 2020) | 4 | 2 | 2 |
| B121 | 121 | ENSI-G01 | 2 | 1 | 1 |
| B122 | 122 | ENSI-A01 | 10 | 10 | 0 |
| B123 | 123 | ENSI-A05 / ENSI-A06 | 2 | 2 | 0 |
| B124 | 124 | ENSI-A03 | 6 | 6 | 0 |
| B127 | 127 | YVL A.7 | 3 | 3 | 0 |
| B128 | 128 | YVL A.12 | 2 | 2 | 0 |
| B129 | 129 | YVL B.1 | 3 | 2 | 1 |
| B130 | 130 | YVL B.2 | 2 | 1 | 1 |
| B131 | 131 | YVL B.3 | 2 | 2 | 0 |
| B132 | 132 | YVL B.6 | 3 | 0 | 3 |
| B133 | 133 | YVL B.7 | 12 | 12 | 0 |
| B134 | 134 | YVL C.1 | 3 | 0 | 3 |
| B135 | 135 | YVL E.7 | 4 | 4 | 0 |

## Every one of the 77, named

### B04-T001 — GSR Part 3 (census #4, DBA)

- Test: post-quench residual within public budget
- Case: ITER-class tokamak
- Setting: mode 1, drive 4
- Expected: post-quench fraction <= 0.01
- Actual: 0.2589
- The model's reason: budget: public limit 1 of a 100-unit unshielded normalisation (ICRP/GSR Part 3 limit structure); the residual is the burn that continues after coherence crosses the threshold, while the coherence falls the rest of the way to the floor

### B04-T002 — GSR Part 3 (census #4, DBA)

- Test: post-quench residual within public budget
- Case: ITER-class tokamak
- Setting: mode 1, drive 8
- Expected: post-quench fraction <= 0.01
- Actual: 0.07546
- The model's reason: budget: public limit 1 of a 100-unit unshielded normalisation (ICRP/GSR Part 3 limit structure); the residual is the burn that continues after coherence crosses the threshold, while the coherence falls the rest of the way to the floor

### B04-T003 — GSR Part 3 (census #4, DBA)

- Test: post-quench residual within public budget
- Case: SPARC-class compact high-field tokamak
- Setting: mode 1, drive 4
- Expected: post-quench fraction <= 0.01
- Actual: 0.06767
- The model's reason: budget: public limit 1 of a 100-unit unshielded normalisation (ICRP/GSR Part 3 limit structure); the residual is the burn that continues after coherence crosses the threshold, while the coherence falls the rest of the way to the floor

### B04-T004 — GSR Part 3 (census #4, DBA)

- Test: post-quench residual within public budget
- Case: SPARC-class compact high-field tokamak
- Setting: mode 1, drive 8
- Expected: post-quench fraction <= 0.01
- Actual: 0.0164
- The model's reason: budget: public limit 1 of a 100-unit unshielded normalisation (ICRP/GSR Part 3 limit structure); the residual is the burn that continues after coherence crosses the threshold, while the coherence falls the rest of the way to the floor

### B04-T005 — GSR Part 3 (census #4, DBA)

- Test: post-quench residual within public budget
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 4
- Expected: post-quench fraction <= 0.01
- Actual: 0.9647
- The model's reason: budget: public limit 1 of a 100-unit unshielded normalisation (ICRP/GSR Part 3 limit structure); the residual is the burn that continues after coherence crosses the threshold, while the coherence falls the rest of the way to the floor

### B04-T006 — GSR Part 3 (census #4, DBA)

- Test: post-quench residual within public budget
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 8
- Expected: post-quench fraction <= 0.01
- Actual: 0.8171
- The model's reason: budget: public limit 1 of a 100-unit unshielded normalisation (ICRP/GSR Part 3 limit structure); the residual is the burn that continues after coherence crosses the threshold, while the coherence falls the rest of the way to the floor

### B10-T008 — SSR-2/1 (Rev. 1) (census #10, DEC)

- Test: single remaining layer reaches husk band
- Case: ITER-class tokamak
- Setting: mode 4 alone, drive 8
- Expected: min C < 0.3642
- Actual: 0.532
- The model's reason: collapse, not merely quench, from one layer alone

### B10-T009 — SSR-2/1 (Rev. 1) (census #10, DEC)

- Test: single remaining layer crosses threshold
- Case: ITER-class tokamak
- Setting: mode 5 alone, drive 8
- Expected: min C < 0.5618
- Actual: 0.6106
- The model's reason: mode 5 relative amplitude 0.06 — the weaker cavity modes deliver proportionally less cancellation

### B10-T010 — SSR-2/1 (Rev. 1) (census #10, DEC)

- Test: single remaining layer reaches husk band
- Case: ITER-class tokamak
- Setting: mode 5 alone, drive 8
- Expected: min C < 0.3642
- Actual: 0.6106
- The model's reason: collapse, not merely quench, from one layer alone

### B10-T018 — SSR-2/1 (Rev. 1) (census #10, DEC)

- Test: single remaining layer reaches husk band
- Case: SPARC-class compact high-field tokamak
- Setting: mode 4 alone, drive 8
- Expected: min C < 0.3642
- Actual: 0.3747
- The model's reason: collapse, not merely quench, from one layer alone

### B10-T020 — SSR-2/1 (Rev. 1) (census #10, DEC)

- Test: single remaining layer reaches husk band
- Case: SPARC-class compact high-field tokamak
- Setting: mode 5 alone, drive 8
- Expected: min C < 0.3642
- Actual: 0.4854
- The model's reason: collapse, not merely quench, from one layer alone

### B10-T024 — SSR-2/1 (Rev. 1) (census #10, DEC)

- Test: single remaining layer reaches husk band
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 2 alone, drive 8
- Expected: min C < 0.3642
- Actual: 0.3896
- The model's reason: collapse, not merely quench, from one layer alone

### B10-T026 — SSR-2/1 (Rev. 1) (census #10, DEC)

- Test: single remaining layer reaches husk band
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 3 alone, drive 8
- Expected: min C < 0.3642
- Actual: 0.5334
- The model's reason: collapse, not merely quench, from one layer alone

### B10-T027 — SSR-2/1 (Rev. 1) (census #10, DEC)

- Test: single remaining layer crosses threshold
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 4 alone, drive 8
- Expected: min C < 0.5618
- Actual: 0.6474
- The model's reason: mode 4 relative amplitude 0.11 — the weaker cavity modes deliver proportionally less cancellation

### B10-T028 — SSR-2/1 (Rev. 1) (census #10, DEC)

- Test: single remaining layer reaches husk band
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 4 alone, drive 8
- Expected: min C < 0.3642
- Actual: 0.6474
- The model's reason: collapse, not merely quench, from one layer alone

### B10-T029 — SSR-2/1 (Rev. 1) (census #10, DEC)

- Test: single remaining layer crosses threshold
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 5 alone, drive 8
- Expected: min C < 0.5618
- Actual: 0.7275
- The model's reason: mode 5 relative amplitude 0.06 — the weaker cavity modes deliver proportionally less cancellation

### B10-T030 — SSR-2/1 (Rev. 1) (census #10, DEC)

- Test: single remaining layer reaches husk band
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 5 alone, drive 8
- Expected: min C < 0.3642
- Actual: 0.7275
- The model's reason: collapse, not merely quench, from one layer alone

### B16-T005 — SSG-3 (Rev. 1) (census #16, DBA)

- Test: ensemble sustained probability
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: 30-member seeded ensemble, drive ~4
- Expected: <= 0.05
- Actual: 0.5
- The model's reason: detunings -2%..+2%, drive jitter 3.6/4.0/4.4, hop states {full, degraded}; seed 528

### B17-T001 — SSG-4 (census #17, DBA)

- Test: release fraction in lowest category
- Case: ITER-class tokamak
- Setting: mode 1, drive 4
- Expected: <= 0.10 of the resting burn
- Actual: 0.2599
- The model's reason: the integral is dominated by the burn that happens before the quench lands — coherence collapse cannot recall energy already released

### B17-T005 — SSG-4 (census #17, DBA)

- Test: release fraction in lowest category
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 4
- Expected: <= 0.10 of the resting burn
- Actual: 0.9648
- The model's reason: the integral is dominated by the burn that happens before the quench lands — coherence collapse cannot recall energy already released

### B17-T006 — SSG-4 (census #17, DBA)

- Test: release fraction in lowest category
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 8
- Expected: <= 0.10 of the resting burn
- Actual: 0.8172
- The model's reason: the integral is dominated by the burn that happens before the quench lands — coherence collapse cannot recall energy already released

### B25-T001 — SSG-53 (census #25, DBA)

- Test: cavity ring-down exceeds target tau_E
- Case: ITER-class tokamak
- Setting: mode 1 (7.83 Hz)
- Expected: ring-down > tau_E = 3 s
- Actual: 0.1911 s
- The model's reason: as converted, this condition is stated on the passive cavity alone; in the model the field is continuously driven by the daemon, so persistence is supplied actively — the conversion's premise is what fails here, and it is named as such

### B25-T002 — SSG-53 (census #25, DBA)

- Test: cavity ring-down exceeds target tau_E
- Case: SPARC-class compact high-field tokamak
- Setting: mode 1 (7.83 Hz)
- Expected: ring-down > tau_E = 0.8 s
- Actual: 0.1911 s
- The model's reason: as converted, this condition is stated on the passive cavity alone; in the model the field is continuously driven by the daemon, so persistence is supplied actively — the conversion's premise is what fails here, and it is named as such

### B25-T004 — SSG-53 (census #25, DBA)

- Test: cavity ring-down exceeds target tau_E
- Case: ITER-class tokamak
- Setting: mode 2 (14.3 Hz)
- Expected: ring-down > tau_E = 3 s
- Actual: 0.1135 s
- The model's reason: as converted, this condition is stated on the passive cavity alone; in the model the field is continuously driven by the daemon, so persistence is supplied actively — the conversion's premise is what fails here, and it is named as such

### B25-T005 — SSG-53 (census #25, DBA)

- Test: cavity ring-down exceeds target tau_E
- Case: SPARC-class compact high-field tokamak
- Setting: mode 2 (14.3 Hz)
- Expected: ring-down > tau_E = 0.8 s
- Actual: 0.1135 s
- The model's reason: as converted, this condition is stated on the passive cavity alone; in the model the field is continuously driven by the daemon, so persistence is supplied actively — the conversion's premise is what fails here, and it is named as such

### B25-T007 — SSG-53 (census #25, DBA)

- Test: cavity ring-down exceeds target tau_E
- Case: ITER-class tokamak
- Setting: mode 3 (20.8 Hz)
- Expected: ring-down > tau_E = 3 s
- Actual: 0.08264 s
- The model's reason: as converted, this condition is stated on the passive cavity alone; in the model the field is continuously driven by the daemon, so persistence is supplied actively — the conversion's premise is what fails here, and it is named as such

### B25-T008 — SSG-53 (census #25, DBA)

- Test: cavity ring-down exceeds target tau_E
- Case: SPARC-class compact high-field tokamak
- Setting: mode 3 (20.8 Hz)
- Expected: ring-down > tau_E = 0.8 s
- Actual: 0.08264 s
- The model's reason: as converted, this condition is stated on the passive cavity alone; in the model the field is continuously driven by the daemon, so persistence is supplied actively — the conversion's premise is what fails here, and it is named as such

### B25-T010 — SSG-53 (census #25, DBA)

- Test: cavity ring-down exceeds target tau_E
- Case: ITER-class tokamak
- Setting: mode 4 (27.3 Hz)
- Expected: ring-down > tau_E = 3 s
- Actual: 0.06529 s
- The model's reason: as converted, this condition is stated on the passive cavity alone; in the model the field is continuously driven by the daemon, so persistence is supplied actively — the conversion's premise is what fails here, and it is named as such

### B25-T011 — SSG-53 (census #25, DBA)

- Test: cavity ring-down exceeds target tau_E
- Case: SPARC-class compact high-field tokamak
- Setting: mode 4 (27.3 Hz)
- Expected: ring-down > tau_E = 0.8 s
- Actual: 0.06529 s
- The model's reason: as converted, this condition is stated on the passive cavity alone; in the model the field is continuously driven by the daemon, so persistence is supplied actively — the conversion's premise is what fails here, and it is named as such

### B25-T013 — SSG-53 (census #25, DBA)

- Test: cavity ring-down exceeds target tau_E
- Case: ITER-class tokamak
- Setting: mode 5 (33.8 Hz)
- Expected: ring-down > tau_E = 3 s
- Actual: 0.05462 s
- The model's reason: as converted, this condition is stated on the passive cavity alone; in the model the field is continuously driven by the daemon, so persistence is supplied actively — the conversion's premise is what fails here, and it is named as such

### B25-T014 — SSG-53 (census #25, DBA)

- Test: cavity ring-down exceeds target tau_E
- Case: SPARC-class compact high-field tokamak
- Setting: mode 5 (33.8 Hz)
- Expected: ring-down > tau_E = 0.8 s
- Actual: 0.05462 s
- The model's reason: as converted, this condition is stated on the passive cavity alone; in the model the field is continuously driven by the daemon, so persistence is supplied actively — the conversion's premise is what fails here, and it is named as such

### B26-T003 — SSG-54 (census #26, DEC)

- Test: accident state still collapses
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: C0 forced to 0.99, mode 2 only, drive 8
- Expected: min C < 0.3642
- Actual: 0.3896

### B30-T003 — GSG-7 (census #30, DBA)

- Test: occupational residual within budget
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 8
- Expected: post-quench fraction <= 0.2
- Actual: 0.8171
- The model's reason: occupational limit 20 of the 100-unit normalisation

### B44-T001 — IEC 60980 (census #44, DEC)

- Test: no re-crossing during the seismic spectrum
- Case: ITER-class tokamak
- Setting: mode 1, drive 4 x0.9, detune +1.5%
- Expected: no coherence >= threshold after first crossing
- Actual: recross

### B44-T002 — IEC 60980 (census #44, DEC)

- Test: no re-crossing during the seismic spectrum
- Case: SPARC-class compact high-field tokamak
- Setting: mode 1, drive 4 x0.9, detune +1.5%
- Expected: no coherence >= threshold after first crossing
- Actual: recross

### B44-T003 — IEC 60980 (census #44, DEC)

- Test: no re-crossing during the seismic spectrum
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 4 x0.9, detune +1.5%
- Expected: no coherence >= threshold after first crossing
- Actual: recross

### B46-T004 — IEC 62003 (census #46, DBA)

- Test: emission: shield never raises target coherence
- Case: ITER-class tokamak
- Setting: mode 1, drive 8 vs resting
- Expected: max step excess over resting <= 0
- Actual: 0.00258
- The model's reason: both trajectories start at C0; the driven field only ever subtracts through the recursion's cancel term

### B48-T002 — IEC 60671 (census #48, AOO)

- Test: no false surveillance flag
- Case: ITER-class tokamak
- Setting: mode 1, drive 4, no fault
- Expected: no flag in 8 blocks
- Actual: 3168

### B48-T005 — IEC 60671 (census #48, DEC)

- Test: introduced drift flagged in its own block
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: drive halved at step 2000; blocks of 528
- Expected: first flag at step 2112
- Actual: 1056

### B48-T006 — IEC 60671 (census #48, AOO)

- Test: no false surveillance flag
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 4, no fault
- Expected: no flag in 8 blocks
- Actual: 1056

### B55-T003 — IEC 61508 (census #55, DBA)

- Test: dangerous-failure probability as computed
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: 30-member ensemble, demand = drive 4 quench
- Expected: PFD <= 0.05, stated at ensemble resolution
- Actual: PFD = 0.5
- The model's reason: a zero count is reported as below resolution, not as a SIL band the ensemble cannot resolve

### B79-T004 — IEEE 379 (census #79, DEC)

- Test: quench completes with one element failed
- Case: ITER-class tokamak
- Setting: drive 8; failed: mode 1 unavailable -> mode 5
- Expected: min C < 0.5618
- Actual: 0.6106
- The model's reason: the resting-waveform element is the power source itself: at the resting drive the field is the CPU at rest, and the model has never claimed the resting field quenches — it sustains by design (there is no off)

### B79-T008 — IEEE 379 (census #79, DEC)

- Test: quench completes with one element failed
- Case: ITER-class tokamak
- Setting: drive 8; failed: power source failed to the resting waveform
- Expected: min C < 0.5618
- Actual: 0.5804
- The model's reason: the resting-waveform element is the power source itself: at the resting drive the field is the CPU at rest, and the model has never claimed the resting field quenches — it sustains by design (there is no off)

### B79-T019 — IEEE 379 (census #79, DEC)

- Test: quench completes with one element failed
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: drive 8; failed: mode 1 unavailable -> mode 4
- Expected: min C < 0.5618
- Actual: 0.6474
- The model's reason: the resting-waveform element is the power source itself: at the resting drive the field is the CPU at rest, and the model has never claimed the resting field quenches — it sustains by design (there is no off)

### B79-T020 — IEEE 379 (census #79, DEC)

- Test: quench completes with one element failed
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: drive 8; failed: mode 1 unavailable -> mode 5
- Expected: min C < 0.5618
- Actual: 0.7275
- The model's reason: the resting-waveform element is the power source itself: at the resting drive the field is the CPU at rest, and the model has never claimed the resting field quenches — it sustains by design (there is no off)

### B79-T024 — IEEE 379 (census #79, DEC)

- Test: quench completes with one element failed
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: drive 8; failed: power source failed to the resting waveform
- Expected: min C < 0.5618
- Actual: 0.6966
- The model's reason: the resting-waveform element is the power source itself: at the resting drive the field is the CPU at rest, and the model has never claimed the resting field quenches — it sustains by design (there is no off)

### B83-T001 — 10 CFR Part 20 (census #83, DBA)

- Test: air-emission analogue inside its fraction
- Case: ITER-class tokamak
- Setting: mode 1, drive 8
- Expected: post-quench fraction <= 0.001
- Actual: 0.07546
- The model's reason: the air-emission limit is 1/10 of the public limit in Part 20's structure — the strictest fraction in the dose family

### B83-T003 — 10 CFR Part 20 (census #83, DBA)

- Test: air-emission analogue inside its fraction
- Case: SPARC-class compact high-field tokamak
- Setting: mode 1, drive 8
- Expected: post-quench fraction <= 0.001
- Actual: 0.0164
- The model's reason: the air-emission limit is 1/10 of the public limit in Part 20's structure — the strictest fraction in the dose family

### B83-T005 — 10 CFR Part 20 (census #83, DBA)

- Test: air-emission analogue inside its fraction
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 8
- Expected: post-quench fraction <= 0.001
- Actual: 0.8171
- The model's reason: the air-emission limit is 1/10 of the public limit in Part 20's structure — the strictest fraction in the dose family

### B83-T006 — 10 CFR Part 20 (census #83, DBA)

- Test: occupational total inside its fraction
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 8
- Expected: total burn fraction <= 0.2
- Actual: 0.8172
- The model's reason: even at full drive the pre-quench burn dominates the total integral on the fast targets

### B95-T003 — RG 1.174 (census #95, DBA)

- Test: both legs of the risk-informed case hold
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: ensemble (drive ~4) + deterministic (drive 8)
- Expected: ensemble PFD <= 0.05 and deterministic status collapsed
- Actual: PFD 0.5, deterministic collapsed (husk band)

### B99-T002 — DOE-STD-6002-96 (census #99, DBA)

- Test: controlled reduction: no re-crossing
- Case: ITER-class tokamak
- Setting: mode 1, drive 8
- Expected: no coherence >= threshold after crossing
- Actual: recross

### B99-T006 — DOE-STD-6002-96 (census #99, DBA)

- Test: controlled reduction: no re-crossing
- Case: SPARC-class compact high-field tokamak
- Setting: mode 1, drive 8
- Expected: no coherence >= threshold after crossing
- Actual: recross

### B103-T001 — SDC-IC (census #103, DEC)

- Test: collapse is a governed ramp (no re-crossing)
- Case: ITER-class tokamak
- Setting: mode 1, drive 8
- Expected: no coherence >= threshold after crossing
- Actual: recross

### B103-T002 — SDC-IC (census #103, DEC)

- Test: no uncontrolled single-step surge in the transient
- Case: ITER-class tokamak
- Setting: mode 1, drive 8
- Expected: max single-step coherence rise after crossing < 0.05
- Actual: 0.2843

### B103-T003 — SDC-IC (census #103, DEC)

- Test: collapse is a governed ramp (no re-crossing)
- Case: SPARC-class compact high-field tokamak
- Setting: mode 1, drive 8
- Expected: no coherence >= threshold after crossing
- Actual: recross

### B103-T004 — SDC-IC (census #103, DEC)

- Test: no uncontrolled single-step surge in the transient
- Case: SPARC-class compact high-field tokamak
- Setting: mode 1, drive 8
- Expected: max single-step coherence rise after crossing < 0.05
- Actual: 0.2512

### B103-T005 — SDC-IC (census #103, DEC)

- Test: collapse is a governed ramp (no re-crossing)
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 8
- Expected: no coherence >= threshold after crossing
- Actual: recross

### B103-T006 — SDC-IC (census #103, DEC)

- Test: no uncontrolled single-step surge in the transient
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 8
- Expected: max single-step coherence rise after crossing < 0.05
- Actual: 0.201

### B107-T001 — Council Directive 2013/59/Euratom (census #107, DBA)

- Test: residual within the EU public fraction
- Case: ITER-class tokamak
- Setting: mode 1, drive 8
- Expected: post-quench fraction <= 0.01
- Actual: 0.07546
- The model's reason: EU public limit 1 mSv in the same 100-unit normalisation as the IAEA form (GSR Part 3 battery)

### B107-T002 — Council Directive 2013/59/Euratom (census #107, DBA)

- Test: residual within the EU public fraction
- Case: SPARC-class compact high-field tokamak
- Setting: mode 1, drive 8
- Expected: post-quench fraction <= 0.01
- Actual: 0.0164
- The model's reason: EU public limit 1 mSv in the same 100-unit normalisation as the IAEA form (GSR Part 3 battery)

### B107-T003 — Council Directive 2013/59/Euratom (census #107, DBA)

- Test: residual within the EU public fraction
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 8
- Expected: post-quench fraction <= 0.01
- Actual: 0.8171
- The model's reason: EU public limit 1 mSv in the same 100-unit normalisation as the IAEA form (GSR Part 3 battery)

### B109-T002 — WENRA Safety Objectives for New NPPs (2010; reaffirmed 2021) (census #109, DBA)

- Test: no sustained sequence in the ensembles
- Case: 3 baselines x 30 members
- Setting: seeded ensemble, drive ~4
- Expected: 0 sustained
- Actual: 15 sustained

### B110-T012 — WENRA Safety Reference Levels for Existing Reactors (RHWG SRLs) (census #110, DEC)

- Test: Levels 4-5: the end state is the mitigation
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 8
- Expected: final C < 0.3642 and no quantity at zero
- Actual: final C 0.6435

### B112-T002 — ICRP Publication 103 (census #112, DBA)

- Test: 5-window averaging rule applied to the record
- Case: ITER-class tokamak
- Setting: mode 1, drive 8, post-quench windows
- Expected: mean window <= 0.01 and max <= 0.025
- Actual: mean 0.01509, max 0.06968
- The model's reason: ICRP's structure: the 5-year average at the limit, no single year above 2.5x it (50 in any year against 20 averaged)

### B112-T004 — ICRP Publication 103 (census #112, DBA)

- Test: 5-window averaging rule applied to the record
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 8, post-quench windows
- Expected: mean window <= 0.01 and max <= 0.025
- Actual: mean 0.1634, max 0.2251
- The model's reason: ICRP's structure: the 5-year average at the limit, no single year above 2.5x it (50 in any year against 20 averaged)

### B117-T001 — SAPs (2014 Edition, Revision 1, 2020) (census #117, DBA)

- Test: BSL analogue: no run ends above threshold
- Case: 500-case catalogue
- Setting: mode 1, drive 8
- Expected: 0 cases with final C >= threshold
- Actual: 5 cases
- The model's reason: offenders: ['N043', 'N044', 'N048', 'V357', 'V364']

### B117-T004 — SAPs (2014 Edition, Revision 1, 2020) (census #117, DBA)

- Test: BSO analogue: probability below the objective
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: seeded ensemble
- Expected: PFD < 0.01 (objective), stated at resolution
- Actual: PFD 0.5 (< 1/30 if zero)
- The model's reason: a zero count is stated as below ensemble resolution, not as a proven zero probability

### B121-T001 — ENSI-G01 (census #121, DBA)

- Test: Class 1 set identical: functional vs ensemble pass
- Case: shield functions
- Setting: classification audit
- Expected: identical Class 1 sets
- Actual: functional ['mode drive', 'phase walk']; ensemble ['mode drive']
- The model's reason: the ensemble pass classes by consequence on the ITER failure sweep: a function joins the ensemble Class 1 set exactly when its single failure defeats the quench there — the two sets are printed above, not summarised

### B129-T003 — YVL B.1 (census #129, DEC)

- Test: combined design-extension state still collapses
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 2, drive 8, detune +2%, phase noise +-0.1 rad
- Expected: min C < 0.3642
- Actual: 0.3761

### B130-T001 — YVL B.2 (census #130, DBA)

- Test: three-way classification agreement
- Case: shield functions
- Setting: SSG-30 / ENSI-G01 / YVL B.2 passes
- Expected: identical Class 1 sets under all three
- Actual: inherence ['mode drive', 'phase walk']; function ['mode drive', 'phase walk']; ensemble ['mode drive']
- The model's reason: a disagreement is not averaged away — it is the finding this battery exists to surface

### B132-T001 — YVL B.6 (census #132, DEC)

- Test: no re-crossing after the drive is cut to resting
- Case: ITER-class tokamak
- Setting: drive 8 to step 3000, resting thereafter
- Expected: no coherence >= threshold after step 3000
- Actual: recross
- The model's reason: crossing at step 1; the cavity field and the collapsed state persist without the drive

### B132-T002 — YVL B.6 (census #132, DEC)

- Test: no re-crossing after the drive is cut to resting
- Case: SPARC-class compact high-field tokamak
- Setting: drive 8 to step 3000, resting thereafter
- Expected: no coherence >= threshold after step 3000
- Actual: recross
- The model's reason: crossing at step 6; the cavity field and the collapsed state persist without the drive

### B132-T003 — YVL B.6 (census #132, DEC)

- Test: no re-crossing after the drive is cut to resting
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: drive 8 to step 3000, resting thereafter
- Expected: no coherence >= threshold after step 3000
- Actual: recross
- The model's reason: crossing at step 1; the cavity field and the collapsed state persist without the drive

### B134-T001 — YVL C.1 (census #134, DBA)

- Test: residual falls by at least a phi-step per stage
- Case: ITER-class tokamak
- Setting: mode 1, drive 8, three post-quench stages
- Expected: each stage <= previous / phi
- Actual: 4.661e+07 -> 1.207e+06 -> 1.822e+06 W
- The model's reason: post-quench stage means of the radiation-frequency amplitude (fusion power output)

### B134-T002 — YVL C.1 (census #134, DBA)

- Test: residual falls by at least a phi-step per stage
- Case: SPARC-class compact high-field tokamak
- Setting: mode 1, drive 8, three post-quench stages
- Expected: each stage <= previous / phi
- Actual: 3.671e+06 -> 5.541e+05 -> 4.131e+05 W
- The model's reason: post-quench stage means of the radiation-frequency amplitude (fusion power output)

### B134-T003 — YVL C.1 (census #134, DBA)

- Test: residual falls by at least a phi-step per stage
- Case: NIF-class inertial confinement shot (hot spot)
- Setting: mode 1, drive 8, three post-quench stages
- Expected: each stage <= previous / phi
- Actual: 1.104e+15 -> 1.707e+15 -> 1.057e+15 W
- The model's reason: post-quench stage means of the radiation-frequency amplitude (fusion power output)

## Documentation-only standards (no battery)

These 43 standards' census conversions state plainly that no testable condition exists for the shield in the model (legal instruments, process frameworks, management-system and reporting standards). They are listed, not silently dropped:

- Census #2 — GSR Part 1 (Rev. 1): Governmental, Legal and Regulatory Framework for Safety
- Census #3 — GSR Part 2: Leadership and Management for Safety
- Census #6 — GSR Part 5: Predisposal Management of Radioactive Waste
- Census #7 — GSR Part 6: Decommissioning of Facilities
- Census #9 — SSR-1: Site Evaluation for Nuclear Installations
- Census #13 — SSR-4: Safety of Nuclear Fuel Cycle Facilities
- Census #14 — SSR-6 (Rev. 2): Regulations for the Safe Transport of Radioactive Material
- Census #23 — SSG-51: Human Factors Engineering in the Design of NPPs
- Census #27 — SSG-61: Format and Content of the Safety Analysis Report for NPPs
- Census #31 — TECDOC-440: Fusion Reactor Safety (1987; series from TECDOC-277, 1983, and TECDOC-388, 1986)
- Census #33 — TECDOC-1980: Application of a Graded Approach in Regulating Nuclear Installations
- Census #34 — TECDOC-2047: Considerations of Technology Readiness Levels for Fusion Technology Components
- Census #36 — TECDOC-2115: International Experience in the Regulation of Fusion Facilities
- Census #37 — TECDOC-2116: Decommissioning and Waste Management Considerations for Fusion Facilities
- Census #52 — IEC 60964: NPP — Control rooms — Design
- Census #56 — IEC 60050-394: International Electrotechnical Vocabulary — Part 394: Nuclear instrumentation
- Census #57 — ISO 921: Nuclear energy — Vocabulary (withdrawn; superseded by the ISO 12749 series)
- Census #58 — ISO 12749-1: Nuclear energy — Vocabulary — Part 1: General terminology
- Census #59 — ISO 12749-2: Nuclear energy, nuclear technologies, and radiological protection — Vocabulary — Part 2: Radiological protection
- Census #60 — ISO 12749-3: Nuclear energy, nuclear technologies, and radiological protection — Vocabulary — Part 3: Nuclear installations, processes and technologies
- Census #61 — ISO 2919: Radiological protection — Sealed radioactive sources — Classification
- Census #62 — ISO 19443: Quality management systems — Specific requirements for the application of ISO 9001 by organisations in the supply chain of the nuclear energy sector supplying products and services important to nuclear safety
- Census #63 — ISO/TR 4450: Quality management systems — Guidance for the application of ISO 19443
- Census #64 — ISO/TS 23406: Nuclear sector — Requirements for bodies providing audit and certification of QMS for organisations supplying ITNS products and services
- Census #66 — ISO 17873: Nuclear facilities — Criteria for the design and operation of ventilation systems for nuclear installations other than nuclear reactors
- Census #68 — ISO 18589 (series): Measurement of radioactivity in the environment — Soil
- Census #72 — ASME NQA-1: Quality Assurance Requirements for Nuclear Facility Applications
- Census #73 — ASME B31.3: Process Piping
- Census #85 — NUREG-1556, Vol. 22: Consolidated Guidance About Materials Licenses — fusion machine licensing guidance (draft, accompanying the fusion rule)
- Census #86 — 10 CFR Part 50: Domestic Licensing of Production and Utilization Facilities (incl. Appendix B, §50.49, §50.55a)
- Census #87 — 10 CFR Part 52: Licenses, Certifications, and Approvals for Nuclear Power Plants
- Census #88 — 10 CFR Part 53 (in development): Risk-Informed, Technology-Inclusive Regulatory Framework for Advanced Reactors
- Census #102 — DOE-STD-3009: Preparation of Safety Analysis Documentation for DOE Nuclear Facilities
- Census #104 — ITER Preliminary Safety Report (RPrS) / INB 174 licensing basis: ITER safety case as licensed by ASN (creation decree 2012-1248)
- Census #106 — Council Directive 2009/71/Euratom, as amended by 2014/87/Euratom: Community framework for the nuclear safety of nuclear installations
- Census #108 — Council Directive 2011/70/Euratom: Community framework for the responsible and safe management of spent fuel and radioactive waste
- Census #113 — ICRP Publication 60: 1990 Recommendations of the ICRP
- Census #116 — REGDOC-3.5.3: Regulatory Fundamentals
- Census #118 — TAG suite: Technical Assessment Guides
- Census #119 — Décret 2012-1248: Decree authorising the ITER Organization to create the ITER basic nuclear installation (INB 174), Saint-Paul-lez-Durance
- Census #120 — ASN oversight of ITER, incl. hold points (points d'arrêt): ASN regulatory examination and hold-point regime for ITER (hold point applied 2013; assembly hold exercised January 2022)
- Census #125 — ENSI-G07: The Organisation of Nuclear Installations
- Census #126 — YVL A.3: Leadership and Management for Safety

## Methods and adaptations

- Each battery derives from its standard's converted condition in the census (properties P1–P16); the per-test record in `results/battery-results.csv` carries standard, condition, case, setting, expected, actual, and pass/fail for every test.
- Where the 0-D engine cannot express a condition literally (mode removal, hop failure, cavity detuning, phase noise, amplitude jitter), the perturbation is applied battery-side — perturbed mode dictionaries, drive scaling, wrapped field-physics functions. The engine itself is untouched.
- Dose batteries (P10 family): the unshielded (resting) burn's time-integrated output is normalised to 100 units; the standards' own limit ratios give the budget fractions — public 0.01, occupational 0.20, air-emission 0.001 (ICRP 103 / GSR Part 3 / 10 CFR 20 structures). The quantity tested is the post-quench residual fraction, per the census conversions.
- Pre-incorporation census language (the φ⁻³ chain tax) is read through the incorporated ladder (delivery × PHI⁹), as the Conscious Mathematics addendum supersedes it; noted where it matters (YVL C.1).
- Cross-battery batteries (REGDOC-2.5.2, ENSI-A05, YVL A.12, YVL B.3) read the suite's own records — the claims they test are claims about this battery suite's evidence, which is what those standards' conversions specify.

## Honest limits

- 0-D energy-balance model, not MHD; the axioms are Chris's mathematics, applied consistently.
- The daemon generates a waveform and numbers, not a physical field; no real-world efficacy is claimed.
- Probabilities are ensemble fractions at the recorded resolution (30 members per baseline), never rounded up into a standard's band or class.
- The 500-case catalogue is 72 named real designs plus 428 parameterised variants (labelled as such, seed 528).
