#!/usr/bin/env bash
# Resumable runner for D6 step 2 (pre-registered E07/E08). Skips outputs that already exist.
# Sequential on purpose: the 27-qubit runs need most of a 15 GB machine.
cd "$(dirname "$0")" && . ../../.venv/bin/activate
R=../runs; M=$R/E08_qca_measure
[ -f ../runs/E07_qca_manybody_validate_L2/result.json ] || { python e07_qca_manybody_validate.py L2 > $R/E07_L2.log 2>&1; echo "E07_L2 exit=$?"; }
for c in A B C D; do
  [ -f $M/$c.json ] || { python e08_qca_measure.py $c > $R/E08_$c.log 2>&1; echo "E08_$c exit=$?"; }
done
[ -f ../runs/E07_qca_manybody_validate_L3/result.json ] || { python e07_qca_manybody_validate.py L3 > $R/E07_L3.log 2>&1; echo "E07_L3 exit=$?"; }
[ -f $M/E.json ] || { python e08_qca_measure.py E > $R/E08_E.log 2>&1; echo "E08_E exit=$?"; }
[ -f $M/robust.json ] || { python e08_qca_measure.py robust > $R/E08_robust.log 2>&1; echo "E08_robust exit=$?"; }
python e08_analyze.py > $R/E08_analysis.txt 2>&1; echo "ANALYSIS exit=$?"
echo ALL_DONE
