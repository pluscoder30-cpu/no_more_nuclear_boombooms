# Research — Schumann Resonance Fundamentals

Design numbers (category 1): published measurements of the
Earth–ionosphere cavity. Sources at the bottom.

## The cavity

The Earth's surface and the ionosphere (~60–100 km up) form a spherical
electromagnetic waveguide. Lightning (~50 flashes/second worldwide)
excites standing waves in it. The mode frequencies are set by the
size of the Earth:

```
f_n = (c / 2πa) × √(n(n+1)),   a = 6.371×10⁶ m
```

The ideal lossless formula gives 10.6 Hz for n=1; the real cavity is
lossy (finite ionospheric conductivity), which lowers every peak by
roughly a fifth to the observed values.

## Observed modes

| Mode n | Frequency (Hz) | Relative amplitude | Q factor | Note |
|-------:|---------------:|-------------------:|---------:|------|
| 1 | 7.83  | 1.00 | ~4.7 (range 4–10) | fundamental, strongest, steadiest |
| 2 | 14.3  | 0.45 | ~5.1 | most variable through the day |
| 3 | 20.8  | 0.22 | ~5.4 | |
| 4 | 27.3  | 0.11 | ~5.6 | |
| 5 | 33.8  | 0.06 | ~5.8 | appears in great storms |

(Some references list 14.1 / 20.3 / 26.3 / 32.5 Hz; the Tomsk
observatory's long-run averages — 7.83 / 14.3 / 20.8 / 27.3 / 33.8 —
are used here.)

## Amplitude and Q

- Magnetic amplitude of the fundamental: ~1 pT peak-to-peak; electric
  ~1 mV/m. Tiny against Earth's static field (~10⁷× weaker) — the
  natural cavity signal is a whisper, which is why the shield in this
  project is a *driven* field at the cavity's own frequencies, with a
  tunable amplitude multiplier.
- Q factor = how sharply the cavity stores energy at the mode. Q₁
  varies ~4–10 with time of day; higher modes run slightly higher Q.
  Q enters the model through the resonance (Lorentzian) width used in
  the inherence calculation.
- Amplitude tracks global thunderstorm activity (diurnal cycle, three
  tropical centres). The cavity is never silent: there is always a
  resting waveform. (This is the physical anchor for the model's
  no-zero rule — shield "off" is the resting waveform.)

## Sources

- TXRX.technology, "Schumann Resonances" — mode formula, Q ranges,
  amplitudes. https://www.txrx.technology/natural/schumann/
- Schumann Resonance live tracker (Tomsk SOS data, typical averages
  after Nickolaenko & Hayakawa 2002; Williams 1992) — mode table,
  relative amplitudes, Q per mode.
  https://schumannresonancelive.com/en/
- Frontier Decoded, "Schumann Resonances // Decoded" — lossy-cavity
  correction, amplitude behaviour.
  https://frontierdecoded.com/schumann.html
