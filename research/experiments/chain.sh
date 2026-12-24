# one chain, at most 11 processes; one summary line per job in research/runs/chain.log
cd "$(dirname "$0")/../.."
export OPENBLAS_NUM_THREADS=1 PYTHONPATH="research/experiments;."
PY=/c/Research/Universe24/.venv/Scripts/python.exe
LOG=research/runs/chain.log
say() { echo "$(date +%H:%M) $*" >> $LOG; }
run() { local c=$1; shift; timeout $c $PY "$@" 2>&1 | grep -v '^updates=' | tail -1 >> $LOG; local rc=${PIPESTATUS[0]}; [ $rc -eq 0 ] || say "FAILED rc=$rc: $*"; }
say start
for i in 0 1 2; do run 3900 research/experiments/open14.py $i & done
run 900 research/experiments/bound.py 3 1 8;  say N3 done
run 1800 research/experiments/bound.py 4 1 8; say N4 done
for p in 0.2 0.5; do SHEAR_L=96 SHEAR_T=8000 run 3600 research/experiments/shear.py $p 0 & done
SHEAR_L=48 SHEAR_T=8000 run 600 research/experiments/shear.py 0.5 0 &
wait
say "chain end; python left: $(powershell -NoProfile -Command '(Get-Process python -ErrorAction SilentlyContinue | Measure-Object).Count')"
