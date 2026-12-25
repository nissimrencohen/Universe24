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
