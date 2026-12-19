#!/bin/bash
# N158 chain: J0 + at GAP 0.0075 from N156rp, pin 0.11223692, DTARGET -5.2451. On a void, one scored restart from the voided endpoint.
cd /home/user/Universe24/research/experiments || exit 1
PY=../../.venv/bin/python; OUT=../runs/E26_tnodes; LOG=$OUT/n158_chain.log; C0=0.11223692
chk() { $PY - "$1" <<'P'
import json, sys, e32_n8_family as N8
s=sys.argv[1]; c0=0.11223692
r=json.load(open(N8.OUT/f'n36_0+{s}.json')); d=json.load(open(N8.OUT/f'n8_n36_0+{s}_14.json'))
print(r['status'].replace(' ','_'), max((abs(h['c']-c0) for h in d['hist'] if h['accepted']), default=0.0), r['dev_final'], d.get('start',{}).get('norm_rt'))
P
}
run() { echo "$(date -u +%T) N158 start $2 from=$1" >> $LOG
  N56_GAP=0.0075 N36_OBJ=devc N36_DTARGET=-5.2451 N36_C0=$C0 N36_START=$1 N36_SUFFIX=$2 N36_MAXIT=400 OPENBLAS_NUM_THREADS=1 CKPT_RESUME=1 $PY k2/ckpt_run.py 0 + >> $OUT/n36_0+$2.log 2>&1
  read st dc dv r0 < <(chk $2); echo "$(date -u +%T) N158 end $2 status=$st maxdc=$dc dev=$dv r0=$r0" >> $LOG
  if [ -z "$dc" ]; then echo "$(date -u +%T) N158 ERROR empty maxdc for $2; abort" >> $LOG; exit 1; fi; }
run n8_n36_0+_G01_devcm156rp_14.json _G00075_devcm158
if python3 -c "import sys; sys.exit(0 if $dc > 1e-3 else 1)"; then run n8_n36_0+_G00075_devcm158_14.json _G00075_devcm158r; fi
S=_G00075_devcm158; [ -f $OUT/n36_0+_G00075_devcm158r.json ] && S=_G00075_devcm158r
PG=$(cd $OUT && OPENBLAS_NUM_THREADS=1 ../../../.venv/bin/python ../../experiments/k2/lab3_frozen.py n8_n36_0+${S}_14.json 0 0.0075 2>&1 | grep "^0.0002 n" | awk '{print $5}')
echo "$(date -u +%T) N158 scored endpoint $S pg=$PG" >> $LOG
if [ -z "$PG" ]; then echo "$(date -u +%T) N158 ERROR no pg; abort" >> $LOG; exit 1; fi
if python3 -c "import sys; sys.exit(0 if 1e-6 <= $PG <= 1e-4 else 1)"; then run n8_n36_0+${S}_14.json ${S}p; fi
echo "$(date -u +%T) N158 DONE" >> $LOG
