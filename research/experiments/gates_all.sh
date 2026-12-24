#!/bin/bash
# all 32 gates, four processes. usage: gates_all.sh N radius
cd "$(dirname "$0")"
for a in 0 1 2 3; do
  OPENBLAS_NUM_THREADS=1 ../../.venv/bin/python gates.py $1 $2 $(for o in 0 1; do for t in 0 1 2 3; do echo $a,$o,$t; done; done) > ../runs/gates/n$1r$2_a$a.txt 2>&1 &
done
wait
for f in ../runs/gates/n$1r$2_a*.txt; do grep "^(" $f; done | awk '{print}' > ../runs/gates/n$1r$2.txt
echo gates $(grep -c "^(" ../runs/gates/n$1r$2.txt) bound $(grep -c "'bound'" ../runs/gates/n$1r$2.txt) moving $(grep -c "'moving'" ../runs/gates/n$1r$2.txt) open $(grep -c "'open'" ../runs/gates/n$1r$2.txt)
