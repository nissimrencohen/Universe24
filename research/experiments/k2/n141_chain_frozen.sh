#!/bin/bash
# N141 chain: J0 + at GAP 0.0175 from N137r, pin 0.11223692, DTARGET -2.1878. On a void, one scored restart from the voided endpoint.
cd /home/user/Universe24/research/experiments || exit 1
PY=../../.venv/bin/python; OUT=../runs/E26_tnodes; LOG=$OUT/n141_chain.log; C0=0.11223692
chk() { $PY - "$1" <<'P'
import json, sys, e32_n8_family as N8
s=sys.argv[1]; c0=0.11223692
r=json.load(open(N8.OUT/f'n36_0+{s}.json')); d=json.load(open(N8.OUT/f'n8_n36_0+{s}_14.json'))
print(r['status'].replace(' ','_'), max(abs(h['c']-c0) for h in d['hist'] if h['accepted']), r['dev_final'], d.get('start',{}).get('norm_rt'))
P
}
run() { echo "$(date -u +%T) N141 start $2 from=$1" >> $LOG
  N56_GAP=0.0175 N36_OBJ=devc N36_DTARGET=-2.1878 N36_C0=$C0 N36_START=$1 N36_SUFFIX=$2 N36_MAXIT=400 OPENBLAS_NUM_THREADS=1 CKPT_RESUME=1 $PY k2/ckpt_run.py 0 + >> $OUT/n36_0+$2.log 2>&1
  read st dc dv r0 < <(chk $2); echo "$(date -u +%T) N141 end $2 status=$st maxdc=$dc dev=$dv r0=$r0" >> $LOG
  if [ -z "$dc" ]; then echo "$(date -u +%T) N141 ERROR empty maxdc for $2; abort" >> $LOG; exit 1; fi; }
run n8_n36_0+_G02_devcm137r_14.json _G0175_devcm141
if python3 -c "import sys; sys.exit(0 if $dc > 1e-3 else 1)"; then run n8_n36_0+_G0175_devcm141_14.json _G0175_devcm141r; fi
echo "$(date -u +%T) N141 DONE" >> $LOG
