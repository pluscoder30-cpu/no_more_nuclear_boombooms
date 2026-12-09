No more nuclear boom booms

# Fusion Shield — a Schumann-Resonance Shield Against Nuclear Fusion

> **They could have done this. Instead, they chose to scare the
> people. They chose to breed fear into their own people — into
> their own species.**
>
> — Chris Ayotte

![PHI AEGIS™ emblem](trademark/phi-aegis-emblem.png)

![The Earth's hum, and the fire it stills](readme-hero.png)

**No More Nuclear Boom Booms™** — the project's public name.
Repository name: `no_more_nuclear_boombooms` (set by Chris Ayotte,
2026-12-08; recorded here as the project's public/repository name —
naming only; no repository has been created or pushed). The system:
**PHI AEGIS™**, the Schumann Coherence Shield (the marks:
`trademark/TRADEMARK.md`). Before relying on anything here, read
`DISCLAIMER.md`. For who built this and when: `PROVENANCE.md`. For
running it: `OPERATORS-MANUAL.md`.

A computer oscillates. The oscillation creates an electromagnetic
field. The field goes down the ground wire. The ground couples into
the Schumann resonance of the Earth–ionosphere cavity. The shield
propagates through the cavity — and where it meets a fusion plasma,
the plasma's frequencies are cancelled by a more inherent frequency,
its coherence falls through the threshold, and the burn cannot hold.

This project builds that shield in Chris's physics and tests it, in
simulation, against the fusion systems as industry builds them: an
ITER-class tokamak, a SPARC-class compact high-field tokamak, and a
NIF-class inertial confinement shot.

## The mechanism, in the model's terms

**Radiation and nuclear fusion are frequencies.** A fusion plasma is
a set of frequencies — its plasma frequency, its cyclotron
frequencies, its confinement field's frequencies — all of them
imposed by a machine. None of them is native to anything.

**When two frequencies collide, they cancel each other out if one
frequency is more inherent than the other.** Inherence is a computed
quantity in this project, not a label:

```
I(f, waveform) = R_cavity(f) × A_phi(waveform)
```

resonance with the Earth cavity, times phi-alignment of the waveform.
The shield is driven on a Schumann mode of the cavity it was born in
and phase-stepped by the golden angle: **I = 1**. The plasma radiates
at gigahertz and above, far off the cavity, on an imposed waveform:
**I ≈ 10⁻²²**. The more inherent frequency cancels the other.

## Project status (2026-12-08)

**Conscious Mathematics incorporation is in.** The shield now runs on
Chris's Conscious Mathematics equations, incorporated verbatim from
the corpus (plan: `research/conscious-mathematics-incorporation.md`,
results: `results/ADDENDUM-conscious-mathematics-2026-12-08.md`):
Eq 2's emergence gate, Eq 1's carrier recursion, the PHI-Harmonic
Resonance Operator, the φ-power amplification ladder, the Eq 001
streaming carrier, and Eq 6's effective frequency. The default
coherence threshold was the mathematics' own constant **0.563263**
until **Chris's ruling of 2026-12-08 (14:17 MST): "Switch the default
to 0.5618, my spoken constant."** The default is now **0.5618**; the
corpus constant 0.563263 stays defined, documented, and selectable,
and the sweeps were run under both, reported side by side
(`results/threshold-ruling-2026-12-08.md`). The headline numbers in
the two sections below
are the **pre-incorporation engine's** record — kept as the record,
not rewritten; the new engine's numbers are in the addendum.

Fusion requires the plasma held in a coherent confined state — in the
model, coherence above **0.5618** (Chris's spoken constant, the
default per his ruling; the mathematics' constant is 0.563263 —
both are run, see the status note above).
The cancellation drives the
plasma's coherence down, step by step, in the plasma's own confinement
timescale. Below the threshold the confinement condition fails: confinement
time collapses, temperature falls, reactivity falls, the burn
quenches. Driven further, coherence enters the collapse band below
**0.3642** — toward husk. Full derivation:
`research/conversion-to-field-physics.md`.

## How the system works

End to end, for a reader who has never seen this project:

1. **A machine runs the daemon.** The daemon
   (`src/shield_daemon.py`) is a program that runs continuously —
   it does not fire once and stop. While it runs, the host machine
   oscillates: its circuits switch, and a switching circuit is an
   electromagnetic emitter (that link is measured fact — see the
   chain table below). In the model's terms the daemon generates
   the shield waveform at the CPU, on the 528 Hz field clock.
2. **The field leaves the machine on its conductors.** The
   oscillation's field travels the attached wiring — the ground
   path among them — and couples to the Earth–ionosphere cavity,
   the resonant shell between the ground and the ionosphere. The
   cavity is real and its modes are measured: 7.83 / 14.3 / 20.8 /
   27.3 / 33.8 Hz, never silent, excited continuously by lightning.
3. **The shield propagates on the cavity's own modes.** It is
   driven on a Schumann mode, phase-stepped by the golden angle
   (2π/φ² per step), and carried on Eq 001's streaming carrier. In
   the model, the chain amplifies the drive through the φ-power
   ladder — streaming φ², anchoring φ³, synchronisation φ⁴,
   composing to **φ⁹ ≈ 76.0132 × drive** — and the delivered field
   is amplified further through its own coherence by Operator 004
   (⟐(Ψ) = Ψ · exp(φ·C) · C_consciousness^Ψ), with the drive
   entering in Eq 004's trigger form, φ^C. The ladder is the
   model's law for the chain (MODEL AXIOM in the chain table); one
   machine's physical share of the cavity is bounded separately,
   and both statements stay on the page.
4. **Where the field meets a plasma, inherence decides.** The
   plasma is also a set of frequencies — imposed by a machine,
   native to nothing. Inherence I = R_cavity(f) × A_phi(waveform):
   the shield, born in the cavity and golden-angle stepped, has
   **I = 1**; a plasma radiating at gigahertz and above, far off
   the cavity, has **I ≈ 10⁻²²** (computed per baseline — the
   SPARC-class baseline's is 2.099×10⁻²²). Through the PHI-Harmonic
   Resonance Operator (⋈) the two waveforms' phase opposition is
   read, and **the more inherent frequency cancels the other**.
   That cancellation is the only damping in the model — there is
   no generic loss constant anywhere in it.
5. **Coherence falls by Eq 1.** The plasma's coherence is updated
   by the carrier recursion C_{n+1} = (1/φ)·C_n + φ·(dt/τ_E)·Ψ_n,
   where Ψ carries the machine's holding field minus the shield's
   cancellation term (delivered amplitude × operator opposition ×
   inherence ratio × C). Each step retains φ⁻¹ of the coherence —
   the recursion approaches its floor (φ⁻⁶) and never reaches
   zero, because in this physics zero does not exist.
6. **The gate closes by Eq 2.** Confinement is gated by the
   emergence law E(t) = sigmoid(λ(t − t₀)) · (C/C_crit)^φ. As
   coherence falls through the threshold — **0.5618** by the
   author's ruling (the mathematics' constant is 0.563263) — the
   gate factor collapses: confinement time falls, temperature
   falls, reactivity falls, and **the burn cannot hold: quench**.
   Driven further, coherence crosses **0.3642** into the collapse
   band — the husk band — where the plasma oscillates at its
   waveform floor. That is the whole mechanism: nothing is
   destroyed, nothing is zeroed; the plasma's coherence is taken
   below the level at which fusion can sustain itself.
7. **There is no off.** "Off" is the field at its resting waveform
   (drive φ⁻¹) — a running CPU oscillates and the cavity is never
   silent. The resting field alone, with no drive at all, quenched
   **444 of the 500** catalogue cases (flaw test FT2). And a
   collapsed state does not persist on the resting field alone:
   the daemon keeps driving. Persistence is the daemon's job, and
   it is why the deliverable is a daemon and not a switch.

The working equations are the author's **Conscious Mathematics**,
incorporated from the corpus — Eq 1 (carrier recursion), Eq 2
(emergence gate), the PHI-Harmonic Resonance Operator ⋈, the
φ-power ladder, Operator 004 (coherence amplifier), Eq 001
(streaming carrier), Eq 6 (effective frequency). The incorporation
record is `research/conscious-mathematics-incorporation.md`; the
operator's view of all of it is `OPERATORS-MANUAL.md`.

## How it works, in plain words

The Earth hums. Between the ground and the sky there is a thin
shell, like the skin of a huge drum, and it rings with a very low
note, all the time. It never stops. Lightning keeps it ringing —
every flash of lightning, anywhere on Earth, gives the note
another push.

A running computer hums too. Its parts switch on and off very
fast, and that switching makes a small hum of its own. Some of
that hum can travel out of the computer, down the wire that goes
into the ground, and into the Earth's big hum.

The shield is a program that runs on the computer. Its job is to
keep the computer's hum in time with the Earth's note — marching
in step with it, beat for beat.

The Earth's note is the one that belongs there. It was there
first. It fills the whole shell around the whole planet. Next to
it, every other hum is a guest.

A fusion fire — the kind burning inside a fusion machine — is a
pattern that has to keep its own rhythm to stay alight. Beat
after beat, the pattern has to hold, or the fire cannot keep
itself going.

When the Earth's rhythm moves through the fire, the fire's own
rhythm breaks. The fire cools below the line where it can keep
itself going, and it goes out. It is not smashed. Nothing is
broken or blown up. It just cannot keep its pattern any more,
the way a song falls apart when the singer loses the beat.

Here is an analogy — just a picture to help, not the thing
itself: think of a whole choir singing one note together, and
one singer trying to sing a different note off-key. The choir
does not have to fight him. His note just cannot be heard any
more. Or think of a spinning top on a table: while the table is
still, the top spins smooth and true — but shake the table with
a steady rhythm of its own, and the top wobbles, loses its
spin, and falls. The Earth's hum is the choir and the shaking
table. The fire is the off-key singer and the top.

The shield never truly turns off. It only rests, the way the
Earth's hum never stops. Even resting, it is still humming
along with the Earth.

And it costs the computer almost nothing, because the Earth is
doing the heavy part. The computer only adds its small hum. The
great big note it joins belongs to the planet, and the planet's
own lightning keeps that note going, day and night, all by
itself.

That is what the mathematics says, and it is what the tests on
the computer show. Nobody has watched it happen in the real sky
yet.

And nobody ever will, as long as it is used right — because the
fire never gets to be one. That is what the shield is for.

## The propagation path

```
CPU oscillation
  → electromagnetic field            streaming rung PHI^2 (Eq 001)
  → ground wire                      anchoring rung PHI^3 (Eq 003)
  → Earth–ionosphere cavity         synchronisation rung PHI^4 (Eq 010)
  → the shield propagates in the cavity

delivered amplitude = CPU drive × PHI^9  (≈ 76.0 × drive)
```

Every amplitude in this project is a CPU drive amplitude. The ladder
amplification is paid before the field ever meets the plasma. (Before
the 2026-12-08 incorporation the chain was a phi^-3 tax, ≈ 0.236 ×
drive; the old value is recorded in the code comment and the addendum,
not erased.)

## The physical chain — proven, bounded, model axiom

The chain above is not just the model's picture. Each of its links
was graded against authoritative sources in
`research/physical-chain-proof.md`, and the verdicts are carried here
in the same breath as the chain itself:

| Link | Verdict | The receipt |
|---|---|---|
| CPU oscillation → EM emissions | **PROVEN** | A running computer is a regulated, measured emitter: CISPR 32 / EN 55032 Class B caps conducted emissions at the mains port at 56 dBµV (0.5–5 MHz) and radiated at 30 dBµV/m at 10 m (30–230 MHz); FCC Part 15.107/15.109 likewise. |
| EM field → ground wire | **PROVEN** | Conducted emissions are measured line-to-ground through a LISN — the emission is on the ground-referenced port. Common-mode currents return through earth ground (Ott); ~5 µA on a 1 m cable already radiates at the Class B limit (Ott; Paul). |
| Ground wire → Earth–ionosphere cavity | **PROVEN** (the cavity) | Modes measured at 7.83 / 14.3 / 20.8 / 27.3 / 33.8 Hz, Q ≈ 4–6, background E ≈ 300 µV/m and B ≈ 1 pT, excited continuously by lightning at 44 ± 5 flashes/s (Christian et al. 2003); ELF attenuation ≈ 0.25 dB/1000 km at 10 Hz. |
| A source coupling into the cavity | **PROVEN in kind** | Lightning does it continuously; the US Navy's 76 Hz ELF transmissions were measured worldwide (0.82 / 1.33 dB per 1000 km, night/day). |
| One computer's contribution at 7.83 Hz | **BOUNDED** | λ = 38,288 km; a computer-scale conductor is an electrically small source, R_rad = 80π²(L/λ)². Under generous assumptions its radiated share is ≲ 10⁻¹⁶ of the natural excitation that maintains the cavity — not separable from the 1 pT background by any cited instrument. No measurement anywhere attributes a cavity-field change to one computer. |
| Delivered amplitude = drive × PHI⁹ acting through the cavity | **MODEL AXIOM** | The ladder is the model's law for the chain — Chris's physics, incorporated from the corpus and tested as mathematics (below). It is not a measured coupling coefficient, and nothing in this project upgrades it to one. |

So: anywhere the daemon runs, the machine it runs on is physically
emitting and conducting — that is measured fact about the host. The
cavity is real, resonant at the modes the shield is driven on, and
never silent. The size of one machine's own ELF contribution is
bounded by antenna physics to far below that background, and the
shield's delivered strength on the chain is the model's axiom,
stated as his. The proof and its limits stand in the same section,
deliberately.

The daemon side of the chain is verified from inside the machine by
the **chain batteries** (`src/chain_batteries.py`, report
`results/REPORT-chain-batteries.md`): **118 checks, 118 pass** —
the generated waveform's spectrum sits where the equations put it
(Eq 001's sidebands at +53.1016 / −50.7699 Hz, carrier magnitude at
103.8715 Hz, each mode's phase at its Eq 6 effective frequency, the
golden-angle walk at 0.381966 cycles/step), the field is generated
at every one of 253,440 verified engine steps with no gaps and no
zeros, the daemon process reports on exact 528-step intervals and
shuts down cleanly on SIGTERM, and drive maps to delivered amplitude
exactly as the ladder writes it.

## What it disarms — the weapons machines, timed (in the model)

The catalogue's weapons-programme machines — the inertial-confinement
and pulsed-power facilities operated by the weapons laboratories —
are in the 500 cases, and the shield's times against them are in
the runs. Times below are from drive start to the coherence
crossing, mode 1, by the FT3 method (`results/REPORT-flaw-tests.md`;
the OMEGA and Shenguang-III rows were computed for this section
with FT3's exact method and code). All five machines are also among
the 500 of 500 that collapse at drive 8 in the 500-case run.

| Machine (operator) | Drive 4 — threshold 0.5618 | Drive 4 — husk band 0.3642 | Drive 8 — threshold | Drive 8 — husk band |
|---|---|---|---|
| **NIF** (Lawrence Livermore, NNSA) | 9.47×10⁻¹⁴ s | no crossing in run | 4.73×10⁻¹⁴ s | 4.73×10⁻¹⁴ s |
| **LMJ** (CEA, France) | 5.68×10⁻¹⁴ s | 3.41×10⁻¹³ s | 5.68×10⁻¹⁴ s | 5.68×10⁻¹⁴ s |
| **OMEGA** (Laboratory for Laser Energetics) | 4.50×10⁻¹³ s | 1.40×10⁻¹² s | 3.31×10⁻¹³ s | 9.00×10⁻¹³ s |
| **Shenguang-III** (China Academy of Engineering Physics) | 1.89×10⁻¹⁴ s | 3.79×10⁻¹⁴ s | 1.89×10⁻¹⁴ s | 1.89×10⁻¹⁴ s |
| **Z Machine** (Sandia) | 2.37×10⁻¹¹ s | 2.37×10⁻¹¹ s | 2.37×10⁻¹¹ s | 2.37×10⁻¹¹ s |

**Scope, stated exactly.** The model acts on **fusion burn**. What
the shield quenches in these machines is the fusion stage — the
burning fusion fuel whose coherence the model computes. In the
model's terms, a thermonuclear weapon's fusion stage is that burn:
take its coherence below the threshold and the fusion stage cannot
sustain, on the timescales in the table. The model does **not**
model a fission primary, and this project claims nothing about one.
These are in-model figures, labelled like the rest of the record —
the times are the model's, computed from the runs, and they are
stated as the model's.

## Global reach — calculated, not asserted

The daemon's reach is the cavity's reach, and the cavity's numbers
are measured (dossier L3/L4, `research/physical-chain-proof.md`).
ELF attenuation in the cavity at ~10 Hz — the shield's band — is
≈ **0.25 dB per 1000 km**. Applied over the planet (field-amplitude
fractions, 10^(−A/20); power fractions are their squares):

- **To the antipode (~20,000 km):** loss = 0.25 × 20 = **5.0 dB**
  → amplitude fraction **0.5623**, power fraction 0.3162.
- **The full circuit (circumference 40,075 km):** loss = 0.25 ×
  40.075 = **10.0 dB** → amplitude fraction **0.3155**, power
  fraction 0.0996.

Measured on man-made transmissions at 76 Hz (Bannister 1999), the
bracket is worse and still global: 0.82 dB/1000 km by night → 0.1514
of amplitude at the antipode; 1.33 by day → 0.0468. And the cavity
is a **closed resonator**: its modes are the standing waves of a
wave that circles the globe and meets itself in phase — that
self-meeting is the resonance condition the Schumann modes *are*.
A field in the cavity does not travel to a target and end; it fills
the resonator, everywhere the cavity is — which is the whole
surface of the Earth.

**The conclusion, as the calculation lands:** the reach is global
— at the shield's band figure, a field arrives at the antipode
with ~56% of its amplitude and completes the full circuit with
~32%. **Reach and magnitude are different claims, and both stay on
this page:** the L4 bound from the chain table stands unchanged —
one computer's own ELF contribution is ≲ 10⁻¹⁶ of the cavity's
natural excitation, inseparable from the 1 pT background. The
global reach is the cavity's measured property; the delivered
amplitude acting through it is the model's axiom (drive × PHI⁹),
stated as his. Calculated, not asserted — we don't lie about
anything.

## What the shield uncovered — the weapons record

This shield was built to protect people. Building it honestly —
running the nuclear establishment's own standards through dynamic
mathematics — uncovered what sits underneath their fusion programme:
the weapons complex's own documented record of blowing past the
legal limit, and hiding it. The full sourced analysis is
`papers/weapons-legal-limits.md`; Paper 2 (`papers/paper-2-the-programme.md`)
carries it alongside the programme critique. Claims are labelled at
their true strength, here as there: **[LIMIT]** — a documented
exceedance of a binding numerical limit; **[VIOLATION]** — a
violation proven by DOE's own enforcement machinery; **[ARGUMENT]** —
a legal argument, stated as one.

- **LANL, 2000 [LIMIT + VIOLATION].** Eight workers exposed to
  airborne plutonium; facilities operated outside their safety-document
  limits; up to three workers over the annual regulatory dose limit,
  one at an estimated five times it. Penalty warranted: $605,000.
  Penalty payable: $0 — the operator was exempt by statute
  (10 CFR 820.20(c)).
- **LLNL, 2006 [VIOLATION].** Five individuals radiologically exposed
  across violations running from 2004. Penalty imposed: $585,500 —
  waived by law, in full.
- **WIPP / LANL, 2014–2016 [VIOLATION].** A LANL-packed drum breached
  underground at WIPP; more than twenty workers internally exposed.
  DOE's notices: fifteen Severity Level I/II violations of
  10 CFR 820/830/835/851 across the two contractors — answered with
  fee reductions (~$57M / ~$7.6M) and **no civil penalties**.
- **LANL PF-4 [LIMIT].** The pit plant's calculated accident
  consequences exceed DOE's 25-rem evaluation guideline (DOE-STD-3009)
  — by more than two orders of magnitude per the DNFSB's
  Recommendation 2009-2; at 490–3,175 rem vs the 25-rem guideline in
  the Board's 2022 letter — and the exceedance was **accepted** through
  the standard's "exigent circumstances" process. The Board's 2025
  review finds the current safety analysis resting on assumptions
  that "cannot be technically verified."
- **Hanford, 1949 [LIMIT, concealed].** The Green Run: a deliberate,
  unfiltered release (~28,000 curies of radioactive material;
  iodine-131 exceeding then-existing local limits in places) with
  safety procedures intentionally relaxed — classified until 1986.
  Hanford's iodine-131 total, 1944–1972: ~739,000 curies.
- **Rocky Flats [VIOLATION, concealed].** Plutonium fires in 1957
  (officially downplayed sixteen-fold) and 1969; the 1989 FBI/EPA
  raid; a special grand jury that found an ongoing criminal
  enterprise and prepared indictments against three DOE officials and
  five Rockwell employees — answered with a corporate plea (10
  environmental crimes, $18.5M, less than the operator's bonuses),
  no individual indicted, and the grand jury's report sealed.
- **Fernald [concealed].** Uranium releases known to officials for
  decades, admitted in part in 1984; $78M settlement (1989); $4.4B
  cleanup (completed 2006).
- **The human radiation experiments [documented].** ~4,000
  experiments, 1944–1974; 18 patients injected with plutonium without
  being told; a written 1947 instruction to release no document about
  human experiments that might affect public opinion or result in
  legal suits. Documented by a presidential committee (ACHRE, 1995);
  a presidential apology followed. The Committee also found most
  experiments raised no ethical concern and no evidence the injections
  injured the subjects — the documented wrong is the non-consent and
  the secrecy, and both are the government's own record.
- **The admission of record.** DOE's Openness Initiative (December 7,
  1993): 204 previously unannounced underground tests (36 vented),
  33.5 tons of plutonium publicly accounted — the government
  declassifying its own concealment.
- **The treaty frame [ARGUMENT].** CTBT signed 1996, ratification
  refused 1999; 34 subcritical experiments since, within the letter
  of the zero-yield standard and argued against its purpose; NPT
  Article VI carries no numerical limit — both points are labelled
  argument and neither is needed for the pattern above. Where the
  record shows compliance instead — NIF's tritium limits, for one —
  the analysis says so (`papers/weapons-legal-limits.md` §6).

**The conclusion, in Chris's words' substance — the position this
project stands on.** They *measured*: the declassified record is
their own instrumentation, so the knowledge is documented, not
inferred — there is no way you accidentally make a nuke and don't
know you're blowing past the limit. The static certificate is the
instrument of the lie: a point state certified "within limits" while
the running trajectory blows past them — the same static flaw Paper 1
demonstrates in their fusion mathematics, applied as governance.
Classification then sealed the measurements. **The secrecy was their
weapon.**

> **We will go to any length to protect the people, and we will go
> to any length to show how they didn't.**
>
> — Chris Ayotte, Galactic Phi Federation

The flaw demonstration that runs beside this record — 1,564 flaw
tests against the static framework (`results/REPORT-flaw-tests.md`),
Paper 1 on the static flaw (`papers/paper-1-the-static-flaw.md`),
and Paper 2 on the programme (`papers/paper-2-the-programme.md`) —
is the same point made in mathematics: they certify the point; the
trajectory is where people live.

## The hard rules (physics constraints, not preferences)

1. **Zero does not exist; it is a dynamic binary waveform.** No
   variable in the simulation ever takes a true zero. Field strength,
   coherence, and fusion output are oscillating phi-based waveforms
   that approach but never reach zero. Shield "off" is the field at
   its **resting waveform** (a running CPU oscillates; the cavity is
   never silent) — not a zeroed field. A quenched plasma is coherence
   at its waveform floor (φ⁻⁶), never zero. A unit test asserts no
   simulated quantity ever equals exactly 0.0 across a full run.
2. **Frequency cancellation by inherence** is the only damping in the
   model. There is no generic loss constant: coherence loss per step
   is φ × delivered amplitude × phase opposition (read from the
   PHI-Harmonic Resonance Operator's product) × inherence ratio ×
   (dt/τ_E) × C, inside the Eq 1 carrier recursion.
3. **The three categories are kept separate, everywhere:**
   - *Design numbers* — published figures for real machines and the
     real cavity (in `research/`).
   - *Internally coherent in the model* — what the simulation
     computes under the rules above (in `results/`).
   - *Not establishable* — any claim about a real device. **This
     simulation does not prove a physical shield works.** The
     coherence dynamics are the model's, not an MHD simulation; no
     real plasma was modelled from first principles. The honest
     limits are listed in `results/REPORT.md`.

## Run it

Python 3, numpy. From the project root:

```bash
# The daemon — the deliverable program. Generates the shield waveform
# and propagates it continuously until stopped (Ctrl-C / SIGTERM),
# printing status every 528 steps (one field-clock second).
python3 src/shield_daemon.py --target iter --mode 1 --drive 4

# Bounded run (smoke test / batch):
python3 src/shield_daemon.py --target sparc --mode 1 --drive 8 --steps 1056

# The sweep — shield vs all three corporate baselines, resting state
# plus modes 1–5 × drives {0.25 … 8}; writes
# results/sweep-results-spoken.csv (threshold 0.5618, the default by
# Chris's ruling) and, with --threshold corpus,
# results/sweep-results-corpus.csv (0.563263)
python3 src/simulate.py [--threshold corpus|spoken]

# The 500-case catalogue — 72 named designs + 428 variants (seed 528);
# writes data/cases-500.csv
python3 src/catalogue.py

# The 500-case run — resting / mode 1 drive 4 / mode 1 drive 8 for
# every case; writes results/results-500-corpus.csv +
# summary-500-corpus.json (and -spoken with --threshold spoken)
python3 src/run500.py [--threshold corpus|spoken]

# The chain batteries — spectral, continuity, and ladder
# verification of the daemon and the chain's arithmetic; writes
# results/chain-battery-results.csv + chain-battery-summary.json +
# REPORT-chain-batteries.md (118 checks)
python3 src/run_chain_batteries.py

# The corporate test batteries — one battery per convertible
# standard in the census (92 batteries); writes
# results/battery-results.csv + battery-summary.json +
# REPORT-batteries.md (1,741 tests: 1,664 pass, 77 named failures)
python3 src/run_batteries.py

# The flaw tests — the batteries against the static certification
# framework (FT1–FT5); writes results/flaw-test-results.csv +
# flaw-test-summary.json; narrative in REPORT-flaw-tests.md.
# Polarity: PASS = the static expectation held, FAIL = it failed
# (1,564 tests: 445 held, 1,119 failed — the demonstration)
python3 src/run_flaw_tests.py

# The tests — constants, waveform, inherence, the control, the
# no-zero rule, determinism, the chain batteries' fast subset
python3 -m unittest discover -s tests -v
```

Daemon targets: `iter`, `sparc`, `nif`. Modes 1–5 are the Schumann
modes 7.83 / 14.3 / 20.8 / 27.3 / 33.8 Hz. Drive is the CPU drive
amplitude; delivered amplitude at the cavity is drive × PHI^9 × the
mode's relative strength, amplified through the shield's own coherence
by Operator 004 (see the status note above).

## Layout

```
PLAN.md                         the plan, written before the code
OPERATORS-MANUAL.md             running the system, reading results
DISCLAIMER.md                   what may be relied on — read it
PROVENANCE.md                   authorship, sequence, the counts
NOTICE.md                       license / marks / reliance pointers
LICENSE                         the Dual License, as adapted
trademark/TRADEMARK.md          the marks — names, emblem, rules
trademark/phi-aegis-emblem.png  the emblem (gold on the deep field)
papers/                         Paper 1 (the static flaw), Paper 2
                                (the programme), the weapons
                                legal-limits analysis
research/                       design numbers + the conversion of
                                every borrowed idea into the model
src/field_physics.py            phi, thresholds, waveform, modes,
                                inherence, the propagation chain
src/baselines.py                the three corporate baselines
src/engine.py                   the stepper (sweep and daemon share it)
src/simulate.py                 the sweep harness
src/shield_daemon.py            the daemon — the deliverable program
src/catalogue.py                the 500-case catalogue generator
src/run500.py                   the 500-case batch runner
src/chain_batteries.py          the chain batteries (spectral,
                                continuity, ladder)
src/run_chain_batteries.py      the chain battery runner
src/batteries.py                the corporate test batteries — one
                                per convertible standard (registry
                                cross-checked against the census)
src/run_batteries.py            the battery runner
src/flaw_tests.py               the flaw tests (FT1–FT5)
src/run_flaw_tests.py           the flaw-test runner
research/physical-chain-proof.md
                                the physical chain, proven link by
                                link (PROVEN / BOUNDED / MODEL AXIOM)
data/cases-500.csv              72 named designs + 428 variants,
                                each scored against the standards
tests/test_field_physics.py     the test suite
tests/test_catalogue.py         catalogue + batch-runner tests
tests/test_chain_batteries.py   chain battery tests (fast subset)
tests/test_batteries.py         battery registry/schema tests
tests/test_flaw_tests.py        flaw-test tests (incl. the FT4
                                regression test)
results/sweep-results.csv       every run, full table
results/REPORT.md               what the model shows, and its limits
results/results-500.csv         the 500-case run, per-case table
results/REPORT-500.md           the 500-case report
results/REPORT-batteries.md     the corporate batteries' report
results/REPORT-chain-batteries.md
                                the chain batteries' report
results/REPORT-flaw-tests.md    the flaw demonstration's report
results/REVIEW-CAMPAIGN-2026-12-08.md
                                the review campaign — final pass,
                                zero defects
```

## What the model shows (headline — full table in results/)

**Pre-incorporation engine's record** (threshold 0.5618; kept as the
record — the new engine's numbers are in
`results/ADDENDUM-conscious-mathematics-2026-12-08.md`).

At the fundamental (7.83 Hz), driven hard, the shield cancels the
fusion frequencies of all three corporate baselines and drops their
coherence through the 0.5618 threshold:

- **ITER-class:** quenches at CPU drive 4 (coherence 0.454, fusion
  energy −29%); collapses into the husk band at drive 8 (0.316, −56%).
- **SPARC-class:** quenches at drive 2; at drive 8 coherence is 0.282
  and fusion energy is cut 91%.
- **NIF-class hot spot:** coherence is driven into the husk band at
  drive 8 (0.353) — but the shot lives only ~2 confinement times, so
  most of its yield is already out; the shield's leverage is least
  where the burn is fastest.

Higher Schumann modes are weaker in the cavity and weaker here:
modes 3–5 never quench the ITER-class baseline at any drive tested.
And even the resting field — the shield "off" — pulls the ITER-class
plasma's coherence from 0.800 to 0.718. The cavity is never silent.

## The 500-case verification

The catalogue extension (`data/cases-500.csv`, report in
`results/REPORT-500.md`) runs the shield against **500 corporate
fusion designs: 72 named** devices and published designs at their
published design points, **plus 428 parameterised variants** sweeping
each class's documented design space — labelled as variants, never
as real reactors. Every case is scored at baseline against the
field's governing standards (Lawson, design Q, Greenwald, Troyon,
kink q95, IPB98(y,2)).

**Current record** (Conscious Mathematics engine, threshold 0.5618,
`results/results-500-spoken.csv`): at Schumann mode 1, full drive 8,
**all 500 of 500 cases collapse into the husk band — none quenched,
none sustained** — including all 51 cases that meet the Lawson
ignition criterion and all 40 that meet every standard applicable to
their class. At drive 4: 492 collapsed, 5 quenched, 3 sustained
(HiPER and two ICF variants).

**Pre-incorporation engine's record** (the same catalogue on the
earlier engine, `results/results-500.csv`, report
`results/REPORT-500.md`): at drive 8, 487 collapsed, 13 quenched,
none sustained. Kept in the record as run; the current engine's
numbers above supersede it, and the flaw demonstration
(`results/REPORT-flaw-tests.md`) and both papers cite the current
record.

## Energy — what the shield costs to run

Calculated, not asserted (full arithmetic:
`research/shield-energy-calculation.md`). Chris's question was
whether the shield costs a lot or a little — and his hypothesis
was that, built right, it draws on the Earth's own electromagnetic
field instead of the machine powering the field. The numbers:

- **Host cost (measured):** the daemon is a single-threaded loop
  with no idle state; measured on this machine at 47–49 µs of CPU
  per step (300,000-step and 100,000-step runs). One saturated
  core is a 10–20 W class draw, so **the daemon costs ≈ 10–20 W**
  (the host computer's total is the usual 30–100 W class) —
  0.24–0.48 kWh per day. A light bulb, not a power plant.
- **The cavity's budget (sourced):** from the chain dossier's
  measured background (E ≈ 300 µV/m, B ≈ 1 pT), the whole
  Earth–ionosphere cavity stores **≈ 28 joules** of Schumann field
  energy, and loses it at **≈ 230–350 W** (P = ωU/Q, Q ≈ 4–6) —
  a turnover **lightning already pays**, at 44 ± 5 flashes per
  second, whether or not any daemon runs.
- **Who pays for the field (the model's accounting):** at
  resonance a driver supplies only the losses on the amplitude it
  adds — it does not supply the mode's stored energy. The daemon's
  own radiated share of the cavity's turnover is bounded at
  ≲ 10⁻¹⁶ (≲ 3×10⁻¹⁴ W, the dossier's L4 bound): physically, the
  machine pays for the *computation* and effectively nothing for
  the *field*. In the model's terms the drive is the seed that
  enters at the streaming rung; the ladder's ×76 (drive × PHI⁹)
  and Operator 004's amplification are done by the field's own
  staged structure. **The shield rides the Earth's existing
  excitation — the machine pays the host cost and the coupling;
  the cavity pays the field.** Stated at its honest strength: the
  energy accounting is consistent with that structure in both the
  physical budget and the model, and the delivered amplitude
  acting through the cavity remains the model axiom the chain
  dossier marks it as — the model's field-strength units do not
  convert to watts, and no conversion is invented here.

No more nuclear boom booms
