#!/bin/bash
# N139 chain: J0 + at GAP 0.0225, pin 0.11223692, DTARGET -1.6848. On a void, one scored restart from the voided endpoint (same pin/DTARGET).
cd /home/user/Universe24/research/experiments || exit 1
PY=../../.venv/bin/python; OUT=../runs/E26_tnodes; LOG=$OUT/n139_chain.log; C0=0.11223692
chk() { $PY - "$1" <<'P'
import json, sys, e32_n8_family as N8
s=sys.argv[1]; c0=0.11223692
r=json.load(open(N8.OUT/f'n36_0+{s}.json')); d=json.load(open(N8.OUT/f'n8_n36_0+{s}_14.json'))
print(r['status'].replace(' ','_'), max(abs(h['c']-c0) for h in d['hist'] if h['accepted']), r['dev_final'])
P
}
run() { echo "$(date -u +%T) N139 start $2 from=$1" >> $LOG
  N56_GAP=0.0225 N36_OBJ=devc N36_DTARGET=-1.6848 N36_C0=$C0 N36_START=$1 N36_SUFFIX=$2 N36_MAXIT=400 OPENBLAS_NUM_THREADS=1 CKPT_RESUME=1 $PY k2/ckpt_run.py 0 + > $OUT/n36_0+$2.log 2>&1
  read st dc dv < <(chk $2); echo "$(date -u +%T) N139 end $2 status=$st maxdc=$dc dev=$dv" >> $LOG; }
run n8_n36_0+_G025_devcm132_14.json _G0225_devcm139
if python3 -c "import sys; sys.exit(0 if $dc > 1e-3 else 1)"; then run n8_n36_0+_G0225_devcm139_14.json _G0225_devcm139r; fi
echo "$(date -u +%T) N139 DONE" >> $LOG
