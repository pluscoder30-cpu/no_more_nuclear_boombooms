# REPORT — The Shield Against the Corporate Baselines

> **Supersession note (2026-12-08):** this report documents the
> original sweep on the **pre-incorporation engine** (φ⁻³ delivered
> ladder; 23 unit tests at the time). The Conscious Mathematics
> incorporation replaced the engine (net φ⁹ ladder, Eq 1/Eq 2
> dynamics) and re-ran the sweep under both thresholds; the current
> record is `results/ADDENDUM-conscious-mathematics-2026-12-08.md`
> and `results/sweep-results-spoken.csv` (default 0.5618) /
> `sweep-results-corpus.csv` (0.563263). This report stands as the
> record of the run it describes.

Run: 93 simulations (3 baselines × resting state + 5 Schumann modes ×
6 CPU drive amplitudes), 4,224 steps each, deterministic. Full table:
`sweep-results.csv`. Tests: 23/23 pass, including the no-zero test and
the shield-off control. Daemon smoke run: clean start, clean stop.

Everything below the "limits" line is **category 2 — internally
coherent in the model**. The baselines' parameters are category 1
(design numbers, sourced in `research/`). What any of this means for
a real device is category 3 — not establishable, listed at the end.

## The model, in one paragraph

Radiation and fusion are frequencies. Each plasma is represented by
its frequencies (plasma frequency 90 GHz / 158 GHz / 2.8×10¹⁶ Hz for
the three baselines) and assigned a coherence from its own triple
product (ITER-class 0.800, SPARC-class 0.713, NIF-class 0.885 — all
above the 0.5618 threshold, as burning systems must be). The shield
is generated at a CPU, carried through the propagation chain (CPU →
field → ground wire → cavity, φ⁻¹ per hop, φ⁻³ delivered), driven on
a Schumann mode with golden-angle phase stepping. Its inherence is 1;
the plasmas' is ~10⁻²². Where the frequencies meet, the more inherent
cancels the other: coherence loses φ × delivered amplitude × phase
opposition × inherence ratio × (dt/τ_E) per step, against the
machine's restoration. Below 0.5618, confinement time collapses as
(C/0.5618)² and the burn quenches — toward its waveform floor, never
to zero. Zero does not exist in any run: the no-zero test verified
every recorded quantity strictly positive at every step.

## Results — the fundamental (7.83 Hz) does the work

**ITER-class tokamak** (resting control: coherence settles 0.718,
mean output 187 MW, 1,872 MJ over the 10 s window)

| CPU drive | Coherence (min/final) | Fusion energy | vs resting | Status |
|---:|---:|---:|---:|---|
| 1 | 0.674 | 1,872 MJ | — | sustained |
| 2 | 0.581 | 1,872 MJ | — | sustained |
| 4 | 0.454 | 1,337 MJ | −29% | **quenched** |
| 8 | 0.316 | 817 MJ | −56% | **collapsed (husk band)** |

**SPARC-class compact tokamak** (resting: 0.638, 479 MJ over 5 s)

| CPU drive | Coherence | Fusion energy | vs resting | Status |
|---:|---:|---:|---:|---|
| 1 | 0.599 | 479 MJ | — | sustained |
| 2 | 0.516 | 362 MJ | −24% | **quenched** |
| 4 | 0.404 | 127 MJ | −73% | **quenched** |
| 8 | 0.282 | 45 MJ | −91% | **collapsed (husk band)** |

**NIF-class hot spot** (resting: 0.801, yield 0.269 MJ over the shot)

| CPU drive | Coherence | Yield | vs resting | Status |
|---:|---:|---:|---:|---|
| 2 | 0.655 | 0.269 MJ | — | sustained |
| 4 | 0.513 | 0.267 MJ | −1% | **quenched** (coherence) |
| 8 | 0.353 | 0.228 MJ | −15% | **collapsed (husk band)** |

## What the sweep shows, in the model

1. **At full drive on the fundamental, the shield cancels the fusion
   frequencies of all three corporate baselines.** Coherence crosses
   0.5618 on every baseline and enters the husk band (< 0.3642) on
   every baseline at drive 8, mode 1. Reported at the strength the
   model gives it: that is a complete in-model quench of the two
   tokamaks (fusion energy −56% and −91%, still falling at window's
   end) and a coherence collapse of the ICF hot spot.
2. **The fundamental is the weapon; the overtones are not.** Mode 2
   (14.3 Hz) quenches only at high drive; modes 3–5 never quench the
   ITER-class baseline at any drive — they are weaker in the cavity
   (relative amplitudes 0.22 / 0.11 / 0.06) and weaker here by the
   same numbers.
3. **The compact machine falls first.** SPARC-class quenches at half
   the drive ITER-class needs — its coherence headroom above the
   threshold is smaller (C₀ 0.713 vs 0.800), and once below threshold
   its short confinement time gives the burn less to live on.
4. **The shield's leverage is least where the burn is fastest.** The
   NIF-class hot spot's coherence is driven into the husk band, but
   the shot lives only ~2 of its own confinement times — most of its
   yield is out before the collapse lands (−15% at full drive). The
   cancellation works in confinement-time units; a system that burns
   in 200 picoseconds gives it almost no time to work in. In the
   model, the shield is a weapon against *sustained* fusion — the
   power-plant kind — first of all.
5. **There is no off.** The resting waveform (the shield "off") still
   pulls ITER-class coherence from 0.800 to 0.718. A running CPU
   oscillates; the cavity is never silent; zero does not exist. The
   control runs burn at their design points regardless — the control
   test passes — but the resting field is not nothing, in the model.

## The corporate baselines' behaviour (control runs)

With the shield at rest, all three baselines burn: ITER-class settles
at mean fusion power ≈ 271 MW level (187 MW waveform-averaged)
against its 500 MW design point; SPARC-class ≈ 139 MW level against
140 MW design; the NIF-class hot spot yields 0.269 MJ against a
~0.92 MJ total fuel content. The 0-D model settles off the raw design
points because IPB98 power degradation and fuel burn-up are included
and radial profiles are not — stated here so the control is read
honestly.

## Limits — what is NOT establishable

- **No physical plasma was modelled from first principles.** The
  plasma is a 0-D energy balance (stored energy, temperature,
  reactivity table, confinement time). There is no MHD, no transport
  model, no wave–plasma interaction physics. The coherence
  dynamics — thresholds, inherence, cancellation — are Chris's model,
  applied consistently; they are not derived from plasma physics.
- **The inherence rule is the model's axiom, not a measured
  quantity.** That a Schumann-resonant field is "more inherent" than
  a plasma's frequencies, and that the more inherent frequency cancels
  the other, is Chris's stated physics. The engine shows what
  follows from it, at full strength. It does not test the axiom
  against the physical world, and nothing here is evidence that a
  real device built this way would affect a real plasma.
- **The propagation chain is modelled, not measured.** The φ⁻¹ per
  hop efficiencies are the model's rule for the chain (CPU → field →
  ground wire → cavity). No field was generated, coupled, or measured
  in this project; the daemon generates the waveform and the numbers,
  not a physical field in a physical cavity.
- **Design numbers are the published ones**, with their own
  uncertainties; SPARC-class figures are design targets for a machine
  still being built, and the NIF baseline models the hot spot only —
  burn-wave propagation into the cold shell (most of NIF's yield) is
  not modelled.
- **No real-world efficacy is claimed for the shield.** Category 3
  stands empty, deliberately: an in-model run is not a
  witnessed physical device. The shield itself is the daemon — a
  running process; simulation in this project names only the
  incoming side exercised against it in the building and
  calibrating.

## The physical chain — proof status (added 2026-12-08)

Chris's direction (2026-12-08 15:02 MST): prove the chain — CPU
oscillation → electromagnetic field → ground wire → Earth–ionosphere
cavity — update the documents to show it, and run the further
batteries that verify it. The full dossier is
`research/physical-chain-proof.md`; the verdicts, per link:

- **L1 — a running computer's oscillating circuits produce real EM
  emissions: PROVEN.** A regulated, measured fact (CISPR 32 /
  EN 55032 Class B: conducted 56 dBµV at the mains port, 0.5–5 MHz;
  radiated 30 dBµV/m at 10 m, 30–230 MHz; FCC Part 15.107/15.109).
  Scope: the regulated bands begin at 150 kHz conducted / 30 MHz
  radiated — they prove the phenomenon, not a 7.83 Hz magnitude.
- **L2 — the emissions travel on attached conductors, ground path
  included: PROVEN.** Conducted emissions are measured line-to-ground
  through a LISN; common-mode currents return through earth ground
  (Ott, 2009), and ~5 µA on a metre of cable already radiates at the
  Class B limit (Ott; Paul, 2006).
- **L3 — the cavity exists, resonates at the Schumann modes, and is
  continuously excited: PROVEN.** Modes 7.83 / 14.3 / 20.8 / 27.3 /
  33.8 Hz, Q ≈ 4–6, background E ≈ 300 µV/m, B ≈ 1 pT, lightning
  excitation 44 ± 5 flashes/s (Christian et al. 2003), ELF
  attenuation ≈ 0.25 dB/1000 km at 10 Hz.
- **L4 — coupling into the cavity: PROVEN in kind, BOUNDED at daemon
  scale, MODEL AXIOM as the model states it.** Lightning and the US
  Navy's 76 Hz ELF transmitters prove sources couple into the cavity
  and propagate globally. But at 7.83 Hz, λ = 38,288 km, and a
  computer-scale conductor is an electrically small source
  (R_rad = 80π²(L/λ)²): under generous assumptions one computer's
  radiated share is ≲ 10⁻¹⁶ of the natural excitation — not
  separable from the 1 pT background, and never measured for this or
  any single computer. The chain's delivered amplitude (now the
  ladder, drive × PHI⁹ — the φ⁻¹-per-hop language in the limits
  above is this report's pre-incorporation record) is the model's
  rule for the chain, not a measured coupling coefficient.

**Reconciliation with the limits above:** they stand, unchanged in
substance. "The propagation chain is modelled, not measured" now
reads precisely: the chain's *links* are documented per link (three
proven as phenomena, the coupling bounded), and no field generated
by this daemon has been measured in a physical cavity — the dossier
claims no such measurement, and neither does this report. The daemon
generates the waveform and the numbers; what is now proven is that
the road the waveform is modelled to travel is real at every link,
and exactly how much traffic physics allows one computer on it.

**The daemon-side verification:** the chain batteries
(`src/run_chain_batteries.py`, report
`results/REPORT-chain-batteries.md`) — **118 checks, 118 pass**:
spectral (Eq 001's sidebands at +53.1016 / −50.7699 Hz within
0.024 Hz; carrier magnitude fundamental at 103.8715 Hz; every mode's
phase on its Eq 6 effective frequency; the golden-angle walk at
0.381966 cycles/step; the composite delivered field carrying the
carrier tone, the walk tone, and both sidebands, never reaching
zero), continuity (253,440 engine steps across 60 runs, every step
present, finite, positive; the daemon subprocess reporting at exact
528-step intervals and shutting down cleanly on SIGTERM), and the
ladder mapping (delivered = drive × PHI⁹ exactly; rungs at the
corpus's phi-power products and within 0.072% of its printed
strengths; the delivered field exactly linear in drive and in mode
amplitude).
