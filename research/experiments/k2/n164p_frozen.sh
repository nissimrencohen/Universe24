#!/bin/bash
# N164 deferred polishing: J2 + at GAP 0.01505 from the re-retracted N164 endpoint, MAXIT 800, pin 0.11381180334056562, DTARGET -0.2728 (as n164_chain_frozen.sh).
cd /home/user/Universe24/research/experiments || exit 1
PY=../../.venv/bin/python; OUT=../runs/E26_tnodes; LOG=$OUT/n164_chain.log; C0=0.11381180334056562; S=_G01505_devcm164p2
echo "$(date -u +%T) N164 start $S from=n8_n36_2+_G01505_devcm164ret_14.json" >> $LOG
N56_GAP=0.01505 N36_OBJ=devc N36_DTARGET=-0.2728 N36_C0=$C0 N36_START=n8_n36_2+_G01505_devcm164ret_14.json N36_SUFFIX=$S N36_MAXIT=800 OPENBLAS_NUM_THREADS=1 CKPT_RESUME=1 $PY k2/ckpt_run.py 2 + >> $OUT/n36_2+$S.log 2>&1
R=$($PY - <<P
import json; r=json.load(open('$OUT/n36_2+$S.json')); d=json.load(open('$OUT/n8_n36_2+${S}_14.json'))
print(r['status'].replace(' ','_'), max((abs(h['c']-$C0) for h in d['hist'] if h['accepted']), default=0.0), r['dev_final'])
P
)
PG=$(cd $OUT && OPENBLAS_NUM_THREADS=1 ../../../.venv/bin/python ../../experiments/k2/lab3_frozen.py n8_n36_2+${S}_14.json 2 0.01505 2>&1 | grep "^0.0002 n" | awk '{print $5}')
echo "$(date -u +%T) N164 end $S $R pg=$PG" >> $LOG; echo "$(date -u +%T) N164 DONE" >> $LOG
