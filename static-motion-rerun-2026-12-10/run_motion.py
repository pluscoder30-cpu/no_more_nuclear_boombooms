"""Motion-form runner for the AEGIS STATIC|MOTION rerun (2026-12-10).

Runs the STANDING engine / battery suite exactly as it stands, with
run_batteries.RESULTS redirected (after import) into this rerun
folder's results/motion/. The standing results/ tree is never
written by this script.
"""
import os
import sys

SRC = os.path.expanduser("~/workspace/fusion-shield/src")
OUT = os.path.expanduser(
    "~/workspace/fusion-shield/static-motion-rerun-2026-12-10/results/motion")

sys.path.insert(0, SRC)

import run_batteries

run_batteries.RESULTS = OUT

if __name__ == "__main__":
    sys.exit(run_batteries.main())
