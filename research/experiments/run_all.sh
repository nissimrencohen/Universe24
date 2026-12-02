#!/usr/bin/env bash
# Reproduce every number in research/*.md. Run from the repository root with the venv active:
#   uv venv --python 3.11 .venv && . .venv/bin/activate && uv pip install . && bash research/experiments/run_all.sh
# Outputs land in research/runs/ (gitignored). Refuses to overwrite: delete research/runs first.
set -euo pipefail
R=research/runs/phase1
mkdir -p "$R"
python -m unittest discover -s universe24/tests -t . -v > "$R/unittest.log" 2>&1 && tail -3 "$R/unittest.log"
python -m universe24.system.checks --out "$R/system-smoke" > "$R/smoke.log"
python -m universe24 verify --run "$R/system-smoke/run" > "$R/smoke-verify.log"
if python -m universe24 verify --run "$R/system-smoke/run" --require-physics > "$R/require-physics.log" 2>&1; then
  echo "UNEXPECTED: physics acceptance passed"; exit 1; else echo "require-physics fails as designed"; fi
python -m universe24 status > "$R/status.json"
python -m universe24 prepare-model --size 7 --radius 1 --out "$R/input" > /dev/null
python -m universe24 prepare-model --size 7 --radius 1 --no-halo --out "$R/control-input" > /dev/null
python -m universe24 run --bundle "$R/input" --steps 24 --out "$R/output" > /dev/null
python -m universe24 run --bundle "$R/control-input" --steps 24 --out "$R/control-output" > /dev/null
python -m universe24 verify --run "$R/output" > /dev/null
python -m universe24 board --run "$R/output" --out "$R/board.html" > /dev/null
python -m universe24 board --run "$R/control-output" --out "$R/control-board.html" > /dev/null
for e in e01_headline e02_comparisons e03_causal_momentum_misc e04_redteam_size_recurrence; do
  python "research/experiments/$e.py"
done
