#!/usr/bin/env bash
# Resumable runner for D6 step 3 (pre-registered E10/E11). Skips outputs that already exist.
# Sequential on purpose: A4 needs ~10 GB of a 15 GB machine.
cd "$(dirname "$0")" && . ../../.venv/bin/activate
R=../runs; M=$R/E10_qca_conserved
for c in B6 A3 robust A4; do
  [ -f $M/$c.json ] || { python e10_qca_conserved_measure.py $c > $R/E10_$c.log 2>&1; echo "E10_$c exit=$?"; }
done
[ -f $R/E11_qca_transport/result.json ] || { python e11_qca_transport.py > $R/E11.log 2>&1; echo "E11 exit=$?"; }
python e10_analyze.py > $R/E10_analysis.txt 2>&1; echo "ANALYSIS exit=$?"
echo ALL_DONE
