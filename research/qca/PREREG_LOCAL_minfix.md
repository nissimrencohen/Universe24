# Prereg (local half): minimal momentum-exchange fix, larger variable sets (2026-12-23)

Class and contract: exactly `origin/research/audit:research/qca/PREREG_momentum.md` (0e87dac). Cloud: junta sizes 4-6 done
(0 real exchange), running 7-9. Local half: D0 depending on **more than 9** of the 16 bits.

**Method.** Unknowns: integer ANF coefficients of D0 (degree <= 3). Constraints: cloud's N and P rows; w0 + D0 in {0,1}.
Objective (HiGHS MILP): number of words where an empty (site, direction) class gets a bit. For a bijective S this is
zero iff S never changes b on any word, so zero optimum = no candidate moves b in that class of D0.
Sizes: lift-closed sets of 12 and 14 bits, then all 16 bits (the whole prereg class).
**Verdicts.** optimum 0 -> proven none; solution -> check bijective, inverse degree, covariance, P, and whether b stays free.
Not solved in time -> undecided, not a negative.
**Cap.** Estimate 30 min for the 16-bit solve; hard cap 60 min in total.
**Already seen before writing this:** sizes 8, 10, 12 (first set) gave optimum 0 while timing; control with momentum
rows removed gave 40 (the method can find moves).

## Amendment (during the run)
The first encoding used SVD (floating) conservation rows. On one 12-bit set it returned "infeasible", which is
impossible (S = identity is feasible), so that run's numbers are discarded. Rows are now the exact integer rows.
12 bits redone: 21/21 optimum 0 in 102 s. 14 and 16 bits are redone with a 15 min limit, **over the 60 min total cap**.

## Result (local half)
| Sets | Result |
|---|---|
| 12 bits (21 lift-closed sets holding label 0's pair) | 21/21: no degree-3 candidate moves b |
| 14 bits (7 sets) | 4 none, 1 undecided, 2 not run |
| all 16 bits | undecided (900 s limit) |
Solver-based (HiGHS MILP, floating point), not an exact certificate. No candidate to test against the blocking theorem.
The degree-3 question is **not settled**. Cloud: all sets up to 7 bits, none.

## Amendment result (2026-12-24)
The 3 open 14-bit sets: all optimum 0 (111-199 s). So all 7 lift-closed 14-bit sets holding label 0's pair have no
degree-3 candidate that moves b. 16 bits stays undecided. Degree 3 is **not settled**. Solver-based, not exact.
