#!/usr/bin/env bash
# D6 step 4B heavy jobs (pre-registered in qca/PREREG_D6_step4.md), sequential and resumable.
# Peak estimate for the E jobs: psi c128 2 GB + edge diagonal 2 GB + 2 lean pair-worker copies 4 GB (step temporary 2 GB is not concurrent) <= 8.5 GB (< 13 GB guard).
set -u
cd "$(dirname "$0")"
PY=../../.venv/bin/python
for job in E_law E_shadow E_haar A3; do
  if [ -f ../runs/E16_info_geometry/$job.json ]; then echo "$job already done"; continue; fi
  echo "MEMGUARD $job: estimated peak <= 8.5 GB (2 lean pair workers; revised after an OOM kill) (limit 13.0 GB)"
  for attempt in 1 2; do
    $PY e16_info_geometry.py $job >> ../runs/E16_$job.log 2>&1; rc=$?
    echo "$job exit=$rc"
    case $rc in 137|143|139) echo "$job killed (rc=$rc), retry";; *) break;; esac
  done
done
echo STEP4B_HEAVY_DONE
