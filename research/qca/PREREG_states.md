# S1: bound structures of the installed law on general integer states. Registered 2026-12-25, before running
**Gap.** Every no-binding result so far (no-bound-set corollary, d-linearity) covers prepared Boolean states only.
**Setting.** x = b - 1, x_prev = a - 1, any integers. u = 3*poly + 6 so 2u is a multiple of 6 and r never changes:
x(t+1) = F(x(t)) + F^-1(x(t)) - x(t-1), F the cubic extension of the edge gate with the onsite turn. Installed law,
nothing changed.
**Domain (complete for it).** x(0) on one quartet with >= 3 entries in {-1,1} (the cubic term needs three); x(-1) in
{-1,0,1} on the free-shift images of those slots, forward and backward. 48 x 3^k starts. Cap 400 ticks; stop as
"grows" if |x| > 50 or > 60 nonzero entries or spread > 40.
**Hit.** (x(t), x(t-1)) returns up to translation with the cubic term non-zero at some tick of the period. Then: the
same orbit on the installed Engine, a test that no part evolves alone, and a reviewer before any claim.
**Predictions.** Some interacting periodic orbit: 0.25. A moving one: 0.08.
**Controls.** Stepper = Engine on random integer states; prepared Boolean starts give no interacting cycle (theorem).

## Result (2026-12-25): no periodic orbit
Stepper = Engine on 30 random integer states; carries unchanged in all. 64,152 starts (x -> -x folded): 63,028 grow
(cap), 1,124 spread, **0 periodic** (interacting or free). Control: the 5 prepared Boolean words spread.
Predictions 0.25 and 0.08: not met. **Limits:** values -1..1 on one quartet and its free images only; "grows" and
"spreads" are cap classifications, not proofs, so an orbit reaching |x| > 50 and returning would be missed. No
PHYSICS.md row moves.
**Exact by-product (any integer state):** r is constant for ever (2u is a multiple of 6), and the total of x changes by
the same amount every tick, N(t+1) - N(t) = N(t) - N(t-1) (the cubic terms cancel around each quartet).
