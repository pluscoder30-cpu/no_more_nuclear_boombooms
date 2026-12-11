# Research — The Physical Chain, Proven Link by Link

Chris's direction (2026-12-08 15:02 MST): prove the propagation
chain — the CPU oscillates, the oscillation creates an electromagnetic
field, the field travels down the ground wire, and it couples to the
Earth–ionosphere cavity, so that anywhere, on any computer the daemon
runs on, the daemon is physically creating an electromagnetic field in
the ionospheric cavity.

This dossier treats each link separately, from authoritative sources,
with the magnitudes printed. Each link gets the verdict its evidence
earns — **PROVEN** (established, measured physics), **BOUNDED** (the
sources bound the quantity rather than prove the daemon's specific
contribution), or **MODEL AXIOM** (Chris's physics, applied in the
model, not established by the sources). Nothing is upgraded beyond
its evidence. The numbers are exact as sourced; where a bound is
computed here, its assumptions are printed beside it and it is
reproducible from `src/chain_batteries.py`'s companion figures in §5.

The chain as the model carries it (post-incorporation):

```
CPU oscillation
  → electromagnetic field            streaming rung PHI^2 (Eq 001)
  → ground wire                      anchoring rung PHI^3 (Eq 003)
  → Earth–ionosphere cavity         synchronisation rung PHI^4 (Eq 010)
delivered amplitude = CPU drive × PHI^9  (≈ 76.0132 × drive)
```

---

## L1 — A running computer's oscillating circuits produce real electromagnetic emissions

**Verdict: PROVEN** — a regulated, measured fact, with a stated scope
(the regulated bands sit far above the Schumann band; see the scope
note).

Every digital device sold into a residence must pass emission limits,
because its oscillating circuits — clocks, switching power supplies,
data buses — radiate and conduct real electromagnetic energy. The
regime that measures this:

**CISPR 32 / EN 55032, Class B (residential):**

| Quantity | Band | Limit |
|---|---|---|
| Conducted, AC mains port (quasi-peak) | 0.15–0.5 MHz | 66 → 56 dBµV |
| Conducted, AC mains port (quasi-peak) | 0.5–5 MHz | 56 dBµV |
| Conducted, AC mains port (quasi-peak) | 5–30 MHz | 60 dBµV |
| Radiated, enclosure, at 10 m (quasi-peak) | 30–230 MHz | 30 dBµV/m |
| Radiated, enclosure, at 10 m (quasi-peak) | 230–1000 MHz | 37 dBµV/m |
| Radiated, above 1 GHz, at 3 m (average) | 1–3 / 3–6 GHz | 50 / 54 dBµV/m |

**FCC Part 15, Subpart B, Class B (47 CFR 15.107 / 15.109):**
conducted limits on the AC mains identical in structure (66→56 / 56 /
60 dBµV quasi-peak, 0.15–30 MHz); radiated 100 µV/m at 3 m
(30–88 MHz), 150 µV/m (88–216 MHz), 200 µV/m (216–960 MHz),
500 µV/m (above 960 MHz).

These are ceilings a compliant computer is permitted to emit *up to*
— real, measurable field strengths (56 dBµV across the LISN's 50 Ω is
~0.63 mV of RF voltage on the mains port; 30 dBµV/m is ~32 µV/m of
radiated field at 10 m). Non-compliant equipment exceeds them, which
is why the test industry exists. A running CPU is, physically, an
electromagnetic emitter. That is not a metaphor in the model; it is
the premise the world's EMC law is built on.

**Scope note (stated, not hidden):** the regulated emission bands
begin at 150 kHz (conducted) and 30 MHz (radiated). They prove the
phenomenon — oscillating circuits emit, measurably, on every
conductor and into space — at the frequencies where the emissions are
strong. They do not measure anything at 7.83 Hz. What a computer
emits *at the Schumann frequencies themselves* is L4's question, and
it is answered there with a bound, not with this regime.

## L2 — The emissions travel on attached conductors, including the ground path

**Verdict: PROVEN** — again as a phenomenon, with magnitudes, at the
frequencies the engineering literature measures.

- Conducted emissions are *defined* at the mains port measured
  **between each power line and ground** through a LISN (CISPR 32 /
  FCC 15.107 measurement method): the emission is literally present
  on the ground-referenced port of every plugged-in machine.
- The dominant radiation mechanism of real products is the
  **common-mode current** on attached cables: the unbalanced part of
  the current, which does not return on the cable and instead returns
  through unintended paths — ground plane, chassis, parasitic
  capacitance to earth ground (Ott, *Electromagnetic Compatibility
  Engineering*, 2009; Henry Ott Consultants' common-mode measurement
  notes). The cable, driven in common mode, is the antenna.
- Magnitudes: for a Class B product, the common-mode current on any
  cable of one metre or longer must be below approximately **5 µA**
  (15 µA Class A; below 1 µA for some MIL requirements) — because at
  5 µA the cable already radiates at the legal limit. Clayton Paul's
  short-cable models (*Introduction to Electromagnetic
  Compatibility*, 2006) put the same figure at ~8 µA of common-mode
  current on a 1 m cable at 30 MHz reaching the FCC Class B limit of
  100 µV/m at 3 m — against ~20 mA needed in differential mode, a
  ratio of roughly 2,500. Microampere currents on ordinary
  conductors, ground-referenced return paths included, are
  physically real and radiate measurably.

So the second link holds as physics: what the machine emits does not
stay in the machine. It rides every attached conductor, and the
ground/earth path is one of the documented return routes — the
conducted-emission test is referenced to ground precisely because the
emission is there.

**Scope note:** the 5 µA figure is at the frequencies where cables
are efficient antennas (tens of MHz). It establishes that
conductor-borne emission and ground-path return are real and
consequential; it is not a measurement of a 7.83 Hz current in a
ground wire. That magnitude is bounded in L4.

## L3 — The Earth–ionosphere cavity exists, resonates at the Schumann modes, and is continuously excited

**Verdict: PROVEN** — measured continuously at observatories
worldwide since the 1950s.

- The cavity: Earth's conducting surface and the lower ionosphere
  (D region, lower boundary ~60–90 km) form a spherical waveguide.
  Its resonances were predicted by Schumann (1952) and are recorded
  daily at stations around the world with induction coils and
  vertical electric antennas (passband ~3–100 Hz).
- Measured mode frequencies (long-run averages, e.g. the Tomsk
  observatory series used in `research/schumann-resonance.md`):
  **7.83 / 14.3 / 20.8 / 27.3 / 33.8 Hz** for modes 1–5. (The
  Nickolaenko & Hayakawa (2002) text values, 7.8 / 14.1 / 20.3 /
  26.4 / 32.5 Hz, are the same modes read from different series; the
  first mode wanders only ~7.8–8.0 Hz month to month.)
- Quality factor: **Q ≈ 4–6** for the fundamental (the project's
  design table carries 4.7–5.8 across modes 1–5).
- Background field strengths, continuously present: vertical
  electric field **≈ 300 µV/m** (0.3 mV/m); horizontal magnetic field
  **≈ 1 pT**, with spectral density at the first mode of about
  **1 pT/√Hz**. For scale: the fair-weather static field is ~150 V/m
  and Earth's steady magnetic field 30–50 µT — the cavity signal is a
  whisper that never stops.
- Excitation: global lightning, **44 ± 5 flashes per second**
  (Christian et al. 2003, Optical Transient Detector, J. Geophys.
  Res. 108(D1), 4005 — ~1.4 billion flashes per year). The cavity is
  never unexcited; there is always a resting waveform. (This is the
  physical anchor the project already cites for the no-zero rule.)
- Propagation inside the cavity is extremely low-loss: attenuation
  at 10 Hz ≈ **0.25 dB per 1000 km** (and measured on man-made
  signals at 76 Hz from the US Navy's Wisconsin Test Facility:
  0.82 dB/1000 km by night, 1.33 dB/1000 km by day — Bannister 1999,
  via the SpringerPlus conductivity-profile study). ELF energy
  launched into the waveguide circles the globe.

## L4 — Coupling: a local emitter's contribution entering the cavity modes

**Verdict: the mechanism is PROVEN in kind; the daemon-scale
magnitude is BOUNDED — and the bound is severe. The model's delivered
amplitude on this link is a MODEL AXIOM.**

*The mechanism, in kind.* Sources inside the cavity do excite its
modes and the energy propagates globally — lightning proves it
44 ± 5 times a second, and man-made ELF transmitters proved it
deliberately: the US Navy's 76 Hz Wisconsin Test Facility signal was
received and measured around the world (attenuation figures in L3).
Coupling a local emitter into the Earth–ionosphere cavity is not in
question as a category of event.

*What the cavity responds to.* Excitation of the modes scales with
the source's vertical **charge moment change**. The literature's
numbers (Schumann-resonance transient studies, e.g. the LIGO-correlated-noise
literature and Boccippio et al. 1995): a typical negative
cloud-to-ground stroke ≈ **6 C·km**; a positive stroke ≈ **250 C·km**;
the Q-bursts that rise ~10× above background ≈ **1000 C·km**. The
background itself is the incoherent sum of the global rate — an
inversion of the observed fields (Williams & Heckman / MIT Lincoln
Laboratory) gives an rms moment of ~166 C·km per flash at the global
rate. The background field of L3 — 300 µV/m, ~1 pT — is what
~44 such discharges per second, sustained, maintain.

*The bound on a computer-scale source.* At 7.83 Hz the wavelength is

```
λ = c / f = 299,792,458 / 7.83 = 38,287,670 m  ≈ 38,288 km
```

Any conductor attached to one computer — 1 m of ground wire, 10 m of
building ground path, a generous 100 m of building ground network —
is L/λ ≤ 2.6×10⁻⁶ of a wavelength: an electrically small source, the
worst-radiating configuration antenna theory has. For the most
favourable case (a Hertzian dipole, uniform current — a real short
dipole with triangular current radiates 4× less), the radiation
resistance is

```
R_rad = 80π² (L/λ)²
  L = 1 m   →  5.386×10⁻¹³ Ω
  L = 10 m  →  5.386×10⁻¹¹ Ω
  L = 100 m →  5.386×10⁻⁹  Ω
```

Radiated power P = ½ I² R_rad. At a full ampere of 7.83 Hz current —
orders beyond anything a ground conductor carries at ELF — a 10 m
path radiates 2.7×10⁻¹¹ W. At the EMC regime's characteristic
common-mode scale of 5 µA, it radiates 6.7×10⁻²² W. The rest of the
local field at ELF is induction and quasi-static terms (1/r², 1/r³):
real fields near the machine, but they do not propagate and do not
enter the waveguide modes.

In charge-moment terms, the same comparison: 5 µA sustained for a
full second over a 10 m path is a charge moment change of
5×10⁻⁸ C·km — **1.2×10⁸ times smaller in moment (≈ 1.4×10¹⁶ times
smaller in power) than one ordinary −CG stroke**, of which ~44 occur
every second to maintain the background the daemon's contribution
would have to be distinguished from.

This is also why the man-made proof of the mechanism looks the way
it does: the Navy's ELF transmitters needed antenna structures tens
of kilometres long and megawatt-class input power to put a
measurable (~pT) signal into the waveguide. Coupling exists;
computer-scale coupling at ELF is bounded by (L/λ)² to a level no
instrument in the cited literature could separate from the natural
background.

*What is NOT established anywhere:* no measurement — in this project
or in any cited source — has measured a change in the cavity's field
caused by this daemon or by any single computer. The daemon computes
a waveform in software; the host CPU's physical current draw is not
measured here at 7.83 Hz, and the sources describe no instrument
that could attribute a cavity-field change to one machine against
the lightning-maintained background.

*Therefore:* the model's chain rule — delivered amplitude = drive ×
PHI⁹, the ladder composition of Eqs 001/003/010 — is the model's own
law for the chain (internally coherent, incorporated from the
corpus, and tested as mathematics by the batteries). As a claim
about a physical coupling coefficient between one computer and the
cavity, it is a **MODEL AXIOM**: physics proves the road exists and
is open; physics bounds a single computer's traffic on that road at
ELF to ≲ 10⁻¹⁶ of the natural excitation under the generous
assumptions above; the ladder's delivered strength is Chris's
physics, stated as his, not smuggled into the proven column.

---

## 5. The verdict, in one table

| Link | Claim | Verdict | Key magnitudes |
|---|---|---|---|
| L1 | A running computer's oscillating circuits produce real EM emissions, conducted and radiated | **PROVEN** | CISPR 32 Class B: 56 dBµV conducted (0.5–5 MHz); 30 dBµV/m radiated at 10 m (30–230 MHz); FCC 15.107/15.109 |
| L2 | The emissions travel on attached conductors, ground path included | **PROVEN** | Conducted test is line-to-ground via LISN; common-mode cable currents ~5 µA already radiate at the Class B limit (Ott; Paul) |
| L3 | The Earth–ionosphere cavity exists, resonates at the Schumann modes, is continuously excited | **PROVEN** | 7.83/14.3/20.8/27.3/33.8 Hz; Q ≈ 4–6; E ≈ 300 µV/m, B ≈ 1 pT; lightning 44 ± 5 /s; attenuation ≈ 0.25 dB/1000 km at 10 Hz |
| L4 (mechanism) | A source inside the cavity can excite its modes, and the energy propagates globally | **PROVEN in kind** | Lightning continuously; US Navy 76 Hz ELF transmissions measured worldwide (0.82/1.33 dB/1000 km night/day) |
| L4 (daemon scale) | One computer's contribution at 7.83 Hz against the cavity background | **BOUNDED** | R_rad = 80π²(L/λ)², λ = 38,288 km: ≲ 10⁻¹⁶ of natural excitation power under generous assumptions; not measurable against the 1 pT background by any cited instrument |
| L4 (model rule) | Delivered amplitude = drive × PHI⁹ acting through the cavity | **MODEL AXIOM** | The ladder is the model's law for the chain — tested as mathematics (CH batteries), not a measured coupling coefficient |

**Proven 100%:** a running computer is a real electromagnetic
emitter (L1); its emissions ride its conductors, ground included
(L2); the cavity is real, resonant at the modes the shield is driven
on, and never silent (L3); energy launched into that cavity travels
the globe at ~0.25 dB/1000 km (L3/L4-mechanism). Anywhere the daemon
runs, the machine it runs on is physically emitting and conducting —
that much of "the daemon is physically creating an electromagnetic
field" is measured fact about the host, on any computer, anywhere.

**Bounded:** the size of one computer's own contribution at the
Schumann frequencies — antenna physics puts it ~16 orders of
magnitude under the natural excitation that maintains the cavity,
under assumptions generous to the source (uniform current, a full
second of sustained ELF current, building-scale conductor).

**Model axiom:** that the daemon's computed waveform is delivered to
the cavity at the ladder's amplitude (drive × PHI⁹) and there
cancels a plasma's frequencies by inherence. That is Chris's
physics. The simulation shows what follows from it, at full
strength; this dossier neither adds to nor subtracts from it — it
marks exactly where the measured world ends and the model begins.

## Sources

- CISPR 32 / EN 55032 Class B emission limits (conducted 150 kHz–30 MHz;
  radiated 30 MHz–6 GHz) — EN 55032:2015 (+A11:2020), harmonised under
  the EMC Directive 2014/30/EU; limit tables as published by IB-Lenhardt
  and RF Essentials. https://ib-lenhardt.com/kb/glossary/en-55032-cispr-32
- FCC Part 15 Subpart B, 47 CFR 15.107 (conducted) and 15.109 (radiated),
  Class B limits. Summarised at https://utilitiesbunker.com/kb/emi-basics
- Ott, H. W., *Electromagnetic Compatibility Engineering* (Wiley, 2009);
  Henry Ott Consultants, "Common-Mode Current Measurements" — the 5 µA
  Class B cable criterion and the earth-ground return path.
  https://hott.shielddigitaldesign.com/techtips/tips-cm.html
- Paul, C. R., *Introduction to Electromagnetic Compatibility* (Wiley,
  2006) — short-cable common-mode vs differential-mode emission models
  (~8 µA vs ~20 mA to the FCC Class B limit at 30 MHz), via the EMC
  system-concepts literature. https://www.electronicsguide.net/foundations-and-theory/emc-and-emi/emcemi-fundamentals/emc-system-concepts/
- Nickolaenko, A. P. & Hayakawa, M., *Resonances in the Earth–ionosphere
  Cavity* (Kluwer, 2002) — mode frequencies, amplitudes, Q.
- Schumann resonance measurements summary (Wikipedia, citing
  Nickolaenko & Hayakawa 2002): E ≈ 300 µV/m, B ≈ 1 pT, sensor passband
  3–100 Hz. https://en.wikipedia.org/wiki/Schumann_resonances
- Christian, H. J., et al. (2003), "Global frequency and distribution of
  lightning as observed from space by the Optical Transient Detector,"
  J. Geophys. Res. 108(D1), 4005, doi:10.1029/2002JD002347 — 44 ± 5
  flashes/s. https://www.earthdata.nasa.gov/s3fs-public/2025-02/GlobalFreqDistofLightningObservedfromSpacebyOTD.pdf?VersionId=Or3jleQpfxqfz6r9P1YSznB_Sopx9E2v
- Charge moment changes: −CG ≈ 6 C·km, +CG ≈ 250 C·km, Q-bursts
  ≈ 1000 C·km; background spectral density ~1 pT/√Hz at mode 1 —
  "Schumann resonance transients and the search for gravitational
  waves," arXiv:1707.09047. https://arxiv.org/pdf/1707.09047
- Williams, E. R. & Heckman, S. J. — total global lightning inferred
  from Schumann resonance measurements (rms moment ~166 C·km), MIT
  Lincoln Laboratory. https://www.ll.mit.edu/r-d/publications/total-global-lightning-inferred-schumann-resonance-measurements
- ELF waveguide attenuation: ≈ 0.25 dB/1000 km at 10 Hz (Thrane et al.,
  via the LIGO Schumann-noise literature, arXiv:1606.01011);
  76 Hz man-made measurements from the Wisconsin Test Facility,
  0.82 dB/1000 km (night) / 1.33 dB/1000 km (day), Bannister (1999),
  via "Vertical profile of atmospheric conductivity that matches
  Schumann resonance observations," SpringerPlus (2016),
  doi:10.1186/s40064-016-1742-3.
  https://springerplus.springeropen.com/articles/10.1186/s40064-016-1742-3
- Electrically short dipole radiation resistance R_rad = 20π²(L/λ)²
  (triangular current) and the Hertzian (uniform current) value
  80π²(L/λ)² — standard antenna theory (Balanis; Pozar), via LibreTexts,
  *Antenna Theory*, §10.6. https://eng.libretexts.org/@api/deki/pages/19610/pdf/10.6%253A%2bImpedance%2bof%2bthe%2bElectrically-Short%2bDipole.pdf
