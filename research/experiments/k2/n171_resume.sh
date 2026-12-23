#!/bin/bash
# N171 resume of _G0007_devcm171r after the 2026-12-23 ~02:10 container restart (MAXIT 303 = 400 minus 97 accepted). Original chain: J0 + at GAP 0.007 from N161rp, pin 0.11223692, DTARGET -5.63. On a void, one scored restart from the voided endpoint.
cd /home/user/Universe24/research/experiments || exit 1
PY=../../.venv/bin/python; OUT=../runs/E26_tnodes; LOG=$OUT/n171_chain.log; C0=0.11223692
chk() { $PY - "$1" <<'P'
import json, sys, e32_n8_family as N8
s=sys.argv[1]; c0=0.11223692
r=json.load(open(N8.OUT/f'n36_0+{s}.json')); d=json.load(open(N8.OUT/f'n8_n36_0+{s}_14.json'))
print(r['status'].replace(' ','_'), max((abs(h['c']-c0) for h in d['hist'] if h['accepted']), default=0.0), r['dev_final'], d.get('start',{}).get('norm_rt'))
P
}
run() { echo "$(date -u +%T) N171 start $2 from=$1" >> $LOG
  N56_GAP=0.007 N36_OBJ=devc N36_DTARGET=-5.63 N36_C0=$C0 N36_START=$1 N36_SUFFIX=$2 N36_MAXIT=$M OPENBLAS_NUM_THREADS=1 CKPT_RESUME=1 $PY k2/ckpt_run.py 0 + >> $OUT/n36_0+$2.log 2>&1
  read st dc dv r0 < <(chk $2); echo "$(date -u +%T) N171 end $2 status=$st maxdc=$dc dev=$dv r0=$r0" >> $LOG
  if [ -z "$dc" ]; then echo "$(date -u +%T) N171 ERROR empty maxdc for $2; abort" >> $LOG; exit 1; fi; }
M=303
run n8_n36_0+_G0007_devcm171_14.json _G0007_devcm171r
M=400
S=_G0007_devcm171; [ -f $OUT/n36_0+_G0007_devcm171r.json ] && S=_G0007_devcm171r
PG=$(cd $OUT && OPENBLAS_NUM_THREADS=1 ../../../.venv/bin/python ../../experiments/k2/lab3_frozen.py n8_n36_0+${S}_14.json 0 0.007 2>&1 | grep "^0.0002 n" | awk '{print $5}')
echo "$(date -u +%T) N171 scored endpoint $S pg=$PG" >> $LOG
if [ -z "$PG" ]; then echo "$(date -u +%T) N171 ERROR no pg; abort" >> $LOG; exit 1; fi
if python3 -c "import sys; sys.exit(0 if 1e-6 <= $PG <= 1e-4 else 1)"; then run n8_n36_0+${S}_14.json ${S}p; fi
echo "$(date -u +%T) N171 DONE" >> $LOG
