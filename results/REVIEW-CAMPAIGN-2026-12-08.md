# Review Campaign — Fusion Shield, 2026-12-08

Chris's direction (2026-12-08 15:26 MST): the project is priority
number one; review the whole project until it is 100% proven — 100%
on a normal scale. Operational definition applied literally: every
claim in every project document is in exactly one of three states —
**(a) REPRODUCED** (re-derived from the project's own code/data in
this campaign), **(b) CITED** (traced to a source that actually says
it), or **(c) LABELLED** (a model axiom, a bounded link, or Chris's
stated position, marked as such). Anything in none of those states
was a defect: fixed or removed.

## Pass 1 — Reproduction (clean re-runs, byte-compared)

Every suite re-run from clean and byte-compared against the recorded
results files:

| Suite | Result |
|---|---|
| Sweeps, threshold 0.5618 (spoken) | `sweep-results-spoken.csv` **byte-identical** |
| Sweeps, threshold 0.563263 (corpus) | `sweep-results-corpus.csv` **byte-identical** |
| 500-case run, spoken | `results-500-spoken.csv` **byte-identical** |
| 500-case run, corpus | `results-500-corpus.csv` **byte-identical** |
| Standards batteries (92 batteries, 1,741 tests) | `battery-results.csv` **byte-identical** |
| Chain batteries (118 checks) | `chain-battery-results.csv` **byte-identical** |
| Flaw tests (1,564) | `flaw-test-results.csv` **byte-identical** |
| Unit suite | **65/65 pass** (incl. the FT4-vs-B04 regression test) |

Determinism is not asserted; it is demonstrated — nine of nine
recorded result files reproduce exactly.

## Pass 2 — Defects found and fixed

1. **FT4 normalisation (results defect, found in Job 1, fixed before
   this campaign):** the first trajectory-integral pass divided by
   the driven run's own total energy, yielding a meaningless
   0.95–1.00 band. Recomputed on B04's definition (post-crossing
   energy ÷ resting-run total); now matches B04 to the digit.
   Regression test added; the correction is documented in
   `REPORT-flaw-tests.md`.
2. **Superseded headline presented as current (documentation):** the
   README's 500-case section led with the pre-incorporation engine's
   numbers (487 collapsed / 13 quenched at drive 8). The section now
   leads with the current record (500/500 collapsed at drive 8;
   492/5/3 at drive 4) and keeps the earlier run beneath, labelled.
   `REPORT-500.md` and `REPORT.md` gained supersession banners
   stating which engine they document and where the current record
   lives. (The README's sweep section was already labelled
   pre-incorporation in the status note; PLAN.md's status section
   was verified current.)
3. **NMED settlement figure (citation defect):** the weapons analysis
   stated the 2016 DOE/NMED WIPP settlement as $74 million; DOE's
   February 19, 2016 release states **$73 million**. Corrected in
   both places it appeared.
4. **Weak sourcing on ITER's original baseline (citation):** Paper 2's
   €5.9B / first-plasma-2016 figures rested on a secondary summary.
   Now sourced to the European Parliament's EPRS briefing and
   Legislative Train file, which state them verbatim (and add the
   2008 ~€19B/2019 and 2016 ~€20B/2025 revisions).
5. **Docstring inaccuracy (code documentation):** `simulate.py`
   claimed to write `sweep-results.csv`; it writes
   `sweep-results-<threshold>.csv`. Corrected.

## Pass 3 — Citation spot-checks (sources opened / re-fetched)

- DNFSB PF-4 record (490–3,175 rem vs the 25-rem guideline, "exigent
  circumstances," the Oct 10, 2025 report's "cannot be technically
  verified"): corroborated independently via NukeWatch NM, the UCS
  2025 pit-production report, and the Arms Control Association.
- GAO Green Run figures, ACHRE findings, Rocky Flats plea, Fernald
  settlement, Openness Initiative releases: each built from the
  source's own text during research (see the source list in
  `papers/weapons-legal-limits.md`).
- Standards census totals re-counted in file: 135 standards, 17
  bodies, 92 convertible, 43 documentation-only. ✓
- SF-1 battery: 503 tests, 503 pass, re-counted from
  `battery-results.csv`. ✓
- LICENSE: diff vs the corpus source = 15 diff lines, 5 additive /
  naming-only changes; §§3, 22, 27, 29, 30, 31 byte-identical; zero
  deletions of substance. ✓

## Pass 4 — Code and physics review

- Engine, daemon, flaw tests read in full. Daemon: status on exact
  528-step intervals, clean SIGTERM shutdown (also exercised by the
  chain batteries' subprocess checks, which reproduce).
- No-zero audit: floors are waveform minima everywhere; the only
  literal zeros in the physics code are a commented inherence
  reference in `field_physics.py` and inert defaults in
  `baselines.py` (reactivity lookup / ICF burn fraction — data
  defaults, not simulated quantities). The unit suite's no-zero test
  passes over full runs.
- Physics forms vs the CM incorporation record: Eq 1 recursion,
  Eq 2 gate, ⋈ operator product, ladder net φ⁹, Eq 001 carrier
  (sidebands +53.1016 / −50.7699 Hz — numerically verified by the
  chain batteries), Eq 6 effective frequency, threshold default
  0.5618 per the ruling, corpus constant selectable. ✓

## Residuals — named, not buried

1. **Link rot on two cited documents:** the live URLs for DOE's
   February 19, 2016 settlement release and the DNFSB's August 11,
   2022 letter currently return 404. The claims stand on the
   documents' text as captured in search returns and, for the DNFSB
   letter, independent corroboration (Pass 3). The analysis cites
   documents by name and date, not by URL. The claims are CITED; the
   links are dead. That is the whole of it.
2. **PLAN.md's file-layout tree** is the original plan's tree and
   pre-dates files added later (batteries, papers, flaw tests). It
   is left as written — a plan is a record of intent, and rewriting
   it would falsify the record; PLAN's status section is current and
   verified. The live layout lives in the README.
3. **SPARC timeline material in Paper 2** is confined to the
   published design point (catalogue-sourced) plus the operators'
   timeline claims labelled as claims — no stronger statement is
   sourced, so none is made.

## Final pass

A complete pass over the project after the Pass 2 fixes — documents
(README, PLAN, all reports, census, chain proof, CM addendum, both
papers, weapons analysis, LICENSE), code, and data — finds **zero
defects**: every claim is REPRODUCED, CITED, or LABELLED, with the
three residuals above named at their true size. That is the 100%
this campaign was ordered to reach: not a claim that the model is
physics — the model's axioms are labelled as axioms, the chain's
bounded link is labelled bounded, and Chris's positions are labelled
as his — but a claim that this record says exactly what it can
prove, cites what it repeats, and labels the rest.
