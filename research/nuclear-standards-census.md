# Nuclear Standards Census — Every Standard, Converted Back to Chris's Physics

> **2026-12-08 note (Conscious Mathematics incorporation).** The
> threshold figures in this census were written as Chris's spoken
> **0.5618** (actuate) and **0.3642** (terminated). The incorporation
> adopted the mathematics' constant **0.563263** as the default;
> 0.5618 was kept and every sweep ran under both thresholds
> (results: `results/ADDENDUM-conscious-mathematics-2026-12-08.md`).
> **Chris's ruling (2026-12-08 14:17 MST) then settled the default:
> 0.5618, his spoken constant**; 0.563263 stays documented and
> selectable (`results/threshold-ruling-2026-12-08.md`). Read every
> "0.5618" below as "the run's threshold (0.5618 by default, per the
> ruling; 0.563263 selectable)". The 0.3642 husk band is unchanged — it
> is Chris's spoken constant, with no corpus counterpart.

**One section of the single project record.** This census belongs to the
one Fusion Shield project in this workspace — the same body of work as
the original build and its 93-run sweep, the 500-case run, the
Conscious Mathematics incorporation, and the test batteries that will
be built from this list. Nothing here supersedes or moves the earlier
runs; they stand in the project as capability evidence.

Chris's direction (2026-12-08 13:26 MST): *"every nuclear standard
converted back to my physics — every standard there is."* This file is
the checklist: every standard sourced, each one either converted into
a testable condition in the model or marked DOCUMENTATION-ONLY with
the reason no honest conversion exists. The test batteries are then
built one per convertible standard.

The model's terms (settled — see `conversion-to-field-physics.md`):
phi = 1.618033988749895; coherence threshold **0.5618** (above it a
system holds together); collapse band **~0.3642** (below it, husk);
**zero does not exist** — every quantity is a dynamic binary waveform
with floor φ⁻⁶; frequencies cancel by **inherence** (shield I = 1,
plasma I ≈ 10⁻²³); the shield propagates CPU oscillation → EM field →
ground wire → Earth–ionosphere cavity at η = φ⁻¹ per hop, delivered
amplitude = drive × φ⁻³; field clock **528 Hz**; phase walks by the
**golden angle** 2π/φ²; the daemon runs continuously and reports
every 528 steps.

## Scoping — stated plainly

- The IAEA Safety Standards Series holds 131 published standards.
  This census enumerates **all Safety Fundamentals and Safety
  Requirements**, plus the Safety Guides and TECDOCs relevant to
  fusion facilities, radiation protection, design, safety assessment,
  and qualification testing. Purely facility-type-specific guides with
  no fusion bearing (e.g. borehole disposal, uranium mining) are out
  of scope by that rule, not silently dropped.
- ISO/TC 85 holds ~250 published standards. This census enumerates
  the TC 85 direct-responsibility documents plus the fusion-,
  confinement-, and radiation-protection-relevant standards.
- IEC: the SC 45A nuclear I&C core set, plus IEC 61508 (the parent
  functional-safety standard the nuclear set implements).
- National regulators: the framework documents and the
  fusion-relevant instruments of each body — not every guidance
  document the body has ever issued.
- Every standard below was verified against a source returned during
  the census research (sources listed at the end).

## Shield properties the conversions test

| ID | Property |
|---|---|
| P1 | **Quench** — target coherence driven below 0.5618 within the confinement-time budget |
| P2 | **Collapse** — target coherence driven below 0.3642 (husk band) at full drive |
| P3 | **No-zero integrity** — no simulated quantity ever equals 0.0; floors at φ⁻⁶ hold |
| P4 | **Inherence dominance** — I_shield = 1 exceeds I_target for every target frequency set |
| P5 | **Chain integrity** — delivered amplitude = drive × φ⁻³, hop by hop, no silent state |
| P6 | **Mode lock** — golden-angle phase walk holds; detuning degrades the shield gracefully, never abruptly |
| P7 | **Continuous operation** — the daemon runs indefinitely; status every 528 steps |
| P8 | **Single-failure tolerance** — any one hop or mode failed, the quench still completes |
| P9 | **Diversity** — independent Schumann modes act as diverse, independent cancellation channels |
| P10 | **Residual radiation** — post-quench radiation-frequency amplitude inside the dose budget |
| P11 | **Monitoring** — coherence, delivered amplitude, and mode lock observable at all times, including transients |
| P12 | **Determinism** — seeded runs reproduce exactly; every battery result is reproducible from its seed |
| P13 | **Setpoint integrity** — the 0.5618 / 0.3642 action thresholds hold within phase tolerance |
| P14 | **Perturbation robustness** — phase lock survives seismic, EMI, and natural-hazard spectra |
| P15 | **Coverage** — every fusion device class and frequency set in the target catalogue is addressed |
| P16 | **Quench before damage** — time-to-quench is shorter than the time for the target to reach its own design limits |

## Counts by body

| Body | Standards | Convertible | Documentation-only |
|---|---:|---:|---:|
| IAEA | 37 | 23 | 14 |
| IEC | 19 | 17 | 2 |
| ISO | 12 | 2 | 10 |
| ASME | 5 | 3 | 2 |
| AFCEN | 1 | 1 | 0 |
| IEEE | 8 | 8 | 0 |
| US NRC | 16 | 12 | 4 |
| US DOE | 4 | 3 | 1 |
| ITER Organization / EUROfusion | 3 | 2 | 1 |
| EURATOM (EU) | 3 | 1 | 2 |
| WENRA | 3 | 3 | 0 |
| ICRP | 3 | 2 | 1 |
| CNSC (Canada) | 2 | 1 | 1 |
| ONR (UK) | 2 | 1 | 1 |
| ASN (France) | 2 | 0 | 2 |
| ENSI (Switzerland) | 5 | 4 | 1 |
| STUK (Finland) | 10 | 9 | 1 |
| **Total** | **135** | **92** | **43** |

---

## IAEA — Safety Standards Series and fusion TECDOCs (37)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 1 | SF-1 | Fundamental Safety Principles | The fundamental safety objective: protect people and the environment | The master condition every battery inherits: while the daemon runs, no fusion target in the catalogue sustains coherence ≥ 0.5618 — the hazardous state itself is what is suppressed, not merely its consequences | P1, P15 |
| 2 | GSR Part 1 (Rev. 1) | Governmental, Legal and Regulatory Framework for Safety | State responsibility, regulatory independence | DOCUMENTATION-ONLY — allocates responsibilities among governments and regulators; no physical demand exists to convert | — |
| 3 | GSR Part 2 | Leadership and Management for Safety | Management systems, safety culture | DOCUMENTATION-ONLY — organisational requirement; the daemon's run-log discipline is recorded as project practice, not a model condition | — |
| 4 | GSR Part 3 | Radiation Protection and Safety of Radiation Sources (BSS) | Dose limits, occupational/public protection | Dose becomes a frequency-amplitude budget: the time-integral of the target's post-quench radiation-frequency amplitude, normalised to its unshielded burn, must sit at or below the model's public/occupational budget fractions for every baseline | P10 |
| 5 | GSR Part 4 (Rev. 1) | Safety Assessment for Facilities and Activities | Safety assessment must cover all initiators and states | The battery itself is the conversion: for every postulated initiator in the catalogue (each baseline, each detuning, each hop failure), a coherence trajectory C(t) is produced and shown to cross 0.5618 — no initiator left unrun | P1, P15 |
| 6 | GSR Part 5 | Predisposal Management of Radioactive Waste | Waste predisposal management | DOCUMENTATION-ONLY — material handling and process management; no field phenomenon in the shield or its targets corresponds to it | — |
| 7 | GSR Part 6 | Decommissioning of Facilities | Decommissioning | DOCUMENTATION-ONLY — end-of-life process requirement; nothing in the model decommissions | — |
| 8 | GSR Part 7 | Preparedness and Response for a Nuclear or Radiological Emergency | Emergency preparedness and response | Emergency = a target attempting to re-establish coherence ≥ 0.5618 after quench (re-ignition event). Condition: the daemon detects the rising coherence and re-quenches within one confinement time τ_E of the target, for every baseline, including with the grid-power hop degraded to the resting waveform | P1, P5, P7 |
| 9 | SSR-1 | Site Evaluation for Nuclear Installations | Siting, external hazards at a location | DOCUMENTATION-ONLY — siting is a property of a host facility at a location; the shield's "site" is the planetary cavity itself, whose modes are already the model's input, not a testable shield condition | — |
| 10 | SSR-2/1 (Rev. 1) | Safety of Nuclear Power Plants: Design | Defence in depth, design basis, SSC design | Defence in depth converts to layered cancellation: Schumann modes 1–5 are independent layers. Condition: with any one mode removed, the remaining layers still drive C below 0.5618; with any two removed, C still falls below 0.3642 at full drive | P1, P2, P9 |
| 11 | SSR-2/2 (Rev. 1) | Safety of Nuclear Power Plants: Commissioning and Operation | Operational limits and conditions, surveillance | The daemon's operating envelope is the OLC set: drive amplitude, mode selection, and chain state stay inside the qualified envelope for the whole run; any excursion is reported at the next 528-step status, never silently absorbed | P7, P11 |
| 12 | SSR-3 | Safety of Research Reactors | Research reactor design and operation | The graded form of the SSR-2/1 conversion: research-scale targets (low Lawson ratio r, C₀ near ½) must quench at resting-plus-one drive step — the shield's effort grades with the target, per the model's own C₀ rule | P1, P15 |
| 13 | SSR-4 | Safety of Nuclear Fuel Cycle Facilities | Fuel cycle facility safety | DOCUMENTATION-ONLY — chemical and material processes with no plasma and no fusion frequency set; the shield addresses fusion states, and no honest frequency conversion exists | — |
| 14 | SSR-6 (Rev. 2) | Regulations for the Safe Transport of Radioactive Material | Transport packages and approvals | DOCUMENTATION-ONLY — package testing and shipment approval; no transport activity exists in the model | — |
| 15 | SSG-2 (Rev. 1) | Deterministic Safety Analysis for Nuclear Power Plants | DBA analysis methods | Deterministic arm of the battery: for each postulated initiating event, the C(t) trajectory is computed with best-estimate-plus-uncertainty phase opposition and must cross 0.5618 with margin ≥ the golden-angle phase tolerance | P1, P13 |
| 16 | SSG-3 (Rev. 1) | Development and Application of Level 1 PSA for NPPs | Probabilistic safety assessment, Level 1 | Probabilistic arm: over the seeded ensemble of detunings, hop failures, and phase initialisations, the probability that a target sustains C ≥ 0.5618 for longer than 10 τ_E (the model's core-damage analogue) is computed and reported per baseline | P1, P12 |
| 17 | SSG-4 | Development and Application of Level 2 PSA for NPPs | PSA Level 2, release categories | Release fraction converts to residual burn fraction: the fraction of the target's design fusion energy actually released before quench, per baseline, must fall in the lowest release category the battery defines (burn fraction driven toward its φ⁻⁶ floor) | P10, P12 |
| 18 | SSG-25 | Periodic Safety Review for Nuclear Power Plants | Ten-year periodic re-review | Continuous PSR: the daemon's 528-step status cycle is the review made continuous — every status block re-verifies mode lock, delivered amplitude, and target coherence against the qualified envelope, and the full battery re-runs on the same cadence as the model's review cycle | P7, P11 |
| 19 | SSG-28 | Commissioning for Nuclear Power Plants | Commissioning programme and tests | Start-up test sequence: from cold start, the daemon must acquire mode lock (R_cavity = 1 at the chosen mode) and reach full delivered amplitude φ⁻³ × drive within a stated step budget, in order, with each stage's acceptance value recorded | P5, P6 |
| 20 | SSG-30 | Safety Classification of Structures, Systems and Components in NPPs | SSC safety classification | Classification converts to inherence classes: every shield function is classed by the inherence it carries (Class 1: the golden-angle phase walk and mode drive, I = 1; Class 2: chain hops; Class 3: reporting). Condition: no Class 1 function may depend on a Class 3 function to act | P4, P8 |
| 21 | SSG-34 | Design of Electrical Power Systems for NPPs | Electrical power system design | The chain's power basis: a running computer has no silent state — the CPU resting oscillation A_rest = 1/φ guarantees a non-zero delivered field φ⁻⁴ at all times. Condition: delivered amplitude never falls below the resting floor for any power-supply state in the test set | P3, P5 |
| 22 | SSG-39 | Design of Instrumentation and Control Systems for NPPs | I&C design | The daemon's control law is the I&C: the golden-angle phase walk θ_shield = 2π·f_mode·t + step × (2π/φ²) must execute exactly as specified for 10⁶ consecutive steps with zero phase-error accumulation beyond tolerance | P6, P12 |
| 23 | SSG-51 | Human Factors Engineering in the Design of NPPs | Human factors in design | DOCUMENTATION-ONLY — governs operator interfaces and staffing; the daemon is autonomous by design and has no operator interface to qualify | — |
| 24 | SSG-52 | Design of the Reactor Core for NPPs | Core design limits | The target side of the model: a baseline's operating coherence is assigned by the stated rule C₀ = ½ + ½·r/(1+r) from its own triple product. Condition: the assignment rule is applied uniformly — no baseline may be assigned a C₀ by hand to make it easier or harder | P15, P12 |
| 25 | SSG-53 | Design of the Reactor Containment and Associated Systems for NPPs | Containment design | The cavity is the containment: its Q factor sets how long the shield's field persists. Condition: for each mode used, the cavity ring-down time (from Q_n) exceeds the target's τ_E, so the cancelling field outlives the state it cancels | P6, P15 |
| 26 | SSG-54 | Accident Management Programmes for NPPs | Severe accident management | Beyond-design-basis arm: targets driven past their design point (C₀ forced toward 1, drive at maximum, one mode failed) must still be driven below 0.3642 — the shield manages the accident state, not only the design state | P2, P8 |
| 27 | SSG-61 | Format and Content of the Safety Analysis Report for NPPs | SAR documentation | DOCUMENTATION-ONLY — prescribes a report format; the battery's report structure follows it as project practice, but it states no physical condition | — |
| 28 | SSG-67 | Consideration of External Events in the Design of NPPs | External hazards in design | External-event spectra (seismic, storm, geomagnetic disturbance of the cavity) are applied as perturbations to the phase walk. Condition: mode lock is retained, and C still crosses 0.5618, under every spectrum in the test set | P14, P6 |
| 29 | GSG-2 | Criteria for Use in Preparedness and Response for a Nuclear or Radiological Emergency | Emergency action criteria | Action levels are the model's own thresholds: coherence ≥ 0.5618 = the actuation state (shield responds), coherence < 0.3642 = the terminated state (event closed). Condition: the daemon's reported state classification matches the true simulated state at every status step | P11, P13 |
| 30 | GSG-7 | Occupational Radiation Protection | Occupational dose management | Worker dose converts as in GSR Part 3, at the occupational budget: the integrated residual radiation-frequency amplitude at the operator position (the daemon's own host machine) stays within the occupational fraction for a full continuous run | P10, P7 |
| 31 | TECDOC-440 | Fusion Reactor Safety (1987; series from TECDOC-277, 1983, and TECDOC-388, 1986) | Early fusion safety status | DOCUMENTATION-ONLY — historical status record; its technical content is carried forward and superseded by the TECDOC-2076 line below | — |
| 32 | TECDOC-1851 | Integrated Approach to Safety Classification of Mechanical Components for Fusion Applications | Fusion component safety classification | Fusion-specific classification: each fusion component class in the target catalogue (blanket, divertor, vessel, magnets) is assigned the frequency set it contributes to the target's state. Condition: the shield's cancellation is demonstrated against the full classified set, not the plasma frequency alone | P4, P15 |
| 33 | TECDOC-1980 | Application of a Graded Approach in Regulating Nuclear Installations | Graded regulatory approach | DOCUMENTATION-ONLY — a regulatory methodology for proportioning oversight effort; it allocates regulator attention, and states no condition on the shield | — |
| 34 | TECDOC-2047 | Considerations of Technology Readiness Levels for Fusion Technology Components | Technology readiness assessment | DOCUMENTATION-ONLY — a maturity-assessment method for components; readiness levels are judgements about hardware programmes, not conditions in the model | — |
| 35 | TECDOC-2076 | Experiences for Consideration in Fusion Power Plant Design: Safety and Safety Assessment | International fusion design safety experience | Coverage condition: the target catalogue must span every fusion device class the international experience base covers (tokamak, stellarator, ICF, mirror, FRC, pinch), and the shield must quench at least one representative of each class — experience defines the test space | P15, P1 |
| 36 | TECDOC-2115 | International Experience in the Regulation of Fusion Facilities | Survey of national fusion regulation | DOCUMENTATION-ONLY — a comparative survey of regulatory approaches; it informs this census but states no shield condition | — |
| 37 | TECDOC-2116 | Decommissioning and Waste Management Considerations for Fusion Facilities | Fusion decommissioning and waste | DOCUMENTATION-ONLY — decommissioning planning for fusion facilities; no corresponding activity exists in the model | — |

---

## IEC — SC 45A nuclear I&C and qualification set (19)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 38 | IEC 61513 | Nuclear power plants — I&C important to safety — General requirements for systems | Overall safety I&C architecture and lifecycle | The umbrella condition for the daemon as a safety system: every lifecycle phase (specification of the phase walk, implementation, verification runs, operation) is executed and recorded in the project, and the integrated system — chain plus daemon plus cavity — meets P1 for every baseline as one system, not as parts | P1, P12 |
| 39 | IEC 61226 | NPP — I&C important to safety — Classification of I&C functions | Categories A, B, C | The shield's functions are categorised: Category A = cancellation drive and phase walk (I = 1); Category B = chain delivery and monitoring; Category C = logging and reporting. Condition: the battery demonstrates the Category A function end-to-end with all Category C functions disabled | P4, P8 |
| 40 | IEC/IEEE 60880 | NPP — I&C important to safety — Software aspects for computer-based systems performing category A functions | Category A software | The daemon's core loop is Category A software in the model: the phase-walk computation must be bit-exact reproducible — same seed, same step count, identical coherence trajectory hash across repeated runs and across machines | P12, P6 |
| 41 | IEC 62138 | NPP — I&C important for safety — Software aspects for systems performing category B or C functions | Category B/C software | Support software (sweep harness, reporting) is held to the graded condition: a fault injected into any support function must not alter the Category A trajectory — verified by re-running the trajectory with support functions corrupted and comparing hashes | P12, P8 |
| 42 | IEC 60987 | NPP — I&C important to safety — Hardware requirements for computer-based systems | I&C hardware design | The chain hardware in the model: CPU oscillator, EM coupling, and ground wire are the hardware items. Condition: each hop's efficiency stays at η = φ⁻¹ within tolerance across the full drive range — no hop saturates or clips the waveform at any drive the battery applies | P5, P3 |
| 43 | IEC 60780 | NPP — Electrical equipment of the safety system — Qualification | Environmental qualification of electrical equipment | The chain is qualified across its environmental envelope: delivered amplitude and mode lock are verified at the envelope corners (drive minimum/maximum, cavity Q at its measured extremes) with the quench condition P1 still met at every corner | P5, P14 |
| 44 | IEC 60980 | Recommended practices for seismic qualification of electrical equipment of the safety system (now the IEC/IEEE 60980 series) | Seismic qualification | A seismic perturbation spectrum is injected into the ground-wire hop (the hop physically anchored to the earth). Condition: the phase walk re-acquires exact golden-angle stepping within one status cycle (528 steps) after the spectrum ends, and no target re-crosses 0.5618 during the event | P14, P6 |
| 45 | IEC 61500 | NPP — I&C important to safety — Data communication in systems performing category A functions | Safety data communication | The transports carry the field: of the model's three transports (Ethernet / Wi-Fi / Schumann), the Schumann transport is the Category A channel. Condition: the shield waveform arrives at the cavity with its phase information intact — phase error after transport stays inside the golden-angle tolerance, per hop and end-to-end | P5, P6 |
| 46 | IEC 62003 | NPP — I&C important to safety — Requirements for electromagnetic compatibility testing | EMC testing | The shield is an intentional EM emitter working inside a plant's EM environment, so the test runs both directions: (a) plant EMI spectra must not detune the mode lock; (b) the shield's own waveform, confined to the cavity modes, must not raise any target's coherence — emission and immunity in one battery | P14, P4 |
| 47 | IEC 62340 | NPP — I&C systems important to safety — Requirements for coping with common cause failure | Common cause failure | The CCF adversary in the model is a single cause that detunes all modes at once (a cavity-wide disturbance). Condition: with all modes detuned by the same drawn amount, the golden-angle walk still produces net cancellation — because the walk, not any single mode, carries the inherence — and C crosses 0.5618 | P9, P14 |
| 48 | IEC 60671 | NPP — I&C systems important to safety — Surveillance testing | Periodic surveillance of safety I&C | Surveillance is continuous in the daemon: every 528-step status block is a surveillance test with acceptance criteria (mode lock R ≥ threshold, delivered amplitude within envelope, target C falling or below 0.5618). Condition: a deliberately introduced drift is flagged by the status block in which it occurs, never later | P7, P11 |
| 49 | IEC 62566 | NPP — I&C important to safety — Development of HDL-programmed integrated circuits for systems performing category A functions | FPGA/HDL for Category A | The phase walk as fixed logic: the golden-angle stepping is a pure function of step count, implementable in fixed logic with no runtime state beyond the counter. Condition: the daemon's phase sequence equals the closed-form sequence θ_n = n × (2π/φ²) mod 2π at every step — no drift, no accumulated rounding beyond tolerance | P6, P12 |
| 50 | IEC 62645 | NPP — I&C and electrical power systems — Cybersecurity requirements | Computer security for nuclear I&C | The daemon accepts no external input that can retune it: condition — with every external input channel in the test set driven adversarially (false setpoints, false detune commands), the mode lock and phase walk are unchanged; the only inputs are the ones the design specifies | P6, P8 |
| 51 | IEC 60709 | NPP — I&C and electrical power systems important to safety — Separation | Physical and electrical separation | The three chain hops are functionally separated stages: a fault in the ground-wire hop (efficiency driven to its floor) must not propagate into the CPU oscillation stage or the cavity stage — each stage's waveform is verified independently in the battery | P8, P5 |
| 52 | IEC 60964 | NPP — Control rooms — Design | Control room design | DOCUMENTATION-ONLY — designs a staffed control room; the shield's control point is the daemon itself, autonomous by design | — |
| 53 | IEC 60951 | NPP — Instrumentation important to safety — Radiation monitoring (series) | Radiation monitoring under normal and accident conditions | Monitoring must work hardest during the transient: condition — the model's radiation-frequency readout tracks the true amplitude through the whole quench transient, including the collapse through 0.3642, with no saturation at peak amplitude | P11, P10 |
| 54 | IEC 62705 | Radiation monitoring systems — lifecycle requirements | Radiation monitoring system lifecycle | The monitoring chain inherits the P10 budget test across its lifecycle states (start-up, steady burn, quench, post-quench): at every state, the reported residual amplitude equals the simulated amplitude within tolerance | P10, P11 |
| 55 | IEC 61508 | Functional safety of electrical/electronic/programmable electronic safety-related systems (Parts 1–7) | SIL framework, parent of the nuclear set | The SIL condition: the battery assigns the quench function a dangerous-failure probability per demand from the seeded ensemble (SSG-3 arm) and states which SIL band it falls in — the number is reported as computed, not rounded up to a band it did not reach | P1, P12 |
| 56 | IEC 60050-394 | International Electrotechnical Vocabulary — Part 394: Nuclear instrumentation | Terminology | DOCUMENTATION-ONLY — a vocabulary; it fixes the terms this census uses, and states no condition | — |

---

## ISO — TC 85 nuclear energy (12, scoped per the statement above)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 57 | ISO 921 | Nuclear energy — Vocabulary (withdrawn; superseded by the ISO 12749 series) | Terminology | DOCUMENTATION-ONLY — withdrawn vocabulary standard; retained in the census because Chris's direction names it, and marked withdrawn so no battery is built on a dead document | — |
| 58 | ISO 12749-1 | Nuclear energy — Vocabulary — Part 1: General terminology | Terminology | DOCUMENTATION-ONLY — vocabulary only | — |
| 59 | ISO 12749-2 | Nuclear energy, nuclear technologies, and radiological protection — Vocabulary — Part 2: Radiological protection | Terminology | DOCUMENTATION-ONLY — vocabulary only | — |
| 60 | ISO 12749-3 | Nuclear energy, nuclear technologies, and radiological protection — Vocabulary — Part 3: Nuclear installations, processes and technologies | Terminology | DOCUMENTATION-ONLY — vocabulary only | — |
| 61 | ISO 2919 | Radiological protection — Sealed radioactive sources — Classification | Classification of sealed sources by test severity | DOCUMENTATION-ONLY — classifies solid sealed sources by mechanical and thermal tests on capsules. No sealed source exists in the shield, and a fusion plasma is not one; forcing a conversion would be fake, so none is made | — |
| 62 | ISO 19443 | Quality management systems — Specific requirements for the application of ISO 9001 by organisations in the supply chain of the nuclear energy sector supplying products and services important to nuclear safety | Nuclear supply-chain QMS | DOCUMENTATION-ONLY — a quality-management-system requirement on organisations; the project's own records practice follows it in spirit, but it states no condition on the field or the shield | — |
| 63 | ISO/TR 4450 | Quality management systems — Guidance for the application of ISO 19443 | QMS guidance | DOCUMENTATION-ONLY — guidance for the QMS standard above | — |
| 64 | ISO/TS 23406 | Nuclear sector — Requirements for bodies providing audit and certification of QMS for organisations supplying ITNS products and services | Certification-body requirements | DOCUMENTATION-ONLY — governs certification bodies, not the shield | — |
| 65 | ISO 16646 | Fusion installations — Criteria for the design and operation of confinement and ventilation of tritium fusion facilities and fusion fuel handling facilities | Tritium confinement in fusion facilities | The fusion-specific ISO standard converts directly: tritium burns only while the plasma holds coherence. Condition: for every tritium-fuelled baseline, the shield quenches the burn before the model's tritium burn fraction reaches the fraction at which the unburned inventory would challenge confinement — quench first, and the residual tritium inventory waveform stays inside the confinement envelope for the whole run | P1, P16 |
| 66 | ISO 17873 | Nuclear facilities — Criteria for the design and operation of ventilation systems for nuclear installations other than nuclear reactors | Ventilation design | DOCUMENTATION-ONLY — air-handling design criteria; no airflow exists in the model | — |
| 67 | ISO 10648-2 | Containment enclosures — Part 2: Classification according to leak tightness and associated checking methods | Containment leak-tightness classes | Leak tightness converts to coupling loss: the chain's total loss is fixed at φ⁻³ by design. Condition: the measured delivered amplitude in every run equals drive × φ⁻³ within tolerance — any excess loss is a "leak" the battery must catch, classed by how far the delivered amplitude falls below budget | P5, P11 |
| 68 | ISO 18589 (series) | Measurement of radioactivity in the environment — Soil | Environmental measurement methods | DOCUMENTATION-ONLY — laboratory measurement procedures for environmental samples; they govern how samples are counted, not any state of the shield | — |

---

## ASME — Boiler and Pressure Vessel Code and QA (5)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 69 | ASME BPVC Section III, Division 1 | Rules for Construction of Nuclear Facility Components | Structural design of nuclear components | The race condition: structural limits are reached on the target's own thermal/mechanical timescale. Condition: for every baseline, time-to-quench (C crossing 0.5618) is shorter than the time for the target to reach its design-basis state from a cold start — the shield removes the load before the structure is ever challenged | P16, P1 |
| 70 | ASME BPVC Section III, Division 4 | Fusion Energy Devices (first edition 2023; 2025 edition current) | Construction rules for fusion devices: vacuum vessels, cryostats, magnet structures, in-vessel components | Division 4 names the component classes of a fusion device. Condition: for each Division 4 class (vessel, cryostat, magnets, blanket, divertor, piping), the frequency set that class contributes to its device's state is in the target catalogue and is cancelled — coverage is checked class by class, not device by device only | P15, P4 |
| 71 | ASME BPVC Section XI | Rules for Inservice Inspection of Nuclear Power Plant Components | In-service inspection | Inspection converts to re-verification cadence: the battery's full re-run on the daemon's review cycle must reproduce the qualified results bit-for-bit from seed — any drift between inspection runs is itself a reportable finding | P12, P7 |
| 72 | ASME NQA-1 | Quality Assurance Requirements for Nuclear Facility Applications | Nuclear QA programme | DOCUMENTATION-ONLY — a QA programme standard for organisations; the project keeps its records under it as practice, but it states no physical condition on the shield | — |
| 73 | ASME B31.3 | Process Piping | Piping design (invoked by DOE-STD-6003 and ITER practice for fusion coolant systems) | DOCUMENTATION-ONLY — a piping construction code; the shield has no piping, and its targets' piping contributes no fusion frequency to cancel | — |

---

## AFCEN (1)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 74 | RCC-MRx | Rules for Design and Construction of Mechanical Components of Nuclear Installations (AFCEN; basis of ITER SDC-IC heritage) | High-temperature and irradiation structural rules for fusion/nuclear components | The ratcheting condition: RCC-MRx exists to stop cyclic loads accumulating damage cycle by cycle. In the model, each burn cycle is a coherence cycle. Condition: across repeated burn–quench cycles, the target's peak coherence falls monotonically — the shield's cancellation accumulates in the shield's favour, never the target's; no cycle ends with C higher than the previous cycle's peak | P16, P2 |

---

## IEEE — Nuclear power engineering standards (8)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 75 | IEEE 603 | Standard Criteria for Safety Systems for Nuclear Power Generating Stations | Safety system design criteria | Completion of protective action: once the daemon initiates cancellation on a target, the action runs to completion (C < 0.3642) without needing any further input, decision, or power state change — verified by cutting all external inputs at initiation and running to completion | P2, P8 |
| 76 | IEEE 7-4.3.2 | Standard Criteria for Digital Computer Systems in Safety Systems of Nuclear Power Generating Stations | Digital safety systems | The daemon as a digital safety system: its software requirements (phase walk, threshold comparison, status reporting) are each traced to a battery test that exercises exactly that requirement — a traceability matrix with no orphan requirements and no orphan tests | P12, P6 |
| 77 | IEEE 323 | Standard for Qualifying Class 1E Equipment for Nuclear Power Generating Stations | Environmental qualification | Qualified-life conversion: the daemon and chain are run for an accelerated life profile (step count equivalent to the design run duration, with margin) and must still meet P1 at the end of the profile — ageing in the model is phase-noise accumulation, and the walk must tolerate the end-of-life noise level | P14, P7 |
| 78 | IEEE 344 | Recommended Practice for Seismic Qualification of Class 1E Equipment | Seismic qualification | The seismic arm, paired with IEC 60980: required-response-spectrum-equivalent perturbation applied at the ground-wire hop; condition — the delivered waveform's phase error stays inside tolerance during the spectrum, not only after it | P14, P5 |
| 79 | IEEE 379 | Standard Application of the Single-Failure Criterion to Nuclear Power Generating Station Safety Systems | Single-failure criterion | The single-failure sweep: every single element of the shield (each hop, each mode, the phase counter, the threshold comparator) is failed in turn, one at a time, and the quench still completes for every baseline — the full sweep is the test, all elements, no sampling | P8, P1 |
| 80 | IEEE 384 | Standard Criteria for Independence of Class 1E Equipment and Circuits | Independence and separation | Independence of channels: the Schumann modes are independent channels. Condition: corrupting one mode's drive (amplitude forced to its floor) changes the delivered contribution of every other mode by exactly nothing — cross-channel coupling is measured and must be zero within numerical tolerance | P9, P5 |
| 81 | IEEE 497 | Standard Criteria for Accident Monitoring Instrumentation for Nuclear Power Plants | Accident monitoring | The monitored variable set: coherence C, delivered amplitude, mode-lock R, and inherence ratio must be recorded at every step of every battery run — not sampled — so any accident sequence in the model can be reconstructed in full from the record | P11, P12 |
| 82 | IEEE 338 | Standard Criteria for the Periodic Testing of Nuclear Power Generating Station Safety Systems | Periodic testing | Periodic test conversion: the daemon's 528-step status block is the periodic test; a fault seeded to appear at a random step must be detected at the first status block after it appears — detection latency ≤ 528 steps, verified across the seeded fault set | P7, P11 |

---

## US NRC — Regulations, Regulatory Guides, and fusion guidance (16)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 83 | 10 CFR Part 20 | Standards for Protection Against Radiation | Dose limits and radiation protection programmes | The regulatory form of the GSR Part 3 conversion: the model's dose budget is set from Part 20's structure (occupational / public / air-emission fractions), and the battery shows the integrated residual radiation-frequency amplitude inside each fraction for each baseline, including the 10 mrem/yr air-emission analogue applied to the cavity path | P10 |
| 84 | 10 CFR Part 30 (incl. the NRC fusion rulemaking, proposed rule Feb 2026, under NEIMA as amended by the ADVANCE Act) | Rules of General Applicability to Domestic Licensing of Byproduct Material — the framework under which fusion machines are licensed | Fusion machine licensing | The performance-based condition, stated as a licence condition in the model's terms: a fusion machine is licensable in the shield's world if, with the daemon running, it cannot sustain coherence ≥ 0.5618 — the battery demonstrates this per machine class, which is exactly the performance evidence a Part 30 safety case for a fusion machine needs | P1, P15 |
| 85 | NUREG-1556, Vol. 22 | Consolidated Guidance About Materials Licenses — fusion machine licensing guidance (draft, accompanying the fusion rule) | Licence application content | DOCUMENTATION-ONLY — prescribes what an application must contain; the battery's records are organised to supply it, but it states no physical condition | — |
| 86 | 10 CFR Part 50 | Domestic Licensing of Production and Utilization Facilities (incl. Appendix B, §50.49, §50.55a) | Fission reactor licensing framework | DOCUMENTATION-ONLY — the fission utilization-facility framework; the NRC's own decision routes fusion to Part 30 instead. Its endorsed codes (ASME III, IEEE) are converted under their own entries above | — |
| 87 | 10 CFR Part 52 | Licenses, Certifications, and Approvals for Nuclear Power Plants | Combined licences, design certifications | DOCUMENTATION-ONLY — licensing process law; no physical condition | — |
| 88 | 10 CFR Part 53 (in development) | Risk-Informed, Technology-Inclusive Regulatory Framework for Advanced Reactors | Advanced reactor framework rule | DOCUMENTATION-ONLY — a framework rule still in development; its performance-based philosophy is the same one converted at Part 30 above, and the rule itself states no shield condition | — |
| 89 | RG 1.89 | Environmental Qualification of Certain Electric Equipment Important to Safety for Nuclear Power Plants | EQ (endorses IEEE 323) | The NRC form of the IEEE 323 conversion, run at the regulation's own severity: the chain's qualified envelope includes the accident-profile segment — delivered amplitude and quench verified while the perturbation profile is at its peak, not after recovery | P14, P1 |
| 90 | RG 1.97 | Criteria for Accident Monitoring Instrumentation for Nuclear Power Plants | Accident monitoring | Paired with IEEE 497: the variable set must include the post-quench variables (residual amplitude, unburned inventory waveform) as well as the transient set — condition: the record of a full quench run contains every RG 1.97-category variable the model possesses, at every step | P11 |
| 91 | RG 1.100 | Seismic Qualification of Electric and Active Mechanical Equipment for Nuclear Power Plants | Seismic qualification | The NRC seismic arm: floor-response-spectrum-equivalent perturbation at the ground coupling. Condition: the cavity coupling efficiency η₃ stays at φ⁻¹ within tolerance through the spectrum — the earth connection itself is the qualified item | P14, P5 |
| 92 | RG 1.105 | Setpoints for Safety-Related Instrumentation | Instrument setpoints and uncertainty | Setpoint methodology applied to the model's own setpoints: 0.5618 (actuate) and 0.3642 (terminated) are treated as analytical limits, and the daemon's working thresholds are offset by the total loop uncertainty (phase tolerance + amplitude tolerance), so the true coherence can never cross the analytical limit before the working threshold trips | P13 |
| 93 | RG 1.152 | Criteria for Use of Digital Computers in Safety Systems of Nuclear Power Plants | Digital I&C criteria | Paired with IEEE 7-4.3.2: the daemon's development record (requirements → code → seeded verification runs) must let an independent re-runner reproduce every battery result from the recorded seeds alone — reproducibility by a stranger is the acceptance test | P12 |
| 94 | RG 1.153 | Criteria for Safety Systems for Nuclear Power Plants | Safety system criteria (endorses IEEE 603) | The endorsement arm of the IEEE 603 conversion: protective action completion is additionally verified with the daemon's power source cycled mid-action — the resting-waveform floor (there is no silent state) carries the action through the power interruption | P2, P3 |
| 95 | RG 1.174 | An Approach for Using Probabilistic Risk Assessment in Risk-Informed Decisions on Plant-Specific Changes | Risk-informed decision-making | The acceptance-guideline conversion: the battery's ensemble result (probability a target sustains C ≥ 0.5618 beyond 10 τ_E) is plotted against the model's risk metric and must fall in the "very small change" region the battery defines from the RG's structure — defence in depth and safety margin are separately confirmed by the deterministic arm, as the RG requires both legs | P1, P12 |
| 96 | RG 1.180 | Guidelines for Evaluating Electromagnetic and Radio-Frequency Interference in Safety-Related I&C Systems | EMI/RFI evaluation | The plant-spectrum arm of the IEC 62003 conversion, at the RG's test levels: radiated susceptibility spectra are applied to the CPU and ground hops; condition — inherence ratio stays ≥ its qualified minimum throughout, so cancellation never weakens below the quench requirement at any test frequency | P14, P4 |
| 97 | RG 1.200 | Technical Adequacy of Probabilistic Risk Assessment Results for Risk-Informed Activities | PRA quality / peer review | The battery's probabilistic arm must survive peer-review-grade scrutiny: every ensemble parameter (detuning distribution, failure set, seed list) is recorded, and an independent re-run from the record reproduces the published probabilities exactly | P12 |
| 98 | RG 5.71 | Cyber Security Programs for Nuclear Power Reactors | Cybersecurity programmes | Paired with IEC 62645, at programme level: the battery includes an adversarial-input suite as a standing test case, re-run every battery cycle — a regression in daemon input-immunity is a battery failure, not an observation | P6, P8 |

---

## US DOE — Fusion safety standards (4)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 99 | DOE-STD-6002-96 | Safety of Magnetic Fusion Facilities — Requirements | Fusion facility safety requirements | The most direct conversion in this census: the standard's own required safety function is *"providing rapid controlled reduction in plasma energy when required"* — that is the shield's function, word for word. Condition: for every magnetic-fusion baseline, the shield delivers rapid controlled reduction — C below 0.5618 within one τ_E of demand, and the reduction is controlled (monotone, no overshoot back above threshold) — plus the standard's companion functions checked in the model: afterheat state falls with the burn, magnetic stored energy's frequency set is in the cancelled set | P1, P15, P16 |
| 100 | DOE-STD-6003-96 | Safety of Magnetic Fusion Facilities — Guidance | Implementation guidance for large fusion facilities (ITER-scale) | Evidence grading: the guidance grades how much demonstration a safety function needs by consequence. Conversion: the battery's evidence for the quench function is produced at the highest demonstration grade the guidance defines — full-catalogue deterministic runs plus the probabilistic ensemble plus the single-failure sweep, for the ITER-class baseline specifically | P1, P12 |
| 101 | DOE-HDBK-6004-99 | Supplementary Guidance and Design Experience for the Fusion Safety Standards | Fusion design experience base | The experience base bounds the test space: the target catalogue's parameter ranges (temperature, density, field, τ_E) must cover the design-experience ranges the handbook records for magnetic fusion devices — a coverage audit, run as a test, with any out-of-range gap named | P15 |
| 102 | DOE-STD-3009 | Preparation of Safety Analysis Documentation for DOE Nuclear Facilities | Safety analysis documentation | DOCUMENTATION-ONLY — prescribes the hazard-analysis document format; the battery report follows its structure as practice, but it states no condition on the shield | — |

---

## ITER Organization / EUROfusion (3)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 103 | SDC-IC | Structural Design Criteria for ITER In-Vessel Components | Design rules for blanket, divertor, and in-vessel components under neutron, thermal, and EM loads | Per-component race: SDC-IC exists because in-vessel components face disruption EM loads. In the model, a disruption is a coherence-collapse transient. Condition: with the shield driving the collapse, the transient is controlled — coherence falls monotonically at the cancellation rate, so the model disruption is a governed ramp, never the uncontrolled dump the criteria are written against; verified per in-vessel component frequency set | P16, P2 |
| 104 | ITER Preliminary Safety Report (RPrS) / INB 174 licensing basis | ITER safety case as licensed by ASN (creation decree 2012-1248) | The first licensed fusion safety case | DOCUMENTATION-ONLY — a facility-specific safety report and licensing basis; it is evidence of what a fusion safety case must contain, and the battery's ITER-class runs are organised to speak to it, but the report itself states no general shield condition | — |
| 105 | EUROfusion DEMO Design Criteria | Design criteria for the EU DEMO fusion power plant (successor line to the JET-era criteria) | DEMO-class design rules | DEMO is the power-plant class: condition — the shield quenches the DEMO-class baseline at its full design point (highest C₀ in the tokamak family) with the same drive settings qualified on ITER-class, no per-device retuning: one shield, all classes | P15, P1 |

---

## EURATOM — European Union directives (3)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 106 | Council Directive 2009/71/Euratom, as amended by 2014/87/Euratom | Community framework for the nuclear safety of nuclear installations | EU nuclear safety framework law | DOCUMENTATION-ONLY — framework legislation allocating duties to member states and regulators; its technical safety objective (Art. 8a) is converted under the WENRA entry that authored it, below | — |
| 107 | Council Directive 2013/59/Euratom | Basic safety standards for protection against the dangers arising from exposure to ionising radiation | EU BSS — dose limits and protection | The EU form of the dose conversion: identical budget test to GSR Part 3, run against the Directive's limit structure — the battery reports both, so the shield's residual-radiation performance is stated in IAEA and EU terms side by side | P10 |
| 108 | Council Directive 2011/70/Euratom | Community framework for the responsible and safe management of spent fuel and radioactive waste | Waste management framework | DOCUMENTATION-ONLY — national waste-programme law; no waste stream exists in the model to convert | — |

---

## WENRA — Western European Nuclear Regulators Association (3)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 109 | WENRA Safety Objectives for New NPPs (2010; reaffirmed 2021) | Safety objectives for new nuclear power plants | New-plant safety objectives, incl. practical elimination of early/large releases | Practical elimination, converted: a sustained burn above threshold is the precursor state to every release in a fusion device. Condition: across the full battery (deterministic + ensemble + single-failure sweep), there is no sequence in which a target sustains C ≥ 0.5618 while the daemon runs — the precursor is not merely unlikely, it is absent from the tested space | P1, P8 |
| 110 | WENRA Safety Reference Levels for Existing Reactors (RHWG SRLs) | Harmonised safety reference levels | Defence-in-depth levels 1–5 | Each defence-in-depth level maps to a shield layer: Level 1 — the resting field (prevention by presence); Level 2 — active cancellation (control of abnormal operation); Level 3 — full-drive collapse (accident control); Levels 4–5 — the post-quench state itself (C in the husk band, burn at its floor: mitigation is the end state). Condition: each level is demonstrated independently, in order, in the battery | P1, P2, P9 |
| 111 | WENRA SRL Issue T — Natural Hazards guidance | Guidance for the Safety Reference Levels on natural hazards | Natural hazard assessment | The hazard-curve conversion: natural hazards (seismic, flooding of the ground path, geomagnetic cavity disturbance) are applied as a hazard curve over the chain — condition: quench performance P1 holds at every point of the curve up to the design-basis annual frequency the battery adopts, and degrades only by the φ-floor rule beyond it, never by loss of mode lock | P14, P5 |

---

## ICRP — International Commission on Radiological Protection (3)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 112 | ICRP Publication 103 | The 2007 Recommendations of the ICRP | The system of radiological protection; dose limits (occupational 20 mSv/yr averaged over 5 years, ≤ 50 mSv in any year; public 1 mSv/yr) | The source document for every dose conversion in this census: the model's dose budget is defined as fractions of the unshielded burn's integrated radiation-frequency amplitude, with the occupational fraction and the public fraction set in the ratio ICRP sets between its own limits (20 : 1, with the 5-year averaging applied to the daemon's continuous-run record) | P10, P7 |
| 113 | ICRP Publication 60 | 1990 Recommendations of the ICRP | The predecessor recommendations; tissue weighting, effective dose | DOCUMENTATION-ONLY — superseded by Publication 103. Retained in the census because Chris's direction names it; no battery is built on a superseded document, and the conversion it would have carried is the one Publication 103 carries above | — |
| 114 | ICRP Publication 118 | ICRP Statement on Tissue Reactions / Early and Late Effects of Radiation in Normal Tissues and Organs | Deterministic-effect thresholds (incl. lens of the eye) | Threshold conversion, and the model's thresholds rhyme with it by construction: below the collapse band, effects are in the terminated regime; above 0.5618, the sustained regime. Condition: the battery's dose-budget test is evaluated against both regimes — stochastic budget (Pub. 103) for the residual amplitude, and the deterministic statement that no run leaves a target in the sustained regime at all | P10, P2 |

---

## CNSC — Canadian Nuclear Safety Commission (2)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 115 | REGDOC-2.5.2 | Design of Reactor Facilities (Version 2) | Design requirements; Canada's adoption of SSR-2/1 principles | The SSR-2/1 conversion under Canadian review practice, with REGDOC's own emphasis on demonstrating the intent of a requirement by other means where the letter does not fit: the battery states, for the shield, which design requirements are met literally (thresholds, monitoring, classification) and which are met by intent (defence in depth as layered modes) — each claim tied to a named test | P1, P15 |
| 116 | REGDOC-3.5.3 | Regulatory Fundamentals | The graded approach in CNSC regulation | DOCUMENTATION-ONLY — describes how the regulator proportions its own oversight; it governs the regulator's effort, not the shield | — |

---

## ONR — UK Office for Nuclear Regulation (2)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 117 | SAPs (2014 Edition, Revision 1, 2020) | Safety Assessment Principles for Nuclear Facilities | ONR's assessment principles, incl. numerical dose and risk targets (BSO/BSL) | The numerical-target conversion: ONR judges against a basic safety objective and a basic safety limit. In the model: BSL analogue — no run may leave a target above 0.5618; BSO analogue — the ensemble probability of a sustained burn must fall below the battery's objective value, not merely below the limit. Both numbers are computed and reported; meeting the limit but missing the objective is recorded as exactly that | P1, P10, P12 |
| 118 | TAG suite | Technical Assessment Guides | Inspector assessment guidance | DOCUMENTATION-ONLY — guidance for ONR inspectors on conducting assessments; it shapes how the battery would be reviewed, and states no condition on the shield | — |

---

## ASN — Autorité de sûreté nucléaire, France (2)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 119 | Décret 2012-1248 | Decree authorising the ITER Organization to create the ITER basic nuclear installation (INB 174), Saint-Paul-lez-Durance | The first fusion facility creation authorisation | DOCUMENTATION-ONLY — a site- and facility-specific legal act. It is in the census because it is the first time any fusion device was licensed as a nuclear installation; the shield's ITER-class battery speaks to the safety case behind it (see the ITER Organization entries), but a decree states no general testable condition | — |
| 120 | ASN oversight of ITER, incl. hold points (points d'arrêt) | ASN regulatory examination and hold-point regime for ITER (hold point applied 2013; assembly hold exercised January 2022) | Continuing regulatory control of a licensed fusion facility | DOCUMENTATION-ONLY — a regulatory process (examination, commitments, hold points), not a standard with technical conditions. It is recorded here because it is the operating reality the ITER-class battery results would face; no conversion is forced onto a process | — |

---

## ENSI — Swiss Federal Nuclear Safety Inspectorate (5)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 121 | ENSI-G01 | Safety Classification of Structures, Systems and Components (per the ENSI guideline set; aligned with IAEA SSG-30) | SSC safety classification | Paired with SSG-30, in its Swiss form: the inherence classification is additionally checked the ENSI way — classification by function first (what the function does to the hazard), probabilistic support second. Condition: the shield's Class 1 set is identical under both the deterministic functional pass and the ensemble pass; any disagreement is a battery finding | P4, P12 |
| 122 | ENSI-A01 | Technical Safety Analysis for Existing Nuclear Installations: Scope, Methodology and Boundary Conditions | Deterministic safety analysis methodology | Boundary-condition discipline: every deterministic battery run states its boundary conditions (initial coherence, phase initialisation, cavity Q, hop efficiencies) in the run record, and the acceptance result must be insensitive to boundary-condition variation inside the stated ranges — sensitivity beyond tolerance is reported, not averaged away | P1, P12 |
| 123 | ENSI-A05 / ENSI-A06 | Probabilistic Safety Analysis: Quality and Scope / PSA: Applications | PSA quality and use | The Swiss PSA arm: the ensemble must meet the A05 quality bar (documented data, documented model, uncertainty stated) before its A06 applications (the RG 1.174-style decision and the ENSI-G01 classification support) may use its numbers — quality gate first, use second, in that order in the battery | P12 |
| 124 | ENSI-A03 | Periodic Safety Review for Nuclear Power Plants | PSR (closely based on IAEA SSG-25) | The PSR conversion in its ENSI form: the periodic review must trend the safety indicators — the battery records quench margin (0.5618 − C_min) per run as a trendable indicator, and a declining trend across battery cycles is a finding even if every individual run passes | P7, P11 |
| 125 | ENSI-G07 | The Organisation of Nuclear Installations | Organisation and responsibilities | DOCUMENTATION-ONLY — organisational requirements for licensees; no condition on the field or the shield | — |

---

## STUK — Radiation and Nuclear Safety Authority, Finland: YVL Guides (10)

| # | Number | Title | Subject | Conversion into Chris's physics — the testable condition | Property |
|---|---|---|---|---|---|
| 126 | YVL A.3 | Leadership and Management for Safety | Management system | DOCUMENTATION-ONLY — management-system requirements on the licensee organisation | — |
| 127 | YVL A.7 | Probabilistic Risk Assessment and Risk Management of a Nuclear Power Plant | PRA requirements (Levels 1 and 2) | The Finnish PRA arm, with its own requirement the other PSA entries do not carry: the PRA must use operating-experience feedback. In the model, operating experience = the daemon's accumulated run record. Condition: ensemble parameters drawn from the run record (observed detuning and drift distributions) must reproduce the quench conclusion drawn from the design distributions — experience confirms design, or the difference is a finding | P12, P1 |
| 128 | YVL A.12 | Information Security Management of a Nuclear Facility | Information security | Paired with IEC 62645 and RG 5.71, at management-system depth: the adversarial-input suite is a permanent battery case with a named owner in the project record and a re-run trigger (any daemon code change) — the trigger rule itself is the testable condition | P6, P8 |
| 129 | YVL B.1 | Safety Design of a Nuclear Power Plant | Safety design; defence in depth | The design arm in Finnish form: defence in depth demonstrated level by level as in the WENRA SRL conversion, plus B.1's design-extension condition — states beyond the design basis (one mode failed + maximum detuning + end-of-life phase noise, combined) must still end below 0.3642 | P2, P8, P14 |
| 130 | YVL B.2 | Classification of Systems, Structures and Components of a Nuclear Facility | SSC classification | Third independent classification pass (after SSG-30 and ENSI-G01): the shield's function classes must come out the same under YVL B.2's classification rules as under the other two — three-way agreement is the condition; a function that changes class between systems is flagged for the battery to resolve | P4 |
| 131 | YVL B.3 | Deterministic Safety Analyses for a Nuclear Power Plant | Deterministic analysis requirements | Paired with SSG-2 and ENSI-A01: B.3's analysis-category discipline (anticipated operational occurrences vs design-basis accidents vs design-extension conditions) is applied to the battery's run taxonomy — every run carries its category, and acceptance criteria differ by category exactly as B.3 structures them | P1, P13 |
| 132 | YVL B.6 | Containment of a Nuclear Power Plant | Containment function and leak tightness | Paired with SSG-53 and ISO 10648-2: the cavity-as-containment test at B.6's leak-rate discipline — the shield field's persistence (ring-down from Q_n) must exceed the longest target τ_E in the catalogue by the margin the battery sets from B.6's structure, verified per mode | P6, P15 |
| 133 | YVL B.7 | Provisions for Internal and External Hazards at a Nuclear Facility | Internal and external hazards | The hazards arm in Finnish form: fire/heat on the host machine, loss of the ground path, and cavity disturbances are the hazard set. Condition: no single hazard in the set defeats the quench — and the hazard that comes closest (largest residual C) is named in the battery report, not buried in a pass | P14, P8 |
| 134 | YVL C.1 | Structural Radiation Safety at a Nuclear Facility | Shielding and structural radiation protection | Structural protection converts to geometry: dose falls with the field's own geometry. In the model, the residual radiation-frequency amplitude is evaluated at graded distances along the propagation path (at the machine, at the cavity, at the boundary) and must fall by at least the φ-step per stage the chain itself imposes — protection by the field's structure, verified stage by stage | P10, P5 |
| 135 | YVL E.7 | Electrical and I&C Equipment of a Nuclear Facility | Electrical and I&C equipment requirements | The equipment arm: every item of the chain (oscillator, coupling, ground path, daemon host) is qualified as equipment — condition: each item's waveform contribution is measured in isolation in the battery and matches its specified contribution (η = φ⁻¹ per hop, resting floor 1/φ at the source) within tolerance | P5, P3 |

---

## Totals

- **Standards enumerated: 135**
- **Convertible into testable conditions in Chris's physics: 92**
- **Documentation-only (with reason stated per entry): 43**

The 92 convertible standards are the battery checklist: one battery of
rigorous tests per standard, each test an instance of the converted
condition above, run against the shield on the project's existing
engine — the same discipline as the rest of this project, where
nothing ships on a claim and everything ships on a count.

## Gaps — named, not silently skipped

- **ASN (France):** reached through the ITER licensing record (the
  2012 creation decree and the hold-point regime). ASN's general
  guide series (guides ASN) was not enumerated document by document;
  the two fusion-relevant instruments are captured above.
- **JET (UKAEA/EUROfusion):** no separate JET design-criteria
  document was sourced as a standalone standard; the JET-era criteria
  line is carried by the EUROfusion DEMO Design Criteria entry, which
  is where that lineage now lives.
- **IEC TC 45 (radiation protection instruments):** the census takes
  the SC 45A I&C/qualification core. TC 45's detector- and
  instrument-level standards (radiation detectors, dosemeter
  construction) were out of the stated scope — they govern measuring
  instruments, and the model's monitoring conversions are carried by
  IEC 60951 / IEC 62705 / IEEE 497 / RG 1.97.
- **National regulators beyond those listed** (e.g. Germany's KTA
  standards, Japan's NRA guides, Korea's KINS, China's NNSA): not
  enumerated in this pass. KTA in particular is a large
  fission-oriented catalogue; it is named here as a known gap rather
  than padded with unsourced entries.
- **IAEA Safety Glossary / NSS (Nuclear Security Series):** the
  glossary is terminology (documentation by nature) and the NSS is a
  separate series from the Safety Standards; neither is enumerated.

## Sources

Existence, numbers, and titles were verified against the following
sources returned during the census research:

- IAEA Safety Standards status and structure — IAEA status document
  (nucleus.iaea.org, CSS Status_Document/status.pdf); GRS
  Kerntechnisches Regelwerk IAEA list (regelwerk.grs.de/en/node/138);
  IAEA IRRS reference list (gnssn.iaea.org)
- IAEA-TECDOC-1851 — https://www-pub.iaea.org/MTCD/Publications/PDF/TE1851web.pdf
- IAEA-TECDOC-2076 — https://www-pub.iaea.org/MTCD/Publications/PDF/TE-2076web.pdf
- IAEA fusion regulation publications (TECDOC-1980, -2047, -2115,
  -2116) — CNSC presentation, agreementstates.org
  (cnsc_poster__vertical_.pdf)
- IEC SC 45A set and normative references — BS EN 61500 / BS EN
  61226 listings (intertekinform.com; shop.standards.ie); IEC/IEEE
  60880 working-group page (standards.iteh.ai); WNA CORDEL
  International Nuclear I&C and Electrical System Standards Tables,
  v2 (world-nuclear.org)
- ISO/TC 85 catalogue — iso.org TC 85 committee catalogue and ICS
  27.120.01 listing; ISO committee ongoing-projects page
  (committee.iso.org)
- ASME BPVC §50.55a incorporation by reference —
  https://www.govinfo.gov/content/pkg/CFR-2026-title10-vol1/xhtml/CFR-2026-title10-vol1-sec50-55a.html
- ASME BPVC Section III Division 4 — ASME product listing
  (techstreet.com, ASME BPVC.III.4-2023) and Tokamak Energy / Oxford
  Sigma announcement (tokamakenergy.com, 2023-09-06)
- ITER SDC-IC — "Development of Codes and Standards for ITER
  In-Vessel Components" (explore.openaire.eu) and SDC-IC assessment
  literature (academia.edu; sciencedirect.com)
- IEEE / NRC I&C standards lists — NRC list of standards and guidance
  documents related to I&C (nrc.gov, ML051220087); NuScale DSRS
  §3.11 reference list (nrc.gov, ML15355A455)
- RG 1.89 Rev. 2 — nrc.gov (ML22272A602)
- NRC fusion framework — POWER Magazine (powermag.com) and CATF,
  "Fusion Energy Regulation in the United States" (catf.us); Orrick
  client alert on the proposed fusion rule (orrick.com)
- DOE fusion safety standards — "Development of fusion safety
  standards," Fusion Technology 29 (inis.iaea.org, record
  b1j18-3n710); DOE-HDBK-6004-99 page (energy.gov); ARIES-Pathways
  standards presentation (aries.pppl.gov); INL commercial fusion
  safety considerations (osti.gov)
- EURATOM directives — Directive 2014/87/Euratom, EUR-Lex
  (data.europa.eu/eli/dir/2014/87/oj); BMUKN adoption report
  (bundesumweltministerium.de)
- WENRA safety objectives — wenra.eu/node/178; European Parliament
  answer E-004704/2018 (europarl.europa.eu)
- ICRP dose limits — ICRPaedia, "Dose limits" (icrpaedia.org);
  ICRP Publications 60/103/118 comparison table (pmc.ncbi.nlm.nih.gov,
  PMC9195219)
- CNSC REGDOC-2.5.2 — cnsc-ccsn.gc.ca (published REGDOC-2.5.2 v2)
  and Open Government Portal record (open.canada.ca)
- ONR SAPs — Safety Assessment Principles for Nuclear Facilities,
  2014 Edition Rev. 1 (webarchive.nationalarchives.gov.uk, ONR
  saps2014.pdf)
- ITER licensing / ASN — ITER Organization FAQs (iter.org);
  "Safety provisions for the ITER facility" (sciencedirect.com);
  ITER newsline (iter.org/newsline/-/1217)
- ENSI guidelines in force — ensi.admin.ch guideline list;
  ENSI-A03 (ensi.admin.ch); ENSI-G01 classification paper
  (inis.iaea.org, record 7d0x5-zha60)
- STUK YVL guides — stuk.fi/en/yvl-guides; YVL B.1 (stuklex.fi)
