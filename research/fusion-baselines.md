# Research — How Fusion Is Sustained: Lawson + the Corporate Baselines

Design numbers (category 1): the published parameters of the fusion
systems as industry builds them. These are the test targets.

## The Lawson criterion

A D–T plasma burns on its own when the alpha particles it produces
deposit more heat than the plasma loses. In triple-product form:

```
n · T · τ_E  ≥  3 × 10²¹  m⁻³ · keV · s        (D–T ignition)
```

n = density, T = temperature, τ_E = energy confinement time.
Fusion power density:

```
P_fus = n_D · n_T · ⟨σv⟩ · E_DT · V,   E_DT = 17.6 MeV
Q = P_fus / P_aux        (gain over external heating)
```

Alpha self-heating is the 3.5 MeV alpha share: P_α = P_fus × 3.5/17.6.
Confinement degrades with heating power (IPB98(y,2) scaling,
τ_E ∝ P^(−0.69)) — included in the tokamak baselines.

D–T reactivity ⟨σv⟩ (representative Bosch–Hale values, m³/s), used as a
log–log interpolation table in the code:

| T (keV) | 1 | 2 | 5 | 8 | 10 | 15 | 20 | 30 | 50 | 100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ⟨σv⟩ ×10²² | 0.003 | 0.02 | 0.13 | 0.7 | 1.1 | 2.6 | 4.2 | 6.3 | 8.5 | 8.4 |

## Baseline 1 — ITER-class tokamak (magnetic confinement)

| Parameter | Value |
|---|---|
| Major / minor radius | R = 6.2 m, a = 2.0 m → V = 2π²Ra² ≈ 490 m³ |
| Toroidal field | B = 5.3 T |
| Density | n = 1.0 × 10²⁰ m⁻³ |
| Temperature | T = 15 keV (~150 million °C) |
| Confinement time | τ_E ≈ 3.0 s (design range 3–4 s) |
| Auxiliary heating | P_aux = 50 MW |
| Design point | P_fus ≈ 500 MW, Q ≈ 10, pulses ~400 s |
| Triple product | 1.0e20 × 15 × 3.0 = 4.5 × 10²¹ (1.5× Lawson) |
| Plasma frequency f_pe | ≈ 90 GHz (8980·√n[cm⁻³]) |
| Electron cyclotron f_ce | 148 GHz (28 GHz/T × 5.3 T) |
| Ion cyclotron f_ci (D) | ≈ 40 MHz |

## Baseline 2 — SPARC-class compact high-field tokamak

The corporate answer to ITER's size: high-temperature superconductor
magnets, much stronger field, much smaller machine.

| Parameter | Value |
|---|---|
| Major / minor radius | R = 1.85 m, a = 0.57 m → V ≈ 12 m³ |
| Toroidal field | B = 12.2 T (ReBCO) |
| Density | n = 3.1 × 10²⁰ m⁻³ |
| Temperature | T = 9 keV |
| Confinement time | τ_E ≈ 0.8 s |
| Auxiliary heating | P_aux = 25 MW |
| Design point | P_fus ≈ 140 MW, Q ≈ 5.6 (140 MW / 25 MW at the design point; Q > 2 is SPARC's stated mission floor) |
| Triple product | 3.1e20 × 9 × 0.8 = 2.2 × 10²¹ (0.74× Lawson) |
| Plasma frequency f_pe | ≈ 158 GHz |
| Electron cyclotron f_ce | ≈ 342 GHz |

## Baseline 3 — NIF-class inertial confinement shot

The opposite trade: no magnetic confinement at all. A 2 mm D–T capsule
is crushed by 192 laser beams (2.05 MJ) so fast its own inertia holds
it together for ~100–200 ps. Ignition first achieved 5 Dec 2022:
3.15 MJ out for 2.05 MJ in (Q = 1.5).

| Parameter | Value (hot spot) |
|---|---|
| Density | n ≈ 1.0 × 10³¹ m⁻³ (~40 g/cm³ hot spot) |
| Temperature | T = 10 keV (shot read ~11 keV) |
| Confinement time | τ ≈ 100 ps (inertial disassembly) |
| Volume | hot-spot radius ~25 µm → V ≈ 6.5 × 10⁻¹⁴ m³ |
| Auxiliary heating | none during burn (energy pre-loaded) |
| Triple product | 1e31 × 10 × 1e-10 = 1.0 × 10²² (3.3× Lawson) |
| Plasma frequency f_pe | ≈ 2.8 × 10¹⁶ Hz |

Note: the NIF baseline case models the hot spot only. NIF's full yield
includes a burn wave propagating into the dense cold shell; that
propagation is not modelled (see REPORT.md limits).

## Sources

- NovaSolver, "Nuclear Fusion Tokamak Q-Factor Simulator" — ITER
  design point, Lawson formulas, IPB98 scaling.
  https://novasolver.jp/en/tools/nuclear-fusion-tokamak-q-factor.html
- Stanford PH241, Schouten, "The Lawson Criterion" — derivation.
  http://large.stanford.edu/courses/2024/ph241/schouten1/
- Lapla, "Tokamak Fusion Reactor" (ITER proportions) — f_ce 148 GHz
  on axis, ion cyclotron ~40 MHz at 5.3 T, heating systems.
  https://world.lapla.si/embed/en/tokamak/
- CASRAI, "Inertial Confinement: Physics, Drivers & Fusion" — ICF
  Lawson form, disassembly time, densities.
  https://casrai.org/guides/inertial-confinement
- TechNanoAI, "Inertial Confinement Fusion" — NIF Dec 2022 shot
  numbers, hot-spot parameters.
  https://www.technanoai.com/guides/how-inertial-confinement-fusion-works/
