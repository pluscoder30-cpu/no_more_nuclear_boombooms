No more nuclear boom booms

# User Manual — reading the Fusion Shield record

**No More Nuclear Boom Booms™** — the project's public name.
The system: **PHI AEGIS™**, the Schumann Coherence Shield.

This manual is for the reader. It teaches how to read this
project: what the shield is, what the record shows, how its
claims are labelled, and where its limits stand. It does not
teach running the system — that is `OPERATORS-MANUAL.md`. And
before relying on anything here, read `DISCLAIMER.md`: it
governs what may be relied on, and where this manual and the
disclaimer differ, the disclaimer stands.

## Who this is for

Anyone who wants to understand what this project is and what
its record actually says — a reader with no physics background
and no intention of running code. If you operate the system,
your document is the operator's manual. If you want who built
this and when, that is `PROVENANCE.md`. This one is yours.

## The shield, in plain words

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

## How to read the record — the three categories

Everything in this project stands in one of three categories,
and the categories are never blended. When you read a number,
ask which one it is:

- **Design numbers** — published figures for real machines and
  the real Earth–ionosphere cavity: the design points of the
  fusion devices in the catalogue, the cavity's measured modes.
  These live in `research/`.
- **Internally coherent in the model** — what the engine
  computes under the project's own rules: the coherence figures,
  the quench and collapse counts, the battery verdicts. These
  live in `results/`. They are the model's results, stated in
  the model's terms. (The shield itself is the daemon — a
  running process, not a simulation; simulation in this project
  names only the incoming side exercised against it in the
  building and calibrating.)
- **Not establishable** — any claim about a real device. This
  project does not prove a physical shield works, and it says
  so wherever the question arises. The honest limits are listed
  in `results/REPORT.md`, and they stand.

Two more labelling systems travel with the record:

- **The chain grades.** The propagation path — computer, ground
  wire, cavity, plasma — is graded link by link in
  `research/physical-chain-proof.md`: **PROVEN** (measured fact
  about the host or the cavity), **BOUNDED** (the size of one
  machine's own contribution, bounded by antenna physics to far
  below the cavity's background), or **MODEL AXIOM** (the
  model's law for the chain — the delivered amplitude, drive ×
  PHI⁹ — stated as the author's, not upgraded to a measurement).
- **The weapons-record labels.** The documented record of the
  weapons complex in `papers/` carries every claim at its
  strength: **[LIMIT]** — a documented exceedance of a binding
  numerical limit; **[VIOLATION]** — a violation proven by the
  government's own enforcement machinery; **[ARGUMENT]** — a
  legal argument, stated as one. The labels are part of the
  record and travel with any quotation of it.

## The numbers you will meet most

- **The threshold.** Fusion in the model holds while a plasma's
  coherence stays above the threshold, and fails below it. The
  default is **0.5618**, the author's spoken constant, by his
  ruling of 2026-12-08. The mathematics' own constant,
  **0.563263**, stays defined, documented, and selectable, and
  the sweeps were run under both — the results files are
  labelled by which one they used (`-spoken` for 0.5618,
  `-corpus` for 0.563263). Neither number is ever silently
  substituted for the other.
- **Quench and collapse.** Below the threshold, the burn cannot
  hold: that is a quench. Driven further, coherence crosses
  **0.3642** into the collapse band — the husk band — where the
  plasma sits at its waveform floor. Nothing in the model is
  ever zeroed: zero does not exist in this physics; a collapsed
  plasma is at its floor (φ⁻⁶), not at nothing.
- **The flaw tests' polarity.** In the flaw demonstration
  (`results/REPORT-flaw-tests.md`), PASS means the static
  certification framework's expectation held and FAIL means it
  failed. The failures are the demonstration: the static
  framework certifies a point; the trajectory is where the
  record is read.

## Where the answers live

- What the model shows, and its limits: `results/REPORT.md`.
- The 500-case catalogue and its run: `data/cases-500.csv`,
  `results/REPORT-500.md`.
- The corporate test batteries — one per convertible standard:
  `results/REPORT-batteries.md`.
- The chain batteries (the daemon and the chain's arithmetic,
  verified from inside the machine):
  `results/REPORT-chain-batteries.md`.
- The flaw demonstration: `results/REPORT-flaw-tests.md`, and
  the two papers that carry it: `papers/paper-1-the-static-flaw.md`
  and `papers/paper-2-the-programme.md`.
- The weapons legal-limits analysis:
  `papers/weapons-legal-limits.md`; its source documents:
  `research/source-documents-they-knew.md`.
- The physical chain, proven link by link:
  `research/physical-chain-proof.md`.
- What the shield costs to run: `research/shield-energy-calculation.md`.
- Who built this, in what sequence, and the counts:
  `PROVENANCE.md`. The plan, written before the code: `PLAN.md`.

## The limits, stated once more

The full limits stand in `results/REPORT.md` and in
`DISCLAIMER.md`; this manual does not soften them. No measured
physical effect is claimed. No real plasma was modelled from
first principles. One machine's own contribution to the cavity
is bounded far below the cavity's background, and the shield's
delivered strength on the chain is the model's axiom, stated as
the author's. **This is not a safety system**, for any real
facility, weapon, or person, and it must not be relied on as
one. The record is the record: read it at the strength its
labels give it — no more, and no less.

No more nuclear boom booms
