#!/bin/bash
# N165 ladder (N128 design, checkpointing wrapper): sequential e57 stages at GAP 0.02, pin 0.11176961.
cd /home/user/Universe24/research/experiments || exit 1
PY=../../.venv/bin/python
OUT=../runs/E26_tnodes
LOG=$OUT/n165_ladder.log
C0=0.11176961
start=n8_n36_1+_G0025_devcm163t310_14.json
prevmag=3.0777
voids=0
check() {  # $1 suffix -> prints "status maxdc"
  $PY - "$1" <<'EOF'
import json, sys, e32_n8_family as N8
s = sys.argv[1]; c0 = 0.11176961
r = json.load(open(N8.OUT / f'n36_1+{s}.json'))
d = json.load(open(N8.OUT / f'n8_n36_1+{s}_14.json'))
m = max(abs(h['c'] - c0) for h in d['hist'] if h['accepted'])
print(r['status'].replace(' ', '_'), m, r['dev_final'])
EOF
}
stage() {  # $1 suffix, $2 target (negative), $3 start file
  echo "$(date -u +%T) N165 STAGE start suffix=$1 target=$2 from=$3" >> $LOG
  N56_GAP=0.02 N36_OBJ=devc N36_DTARGET=$2 N36_C0=$C0 N36_START=$3 N36_SUFFIX=$1 N36_MAXIT=400 OPENBLAS_NUM_THREADS=1 \
    CKPT_RESUME=1 $PY k2/ckpt_run.py 1 + > $OUT/n36_1+$1.log 2>&1
  read st dc dv < <(check $1)
  echo "$(date -u +%T) N165 STAGE end suffix=$1 status=$st maxdc=$dc dev=$dv" >> $LOG
}
for t in 320 330 340 350 360 370 380 390 400 410 420; do
  tgt=$(python3 -c "print(-$t/100)")
  suf=_G002_devcm165t$t
  stage $suf $tgt $start
  if python3 -c "import sys; sys.exit(0 if $dc > 1e-3 else 1)"; then
    voids=$((voids+1))
    if [ $voids -ge 2 ]; then echo "$(date -u +%T) N165 LADDER DONE second void at $suf; upper bound = -$prevmag" >> $LOG; exit 0; fi
    htgt=$(python3 -c "print(-round($prevmag+0.05,4))"); hsuf=${suf}h
    stage $hsuf $htgt $start
    if python3 -c "import sys; sys.exit(0 if $dc > 1e-3 else 1)"; then echo "$(date -u +%T) N165 LADDER DONE second void at $hsuf; upper bound = -$prevmag" >> $LOG; exit 0; fi
    if [ "$st" != "bar_met" ]; then echo "$(date -u +%T) N165 LADDER DONE scored=$hsuf status=$st" >> $LOG; exit 0; fi
    start=n8_n36_1+${hsuf}_14.json; prevmag=$(python3 -c "print(round($prevmag+0.05,4))")
    suf=${suf}b
    stage $suf $tgt $start
    if python3 -c "import sys; sys.exit(0 if $dc > 1e-3 else 1)"; then echo "$(date -u +%T) N165 LADDER DONE second void at $suf; upper bound = -$prevmag" >> $LOG; exit 0; fi
  fi
  if [ "$st" != "bar_met" ]; then echo "$(date -u +%T) N165 LADDER DONE scored=$suf status=$st" >> $LOG; exit 0; fi
  start=n8_n36_1+${suf}_14.json; prevmag=$(python3 -c "print($t/100)")
done
echo "$(date -u +%T) N165 LADDER DONE unbounded within ladder (last $suf reached -4.20)" >> $LOG
