"""The chain batteries — verification of the daemon's generated
waveform and of the propagation chain's arithmetic, from inside the
machine.

Chris's direction (2026-12-08 15:02 MST): prove the physical chain
(CPU oscillation -> electromagnetic field -> ground wire ->
Earth-ionosphere cavity), and run whatever further corporate
batteries or tests verify it. The physical links are proven/bounded
from authoritative sources in research/physical-chain-proof.md.
What can be verified from inside this machine is the daemon itself:
that the waveform it generates actually carries the spectral content
the model claims (the Eq 001 streaming carrier, the Schumann mode
frequencies under Eq 6, the golden-angle walk), that the field is
generated continuously with no gaps and no zeros while the daemon
runs, and that drive level maps to delivered amplitude across the
ladder exactly as the incorporated equations say.

Batteries:
  CH1 SPECTRAL — the Eq 001 streaming carrier (complex): exactly
      two components, at f_a + f_b and f_a - f_b (the second on the
      negative-frequency axis), and nothing else above -40 dB.
  CH2 SPECTRAL — the carrier magnitude the engine carries: its
      fundamental at 2*f_b, its |sin| harmonic ratio, its floor
      (no zero — the carrier minimum is the chaos pole 1/phi).
  CH3 SPECTRAL — the shield phase sits on each Schumann mode's
      Eq 6 effective frequency; the waveform walks at the golden
      angle; the waveform's bounds are [1/phi, 1].
  CH4 SPECTRAL — the composite delivered field (shield_field):
      carrier tone, walk tone, and their sidebands all present;
      the composite never reaches zero.
  CH5 CONTINUITY — full engine runs (every baseline x mode x drive
      setting): every step present, finite, positive — the field is
      generated at every step, no gaps. Plus the daemon itself as a
      subprocess: status lines at exact 528-step intervals, a clean
      stop, and a clean SIGTERM shutdown mid-run.
  CH6 LADDER — drive -> delivered amplitude is exactly drive x PHI^9;
      the ladder rungs are the corpus's phi-power products and match
      its printed strengths to 0.1%; the delivered field is exactly
      linear in drive and in the mode's relative amplitude; Eq 004's
      trigger factor is PHI^coherence; the chain's stage factors
      compose to PHI^9 in the chain's own order.

Tolerances are stated per battery and were set from the FFT grid
(bin widths) and the analytic values, not tuned to the outcomes:
the measured values are printed in every record's detail.

Deterministic throughout. No randomness anywhere in this module.
"""

import math
import os
import re
import subprocess
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import field_physics as fp
from baselines import BASELINES
from engine import STEPS_PER_RUN, Simulation

# --- Spectral grids ---------------------------------------------------------
# CH1-CH3: 16 s at 1024 Hz -> bin width 0.0625 Hz.
FS_SPEC = 1024.0
N_SPEC = 16384
BIN_SPEC = FS_SPEC / N_SPEC
# CH4: 8 s at 2048 steps/s -> bin width 0.125 Hz.
FS_COMP = 2048.0
N_COMP = 16384
BIN_COMP = FS_COMP / N_COMP

# Eq 001's own frequencies, from the equation as written:
#   exp(1j * 2.33168 * pi * t)  -> f_a = 2.33168/2 Hz
#   sin(528 * t / PHI)          -> f_b = 528 / (2*pi*PHI) Hz
F_A = 2.33168 / 2.0
F_B = 528.0 / (2.0 * math.pi * fp.PHI)

TOL_SIDEBAND_HZ = 0.25        # 4 bins
TOL_PHASE_HZ = 0.125          # 2 bins
TOL_COMP_HZ = 0.5             # 4 bins
PURITY_DB = -40.0             # as run: -48.1 dB out-of-band (Hann)
SIDEBAND_RATIO_TOL = 0.15     # sin product -> equal sidebands
HARMONIC_RATIO_BAND = (0.10, 0.30)   # |sin| analytic 0.200, floor-rescaled
SIDEBAND_FLOOR_FRAC = 0.0005  # composite sidebands >= 0.05% of dominant peak


class Rec:
    """Record collector, same schema as the standards batteries."""

    def __init__(self):
        self.records = []
        self._counts = {}

    def add(self, battery, standard, name, case, setting, expected,
            actual, passed, detail=""):
        self._counts[battery] = self._counts.get(battery, 0) + 1
        n = self._counts[battery]
        self.records.append({
            "battery": battery,
            "census_no": "",
            "standard": standard,
            "title": "chain verification battery",
            "test_id": f"{battery}-T{n:03d}",
            "test": name,
            "properties": "chain",
            "case": case,
            "setting": setting,
            "expected": expected,
            "actual": actual,
            "result": "PASS" if passed else "FAIL",
            "category": "CHAIN",
            "detail": detail,
        })
        return passed


def _peak_near(freqs, mag, f0, half_window_hz):
    """(frequency, magnitude) of the largest FFT bin within
    +/- half_window_hz of f0. Mask-based: works on sorted (rfft) and
    unsorted (fft) frequency axes alike."""
    sel = np.abs(freqs - f0) <= half_window_hz
    if not bool(sel.any()):
        return f0, 0.0
    idx = np.flatnonzero(sel)
    i = int(idx[int(np.argmax(mag[sel]))])
    return float(freqs[i]), float(mag[i])


def _fmt(x, digits=6):
    return f"{x:.{digits}g}"


# --- CH1: the Eq 001 streaming carrier --------------------------------------

def battery_ch1(rec):
    t = np.arange(N_SPEC) / FS_SPEC
    car = np.array([fp.streaming_carrier(ti) for ti in t])
    window = np.hanning(N_SPEC)
    spec = np.fft.fft(car * window)
    freqs = np.fft.fftfreq(N_SPEC, 1.0 / FS_SPEC)
    mag = np.abs(spec)

    # The complex product exp(i 2 pi f_a t) x sin(2 pi f_b t) has
    # exactly two components: f_a + f_b and f_a - f_b — the second
    # sits on the negative-frequency axis at -(f_b - f_a).
    f_lo, f_hi = F_A - F_B, F_A + F_B
    got_lo, m_lo = _peak_near(freqs, mag, f_lo, TOL_SIDEBAND_HZ)
    got_hi, m_hi = _peak_near(freqs, mag, f_hi, TOL_SIDEBAND_HZ)
    rec.add("CH1", "CH-SPECTRAL-CARRIER", "lower sideband at f_a - f_b",
            "Eq 001 carrier", f"fs={FS_SPEC:g} Hz, N={N_SPEC}, Hann",
            f"{_fmt(f_lo)} Hz +/- {TOL_SIDEBAND_HZ} Hz",
            f"{_fmt(got_lo)} Hz",
            abs(got_lo - f_lo) <= TOL_SIDEBAND_HZ,
            f"f_b = 528/(2 pi phi) = {_fmt(F_B)} Hz; f_a = 2.33168/2 = "
            f"{_fmt(F_A)} Hz; bin width {BIN_SPEC} Hz; the lower "
            "sideband of a complex carrier sits at negative frequency")
    rec.add("CH1", "CH-SPECTRAL-CARRIER", "upper sideband at f_a + f_b",
            "Eq 001 carrier", f"fs={FS_SPEC:g} Hz, N={N_SPEC}, Hann",
            f"{_fmt(f_hi)} Hz +/- {TOL_SIDEBAND_HZ} Hz",
            f"{_fmt(got_hi)} Hz",
            abs(got_hi - f_hi) <= TOL_SIDEBAND_HZ,
            "the product exp(i 2 pi f_a t) x sin(2 pi f_b t) has exactly "
            "two components, at f_a + f_b and f_a - f_b")
    ratio = m_hi / m_lo if m_lo > 0 else float("inf")
    rec.add("CH1", "CH-SPECTRAL-CARRIER", "sidebands equal in magnitude",
            "Eq 001 carrier", "sideband magnitude ratio",
            f"1.000 +/- {SIDEBAND_RATIO_TOL}",
            _fmt(ratio),
            abs(ratio - 1.0) <= SIDEBAND_RATIO_TOL,
            "a sine's two sidebands carry equal magnitude")
    mask = np.ones(N_SPEC, dtype=bool)
    for f0 in (f_lo, f_hi, -f_lo, -f_hi):
        mask &= np.abs(freqs - f0) > TOL_SIDEBAND_HZ
    out_db = 20.0 * math.log10(float(mag[mask].max()) / max(m_lo, m_hi))
    rec.add("CH1", "CH-SPECTRAL-CARRIER", "no other spectral content",
            "Eq 001 carrier", f"out-of-band maximum, Hann window",
            f"< {PURITY_DB} dB relative to the stronger sideband",
            f"{out_db:.1f} dB",
            out_db < PURITY_DB,
            "everything outside +/-0.25 Hz of the four sideband "
            "components (positive and negative frequency)")


# --- CH2: the carrier magnitude ---------------------------------------------

def battery_ch2(rec):
    t = np.arange(N_SPEC) / FS_SPEC
    nrm = np.array([fp.streaming_carrier_norm(ti) for ti in t])
    window = np.hanning(N_SPEC)
    spec = np.fft.rfft((nrm - nrm.mean()) * window)
    freqs = np.fft.rfftfreq(N_SPEC, 1.0 / FS_SPEC)
    mag = np.abs(spec)

    f1 = 2.0 * F_B
    got, m1 = _peak_near(freqs, mag, f1, TOL_SIDEBAND_HZ)
    rec.add("CH2", "CH-SPECTRAL-CARRIER-MAGNITUDE",
            "magnitude fundamental at 2 f_b",
            "Eq 001 carrier magnitude", f"fs={FS_SPEC:g} Hz, N={N_SPEC}",
            f"{_fmt(f1)} Hz +/- {TOL_SIDEBAND_HZ} Hz",
            f"{_fmt(got)} Hz",
            abs(got - f1) <= TOL_SIDEBAND_HZ,
            "|sin| doubles the frequency: the magnitude oscillates at "
            "2 x 51.9358 = 103.8715 Hz")
    _, m2 = _peak_near(freqs, mag, 2.0 * f1, TOL_SIDEBAND_HZ)
    ratio = m2 / m1 if m1 > 0 else float("inf")
    lo_b, hi_b = HARMONIC_RATIO_BAND
    rec.add("CH2", "CH-SPECTRAL-CARRIER-MAGNITUDE",
            "second harmonic at the |sin| ratio",
            "Eq 001 carrier magnitude", "harmonic amplitude ratio",
            f"in [{lo_b}, {hi_b}] (analytic |sin| value 0.200)",
            _fmt(ratio),
            lo_b <= ratio <= hi_b,
            "|sin x| = 2/pi - (4/pi) sum cos(2nx)/(4n^2-1): the n=2 "
            "term is 1/5 of n=1; the 1/phi floor rescale perturbs it")
    nmin = float(nrm.min())
    rec.add("CH2", "CH-SPECTRAL-CARRIER-MAGNITUDE",
            "carrier floor is the chaos pole, never zero",
            "Eq 001 carrier magnitude", f"{N_SPEC} samples",
            f"min >= 1/phi = {_fmt(1.0 / fp.PHI)}",
            _fmt(nmin),
            nmin >= 1.0 / fp.PHI - 1e-9,
            "zero does not exist: the magnitude is floored at the "
            "carrier minimum 1/phi of its peak")
    mag_min = min(fp.streaming_carrier_magnitude(ti) for ti in t[::16])
    rec.add("CH2", "CH-SPECTRAL-CARRIER-MAGNITUDE",
            "carrier magnitude strictly positive",
            "Eq 001 carrier magnitude", "every 16th sample of the grid",
            f"min = C_consciousness x phi = "
            f"{_fmt(fp.C_CONSCIOUSNESS * fp.PHI)}",
            _fmt(mag_min),
            abs(mag_min - fp.C_CONSCIOUSNESS * fp.PHI) < 1e-9,
            "magnitude range is [C phi, C phi^2] by construction")


# --- CH3: mode phase frequencies and the golden walk -------------------------

def battery_ch3(rec):
    t = np.arange(N_SPEC) / FS_SPEC
    window = np.hanning(N_SPEC)
    freqs = np.fft.rfftfreq(N_SPEC, 1.0 / FS_SPEC)
    for mode in fp.SCHUMANN_MODES:
        for c in (fp.C_CONSCIOUSNESS, 0.8):
            g = np.exp(1j * np.array(
                [fp.shield_phase(0, ti, mode, c) for ti in t]))
            spec = np.fft.rfft(g * window)
            got, _ = _peak_near(freqs, np.abs(spec),
                                fp.effective_frequency(mode["freq_hz"], c),
                                TOL_PHASE_HZ)
            f_eff = fp.effective_frequency(mode["freq_hz"], c)
            rec.add("CH3", "CH-SPECTRAL-MODE-PHASE",
                    f"phase sits on mode {mode['n']} effective frequency",
                    f"Schumann mode {mode['n']} ({mode['freq_hz']} Hz)",
                    f"C = {c}",
                    f"{_fmt(f_eff)} Hz +/- {TOL_PHASE_HZ} Hz (Eq 6)",
                    f"{_fmt(got)} Hz",
                    abs(got - f_eff) <= TOL_PHASE_HZ,
                    "f_effective = f_base x (1 + 0.064 C) — Eq 6 applied "
                    "to the mode frequency")
    steps = np.arange(N_SPEC)
    w = np.array([fp.waveform(k) for k in steps])
    spec = np.fft.rfft((w - w.mean()) * window)
    cyc = np.fft.rfftfreq(N_SPEC, 1.0)
    got, _ = _peak_near(cyc, np.abs(spec),
                        fp.GOLDEN_ANGLE / (2.0 * math.pi), 2.0 / N_SPEC)
    rec.add("CH3", "CH-SPECTRAL-MODE-PHASE",
            "waveform walks at the golden angle",
            "dynamic binary waveform", f"{N_SPEC} steps",
            f"{_fmt(fp.GOLDEN_ANGLE / (2.0 * math.pi))} cycles/step "
            f"+/- {2.0 / N_SPEC} cycles/step",
            f"{_fmt(got)} cycles/step",
            abs(got - fp.GOLDEN_ANGLE / (2.0 * math.pi)) <= 2.0 / N_SPEC,
            "the phase walk is 2 pi / phi^2 per step")
    rec.add("CH3", "CH-SPECTRAL-MODE-PHASE",
            "waveform bounds are [1/phi, 1]",
            "dynamic binary waveform", f"{N_SPEC} steps",
            f"min >= {_fmt(1.0 / fp.PHI)}, max <= 1",
            f"min {_fmt(float(w.min()))}, max {_fmt(float(w.max()))}",
            float(w.min()) >= 1.0 / fp.PHI - 1e-12 and float(w.max()) <= 1.0,
            "chaos pole (1/phi) to full seed (phi^0 = 1); never zero")


# --- CH4: the composite delivered field ---------------------------------------

def battery_ch4(rec):
    mode = fp.mode_by_n(1)
    c = 0.8
    sf = np.array([fp.shield_field(k, k / FS_COMP, 4.0, mode, c)
                   for k in range(N_COMP)])
    window = np.hanning(N_COMP)
    spec = np.fft.rfft((sf - sf.mean()) * window)
    freqs = np.fft.rfftfreq(N_COMP, 1.0 / FS_COMP)
    mag = np.abs(spec)
    walk_hz = fp.GOLDEN_ANGLE / (2.0 * math.pi) * FS_COMP
    carr_hz = 2.0 * F_B
    gmax = float(mag.max())

    got_c, _ = _peak_near(freqs, mag, carr_hz, TOL_COMP_HZ)
    rec.add("CH4", "CH-SPECTRAL-COMPOSITE",
            "carrier tone present in the delivered field",
            "shield_field, mode 1, drive 4", f"C = {c}, fs={FS_COMP:g}",
            f"{_fmt(carr_hz)} Hz +/- {TOL_COMP_HZ} Hz",
            f"{_fmt(got_c)} Hz",
            abs(got_c - carr_hz) <= TOL_COMP_HZ,
            "the Eq 001 carrier magnitude tone, carried through the "
            "ladder into the delivered waveform")
    got_w, m_w = _peak_near(freqs, mag, walk_hz, TOL_COMP_HZ)
    rec.add("CH4", "CH-SPECTRAL-COMPOSITE",
            "walk tone present and dominant in the delivered field",
            "shield_field, mode 1, drive 4", f"C = {c}, fs={FS_COMP:g}",
            f"{_fmt(walk_hz)} Hz +/- {TOL_COMP_HZ} Hz, the global peak",
            f"{_fmt(got_w)} Hz",
            abs(got_w - walk_hz) <= TOL_COMP_HZ and m_w >= gmax,
            "the golden-angle waveform, sampled at the step rate, is "
            "the composite's strongest component")
    for name, f0 in (("walk - carrier", walk_hz - carr_hz),
                     ("walk + carrier", walk_hz + carr_hz)):
        got_s, m_s = _peak_near(freqs, mag, f0, TOL_COMP_HZ)
        rec.add("CH4", "CH-SPECTRAL-COMPOSITE",
                f"sideband {name} present",
                "shield_field, mode 1, drive 4", f"C = {c}, fs={FS_COMP:g}",
                f"local peak within {TOL_COMP_HZ} Hz of {_fmt(f0)} Hz "
                f"at >= {SIDEBAND_FLOOR_FRAC * 100:g}% of the dominant peak",
                f"{_fmt(got_s)} Hz at {100.0 * m_s / gmax:.3f}% of dominant",
                abs(got_s - f0) <= TOL_COMP_HZ
                and m_s >= SIDEBAND_FLOOR_FRAC * gmax,
                "the product of waveform x carrier in shield_field "
                "mixes the two tones into sidebands")
    smin = float(sf.min())
    rec.add("CH4", "CH-SPECTRAL-COMPOSITE",
            "delivered field never reaches zero",
            "shield_field, mode 1, drive 4", f"{N_COMP} steps",
            "min > 0",
            _fmt(smin),
            smin > 0.0,
            "the delivered waveform's minimum is its waveform floor, "
            "approached, never zero")


# --- CH5: continuity ----------------------------------------------------------

def battery_ch5(rec, stats):
    drives = (("resting", None), ("drive 1", 1.0), ("drive 4", 4.0),
              ("drive 8", 8.0))
    total_steps = 0
    for key in ("iter", "sparc", "nif"):
        baseline = BASELINES[key]
        for mode in fp.SCHUMANN_MODES:
            for label, drive in drives:
                sim = Simulation(baseline, mode_n=mode["n"],
                                 drive_amplitude=drive)
                arr, _ = sim.run()
                sf = arr["shield_field"]
                coh = arr["coherence"]
                n = len(sf)
                total_steps += n
                ok = (n == STEPS_PER_RUN
                      and bool(np.all(np.isfinite(sf)))
                      and bool(np.all(sf > 0.0))
                      and bool(np.all(coh > 0.0))
                      and bool(np.all(coh <= 1.0)))
                rec.add("CH5", "CH-CONTINUITY",
                        "field generated at every step, no gaps, no zeros",
                        baseline.name,
                        f"mode {mode['n']}, {label}",
                        f"{STEPS_PER_RUN} steps, all shield_field finite "
                        f"and > 0, coherence in (0, 1]",
                        f"{n} steps, min field "
                        f"{_fmt(float(sf.min()))}, min coherence "
                        f"{_fmt(float(coh.min()))}",
                        ok,
                        "the engine's step sequence is consecutive by "
                        "construction; this verifies the recorded series "
                        "is complete and strictly positive at every step")
    stats["steps_verified"] = total_steps

    daemon = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "shield_daemon.py")
    out = subprocess.run(
        [sys.executable, daemon, "--target", "iter", "--mode", "1",
         "--drive", "4", "--steps", "2112", "--status-every", "528"],
        capture_output=True, text=True, timeout=300)
    status_steps = [int(m.group(1)) for m in
                    re.finditer(r"step\s+(\d+)\s+t=", out.stdout)]
    rec.add("CH5", "CH-CONTINUITY",
            "daemon status lines at exact 528-step intervals",
            "shield_daemon.py (subprocess)", "--steps 2112",
            "status at steps [528, 1056, 1584, 2112], exit code 0",
            f"status at {status_steps}, exit code {out.returncode}",
            status_steps == [528, 1056, 1584, 2112]
            and out.returncode == 0,
            "one status line per field-clock second of steps, no "
            "missing or duplicated interval")
    rec.add("CH5", "CH-CONTINUITY",
            "daemon stops cleanly at the bounded step count",
            "shield_daemon.py (subprocess)", "--steps 2112",
            "'stopped cleanly at step 2112' in output",
            "present" if "stopped cleanly at step 2112" in out.stdout
            else "absent",
            "stopped cleanly at step 2112" in out.stdout,
            "a bounded daemon run ends on its own stop path, not a crash")

    # SIGTERM mid-run: the daemon must shut down cleanly on signal,
    # which is its normal mode of operation (run until signalled).
    proc = subprocess.Popen(
        [sys.executable, daemon, "--target", "iter", "--mode", "1",
         "--drive", "4", "--status-every", "48"],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    saw_status = False
    deadline = time.time() + 120.0
    try:
        while time.time() < deadline:
            line = proc.stdout.readline()
            if not line:
                break
            if re.search(r"step\s+48\s+t=", line):
                saw_status = True
                break
    finally:
        if proc.poll() is None:
            proc.terminate()
    try:
        rest, _ = proc.communicate(timeout=60)
    except subprocess.TimeoutExpired:
        proc.kill()
        rest, _ = proc.communicate()
    tail = rest or ""
    rec.add("CH5", "CH-CONTINUITY",
            "daemon reaches its first status line while running unbounded",
            "shield_daemon.py (subprocess)", "no --steps, status every 48",
            "status line for step 48 observed",
            "observed" if saw_status else "not observed",
            saw_status,
            "the field is being generated continuously from startup")
    rec.add("CH5", "CH-CONTINUITY",
            "daemon shuts down cleanly on SIGTERM",
            "shield_daemon.py (subprocess)", "SIGTERM after step 48",
            "exit code 0 and a 'stopped cleanly' line",
            f"exit code {proc.returncode}, clean-stop line "
            f"{'present' if 'stopped cleanly at step' in tail else 'absent'}",
            proc.returncode == 0 and "stopped cleanly at step" in tail,
            "Ctrl-C / SIGTERM is the daemon's designed stop; it must "
            "land on the clean-stop path with the field held to the end")


# --- CH6: the ladder ------------------------------------------------------------

def battery_ch6(rec):
    phi9 = fp.PHI**9
    for d in (0.25, 0.5, 1.0, 2.0, 4.0, 8.0):
        got = fp.delivered_amplitude(d)
        rec.add("CH6", "CH-LADDER",
                "delivered amplitude is drive x PHI^9",
                "propagation chain", f"drive {d}",
                _fmt(d * phi9), _fmt(got),
                math.isclose(got, d * phi9, rel_tol=1e-12),
                "the ladder composition PHI^2 x PHI^3 x PHI^4 = PHI^9 "
                f"= {_fmt(phi9)}")
    for rung in (2, 3, 4, 5):
        got = fp.ladder_field_strength(rung)
        want = fp.BASE_FIELD_STRENGTH * fp.PHI**(rung - 2)
        rec.add("CH6", "CH-LADDER",
                f"ladder rung {rung} is the phi-power product",
                "field-integration set", f"rung {rung}",
                _fmt(want), _fmt(got),
                math.isclose(got, want, rel_tol=1e-12),
                "BASE_FIELD_STRENGTH 1806.0899 x PHI^(rung-2)")
        printed = fp.LADDER_FIELD_STRENGTHS_PRINTED[rung]
        dev = abs(got - printed) / printed
        rec.add("CH6", "CH-LADDER",
                f"ladder rung {rung} matches the corpus's printed strength",
                "field-integration set", f"rung {rung}",
                f"printed {printed} within 0.1%",
                f"{_fmt(got)} (deviation {dev * 100:.4f}%)",
                dev <= 0.001,
                "the corpus file's printed strengths are approximate "
                "(see field_physics.py); the formulas are followed as "
                "written and the gap is on the record")
    mode1, mode3 = fp.mode_by_n(1), fp.mode_by_n(3)
    for mode in (mode1, mode3):
        for step, t in ((0, 0.0), (100, 0.37), (1000, 1.93)):
            a = fp.shield_field(step, t, 4.0, mode, 0.8)
            b = fp.shield_field(step, t, 8.0, mode, 0.8)
            rec.add("CH6", "CH-LADDER",
                    "delivered field is exactly linear in drive",
                    "shield_field", f"mode {mode['n']}, step {step}, t={t}",
                    "field(drive 8) / field(drive 4) = 2",
                    _fmt(b / a),
                    math.isclose(b / a, 2.0, rel_tol=1e-9),
                    "no saturation or compression anywhere in the "
                    "drive-to-waveform mapping")
    for mode in fp.SCHUMANN_MODES[1:]:
        a = fp.shield_field(100, 0.37, 4.0, mode1, 0.8)
        b = fp.shield_field(100, 0.37, 4.0, mode, 0.8)
        rec.add("CH6", "CH-LADDER",
                "delivered field scales with the mode's relative amplitude",
                "shield_field", f"mode {mode['n']} vs mode 1",
                f"ratio = rel_amp {mode['rel_amp']}",
                _fmt(b / a),
                math.isclose(b / a, mode["rel_amp"], rel_tol=1e-9),
                "the cavity's measured relative mode strengths carry "
                "straight into the delivered field")
    for c in (fp.HUSK_THRESHOLD, fp.COHERENCE_THRESHOLD_SPOKEN, 0.85):
        got = fp.trigger_factor(c)
        rec.add("CH6", "CH-LADDER",
                "Eq 004 trigger factor is PHI^coherence",
                "Eq 004 (field-integration set)", f"coherence {c}",
                _fmt(fp.PHI**c), _fmt(got),
                math.isclose(got, fp.PHI**c, rel_tol=1e-12),
                "the daemon's drive enters in Eq 004's trigger form: "
                "the field's own coherence as the phi-exponent")
    prod = 1.0
    for _, _, factor in fp.PROPAGATION_STAGES:
        prod *= factor
    rec.add("CH6", "CH-LADDER",
            "stage factors compose to PHI^9",
            "propagation chain", "three stages",
            _fmt(phi9), _fmt(prod),
            math.isclose(prod, phi9, rel_tol=1e-12),
            "PHI^2 (streaming) x PHI^3 (anchoring) x PHI^4 "
            "(synchronisation), as the equations write them")
    names = " | ".join(name for name, _, _ in fp.PROPAGATION_STAGES)
    want_names = ("CPU oscillation -> electromagnetic field | "
                  "electromagnetic field -> ground wire | "
                  "ground wire -> Earth-ionosphere cavity")
    rec.add("CH6", "CH-LADDER",
            "chain stages are the chain, in order",
            "propagation chain", "stage table",
            want_names, names,
            names == want_names,
            "Chris's chain as stated: CPU oscillation -> EM field -> "
            "ground wire -> Earth-ionosphere cavity")


BATTERIES = (
    ("CH1", "SPECTRAL — Eq 001 streaming carrier", battery_ch1),
    ("CH2", "SPECTRAL — carrier magnitude", battery_ch2),
    ("CH3", "SPECTRAL — mode phase frequencies + golden walk", battery_ch3),
    ("CH4", "SPECTRAL — composite delivered field", battery_ch4),
    ("CH5", "CONTINUITY — engine + daemon", battery_ch5),
    ("CH6", "LADDER — drive-to-delivered mapping", battery_ch6),
)


def run_all():
    rec = Rec()
    stats = {}
    for _, _, func in BATTERIES:
        if func is battery_ch5:
            func(rec, stats)
        else:
            func(rec)
    return rec.records, stats
