"""Static-form runner for the AEGIS STATIC|MOTION rerun (2026-12-10).

Runs the battery suite from this rerun folder's static-src/ copy —
the copy whose Simulation.step() is frozen at the design point
(AEGIS_STATIC semantics: the frozen step IS the static form; see the
header and step() docstring in static-src/engine.py). Every engine
consumer resolves to the copy: in-process imports come from
static-src/, the daemon subprocess is launched by the copied
batteries.py from its own directory (static-src/shield_daemon.py,
which imports the copied engine), and subprocess snippets insert
the copied src path (os.path.dirname(__file__) of the copy).
run_batteries.RESULTS is redirected (after import) into this rerun
folder's results/static/.
"""
import os
import sys

SRC = os.path.expanduser(
    "~/workspace/fusion-shield/static-motion-rerun-2026-12-10/static-src")
OUT = os.path.expanduser(
    "~/workspace/fusion-shield/static-motion-rerun-2026-12-10/results/static")

sys.path.insert(0, SRC)

import run_batteries

run_batteries.RESULTS = OUT

if __name__ == "__main__":
    sys.exit(run_batteries.main())
