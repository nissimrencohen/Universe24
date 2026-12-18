#!/bin/bash
# N132 chain: stage A (0.0275) then stage B (0.025), J0 +, pin 0.11223692. Void rerun once per stage (DTARGET 0.02 closer).
cd /home/user/Universe24/research/experiments || exit 1
PY=../../.venv/bin/python; OUT=../runs/E26_tnodes; LOG=$OUT/n132_chain.log; C0=0.11223692
chk() { $PY - "$1" <<'P'
import json, sys, e32_n8_family as N8
s=sys.argv[1]; c0=0.11223692
r=json.load(open(N8.OUT/f'n36_0+{s}.json')); d=json.load(open(N8.OUT/f'n8_n36_0+{s}_14.json'))
print(r['status'].replace(' ','_'), max(abs(h['c']-c0) for h in d['hist'] if h['accepted']), r['dev_final'])
P
}
run() { # gap dtarget start suffix
  echo "$(date -u +%T) N132 start $4 gap=$1 target=$2 from=$3" >> $LOG
  N56_GAP=$1 N36_OBJ=devc N36_DTARGET=$2 N36_C0=$C0 N36_START=$3 N36_SUFFIX=$4 N36_MAXIT=400 OPENBLAS_NUM_THREADS=1 $PY e57_floor_release.py 0 + > $OUT/n36_0+$4.log 2>&1
  read st dc dv < <(chk $4); echo "$(date -u +%T) N132 end $4 status=$st maxdc=$dc dev=$dv" >> $LOG
}
void() { python3 -c "import sys; sys.exit(0 if $dc > 1e-3 else 1)"; }
run 0.0275 -1.36 n8_n36_0+_G03_devcm124_14.json _G0275_devcm132a; A=_G0275_devcm132a
if void; then run 0.0275 -1.34 n8_n36_0+_G03_devcm124_14.json _G0275_devcm132ar; A=_G0275_devcm132ar; if void; then echo "$(date -u +%T) N132 DONE stage A void twice" >> $LOG; exit 0; fi; fi
if [ "$st" == "target_reached" ] || [ "$st" == "bar_met" ]; then echo "$(date -u +%T) N132 DONE stage A target reached (unscored)" >> $LOG; exit 0; fi
run 0.025 -1.51 n8_n36_0+${A}_14.json _G025_devcm132
if void; then run 0.025 -1.49 n8_n36_0+${A}_14.json _G025_devcm132r; if void; then echo "$(date -u +%T) N132 DONE stage B void twice" >> $LOG; exit 0; fi; fi
echo "$(date -u +%T) N132 DONE stage B status=$st" >> $LOG
