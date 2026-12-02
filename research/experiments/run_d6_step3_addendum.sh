#!/usr/bin/env bash
# Addendum queue for D6 step 3 (PREREG_D6_step3_ADDENDUM.md). Appended AFTER run_d6_step3.sh:
# waits for it to finish, then runs heavy jobs strictly one at a time. Resumable (skips finished
# outputs; heavy jobs checkpoint stages). Memory guard: refuses jobs estimated above 13 GB (NOT RUN).
# A kill (exit 137/143, e.g. OOM or restart) is logged INCONCLUSIVE (hardware) and retried once
# from its checkpoint; a second kill leaves it INCONCLUSIVE (hardware). Never FAIL.
cd "$(dirname "$0")" && . ../../.venv/bin/activate
R=../runs
while pgrep -f run_d6_step3.sh >/dev/null; do sleep 60; done
job() {   # job <guard-id> <output-file> <log> <cmd...>
  local gid=$1 outf=$2 lg=$3; shift 3
  [ -f "$outf" ] && { echo "$gid already done"; return; }
  python _memguard.py "$gid" || { echo "$gid NOT RUN (memory guard)"; return; }
  for attempt in 1 2; do
    "$@" >> "$lg" 2>&1; rc=$?
    if [ $rc -eq 0 ]; then echo "$gid exit=0"; return; fi
    if [ $rc -eq 137 ] || [ $rc -eq 143 ] || [ $rc -eq 139 ]; then
      echo "$gid INCONCLUSIVE (hardware) exit=$rc attempt=$attempt"
    else
      echo "$gid exit=$rc (software error)"; return
    fi
  done
}
for c in A3 B6 A4; do
  job E12_$c $R/E12_qca_conserved_otoc/$c.json $R/E12_$c.log python e12_qca_conserved_otoc.py $c
done
for c in dil_cons dil_brok half_cons half_brok; do
  job E13_$c $R/E13_qubit_pair/$c.json $R/E13_$c.log python e13_qubit_pair.py $c
done
for c in 3_cons 3_brok 12_cons 12_brok; do
  job E14_$c $R/E14_slab_pair/$c.json $R/E14_$c.log python e14_slab_pair.py $c
done
python e13_analyze.py > $R/E13_analysis.txt 2>&1; echo "ADDENDUM_ANALYSIS exit=$?"
echo ADDENDUM_ALL_DONE
