"""The shield daemon — the deliverable program.

A continuous main loop that generates the shield waveform at the CPU,
propagates it through the chain (CPU oscillation -> electromagnetic
field -> ground wire -> Earth-ionosphere cavity), and holds it against
a target baseline for as long as the daemon runs. It is not a one-shot
script: it runs until stopped (Ctrl-C / SIGTERM), printing periodic
status — target coherence, delivered field, step count.

    python3 src/shield_daemon.py --target iter --mode 1 --drive 4
    python3 src/shield_daemon.py --target sparc --mode 1 --drive 8 --steps 1056

--steps N bounds the loop (smoke tests, batch runs); with no --steps
the daemon runs until signalled, which is its normal mode.
"""

import argparse
import os
import signal
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import field_physics as fp
from baselines import BASELINES
from engine import Simulation

_running = True


def _stop(signum, frame):
    global _running
    _running = False


def main():
    parser = argparse.ArgumentParser(description="Schumann-resonance fusion shield daemon")
    parser.add_argument("--target", choices=sorted(BASELINES), default="iter",
                        help="baseline plasma the shield is held against")
    parser.add_argument("--mode", type=int, choices=(1, 2, 3, 4, 5), default=1,
                        help="Schumann mode the shield is driven on")
    parser.add_argument("--drive", type=float, default=4.0,
                        help="CPU drive amplitude (delivered = drive x PHI^9, "
                             "the amplification ladder)")
    parser.add_argument("--steps", type=int, default=0,
                        help="stop after N steps (0 = run until signalled)")
    parser.add_argument("--status-every", type=int, default=528,
                        help="print status every N steps (default: one field-clock second, 528)")
    args = parser.parse_args()
    if args.status_every < 1:
        parser.error("--status-every must be >= 1")
    if args.steps < 0:
        parser.error("--steps must be >= 0")

    signal.signal(signal.SIGINT, _stop)
    signal.signal(signal.SIGTERM, _stop)

    baseline = BASELINES[args.target]
    sim = Simulation(baseline, mode_n=args.mode, drive_amplitude=args.drive)
    mode = fp.mode_by_n(args.mode)

    print("shield daemon starting")
    print(f"  target        : {baseline.name}")
    print(f"  propagation   : CPU oscillation -> EM field -> ground wire -> "
          f"Earth-ionosphere cavity (ladder factor PHI^9 = {fp.chain_efficiency():.4f})")
    print(f"  shield        : Schumann mode {args.mode} ({mode['freq_hz']} Hz), "
          f"CPU drive {args.drive}, delivered amplitude "
          f"{fp.delivered_amplitude(args.drive) * mode['rel_amp']:.4f}")
    print(f"  inherence     : shield {sim.i_shield:.4f} vs plasma "
          f"{sim.i_plasma:.3e} (ratio {sim.ratio:.6f})")
    print(f"  target C0     : {baseline.c0:.3f} (threshold {fp.COHERENCE_THRESHOLD}, "
          f"husk band < {fp.HUSK_THRESHOLD})")
    print("  running — Ctrl-C to stop", flush=True)

    state = None
    while _running and (args.steps == 0 or sim.step_index < args.steps):
        state = sim.step()
        if sim.step_index % args.status_every == 0:
            print(f"  step {sim.step_index:>7}  t={state['t_s']:.4g} s  "
                  f"delivered field {state['shield_field']:.4f}  "
                  f"target coherence {state['coherence']:.4f}  "
                  f"T {state['t_kev']:.3f} keV  "
                  f"P_out {state['p_out_w'] / 1e6:.4g} MW", flush=True)

    if state is not None:
        print(f"shield daemon stopped cleanly at step {sim.step_index}: "
              f"target coherence {state['coherence']:.4f}, "
              f"delivered field {state['shield_field']:.4f}")
    else:
        print("shield daemon stopped before the first step")
    return 0


if __name__ == "__main__":
    sys.exit(main())
