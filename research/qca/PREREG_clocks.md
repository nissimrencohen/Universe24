# Can retained cycles serve as clocks? (PHYSICS.md row "Operational material proper clocks")
Registered 2026-12-23, before any simulation. Installed law, unchanged, on Z^3, finitely many occupied slots.

## Derived before registration (not predictions)
A carrier at (x, g) has one quartet: edge {x, x+n_g}. If exactly 3 slots are occupied it stays at x and turns to
g h^-1 T; otherwise it goes to x+n_g in channel g T. Free motion shifts by R_g(1,1,1) every 3 ticks. With fewer than
3 carriers nothing is ever held, so 1 or 2 carriers can never form an interacting cycle.

## Definition
Material cycle: a finite set of carriers whose state repeats up to a translation, with at least one hold per period.
(Free carriers moving in parallel also repeat but do not interact; they are excluded.)

## Questions
- Q1 (N = 3, complete): does a material cycle exist? Every such orbit passes through a held state, and up to translation
  there are finitely many. After a hold the three are within one edge, so relative free motion either stays 3-periodic
  or separates for good; 30 hold-free ticks decide escape. The enumeration is therefore a proof either way.
- Q2 (N = 4..6, bounded search, NOT a proof): held triple plus extra carriers nearby.
- Q3 (only if a cycle is found): are there cycles of the same carrier number with different drifts, and how do their
  periods depend on drift? Criterion for this step is registered before it is run.

## Predictions
P(Q1 finds a cycle) = 0.3. P(a cycle exists for some N <= 6) = 0.45.

## Stop rule
Cap 1 CPU-h or 60k tokens. No cycle: record the result (Q1 exact, Q2 bounded) and stop. A positive result alone does
not close the row: proper-time calibration is still required. The simulator is checked against `model.sector_map`.
