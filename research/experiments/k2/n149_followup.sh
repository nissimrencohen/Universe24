#!/bin/bash
# N149 follow-up after the 23:43 resume: the void (max|c-c0| 2.08e-3) lies in the pre-restart segment, which the chain's
# segment-only chk cannot see. Waits for the resumed first run (pid $1) to end, then runs the registered scored restart 149r,
# lab3 and the mandatory polishing, exactly as the frozen chain's remaining steps.
cd /home/user/Universe24/research/experiments || exit 1
PY=../../.venv/bin/python; OUT=../runs/E26_tnodes; LOG=$OUT/n149_chain.log; C0=0.11223692
while kill -0 $1 2>/dev/null; do sleep 20; done
chk() { $PY - "$1" <<'P'
import json, sys, e32_n8_family as N8
s=sys.argv[1]; c0=0.11223692
r=json.load(open(N8.OUT/f'n36_0+{s}.json')); d=json.load(open(N8.OUT/f'n8_n36_0+{s}_14.json'))
print(r['status'].replace(' ','_'), max((abs(h['c']-c0) for h in d['hist'] if h['accepted']), default=0.0), r['dev_final'], d.get('start',{}).get('norm_rt'))
P
}
run() { echo "$(date -u +%T) N149 start $2 from=$1" >> $LOG
  N56_GAP=0.0125 N36_OBJ=devc N36_DTARGET=-3.1010 N36_C0=$C0 N36_START=$1 N36_SUFFIX=$2 N36_MAXIT=400 OPENBLAS_NUM_THREADS=1 CKPT_RESUME=1 $PY k2/ckpt_run.py 0 + >> $OUT/n36_0+$2.log 2>&1
  read st dc dv r0 < <(chk $2); echo "$(date -u +%T) N149 end $2 status=$st maxdc=$dc dev=$dv r0=$r0" >> $LOG
  if [ -z "$dc" ]; then echo "$(date -u +%T) N149 ERROR empty maxdc for $2; abort" >> $LOG; exit 1; fi; }
read st dc dv r0 < <(chk _G0125_devcm149)
echo "$(date -u +%T) N149 end _G0125_devcm149 status=$st maxdc(resumed segment)=$dc dev=$dv r0=$r0; all-segment maxdc 2.08e-3 -> void (hand check)" >> $LOG
run n8_n36_0+_G0125_devcm149_14.json _G0125_devcm149r
S=_G0125_devcm149r
PG=$(cd $OUT && OPENBLAS_NUM_THREADS=1 ../../../.venv/bin/python ../../experiments/k2/lab3_frozen.py n8_n36_0+${S}_14.json 0 0.0125 2>&1 | grep "^0.0002 n" | awk '{print $5}')
echo "$(date -u +%T) N149 scored endpoint $S pg=$PG" >> $LOG
if [ -z "$PG" ]; then echo "$(date -u +%T) N149 ERROR no pg; abort" >> $LOG; exit 1; fi
if python3 -c "import sys; sys.exit(0 if 1e-6 <= $PG <= 1e-4 else 1)"; then run n8_n36_0+${S}_14.json ${S}p; fi
echo "$(date -u +%T) N149 DONE" >> $LOG
