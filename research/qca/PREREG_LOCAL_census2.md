# Prereg D1b: conserved momentum at range 2 (capacity-scatter48, current rule) (2026-12-23)

**PHYSICS.md row:** "Maxwell light, Lorentz invariance and physical momentum: Unestablished" (momentum part only).
**Known:** b is free (blocking theorem), so invariants that depend only on b are kinematic. D1 (range 1) found exactly two
invariants that depend on d (two doubly-occupied counts, scalars).
**Test.** All quadratic (and linear) F = sum_s [...] with the two bits at offset L1 <= 2, F(Ux) = F(x) (kappa=0, lambda=+1).
Count the rank of the part that is not a function of b: F(x) - F(x') over random states x, x' with equal b.
**PASS:** rank > 2 and the new part contains a 2O vector: a candidate momentum that collisions can change. Then stress it.
**FAIL:** rank = 2: no interacting additive momentum up to range 2, degree 2. The row stays unestablished, with that scope.
**Controls:** free rule (no holding) must give a much larger rank; every basis vector verified with `sector_map`.
Not covered: range > 2, degree > 2, staggered or period-2 invariants.
**Cap.** Time one solve first; estimate 5 min, hard cap 10 min. Degree-3 at 14/16 bits is a different law: left open.

## Result (not reviewed)
28,824 unknowns: 10 invariants, the same number as at range 1; rank of the d-dependent part = 2 (the two doubly-occupied
counts). Basis verified with `sector_map`. Free-rule control: 336 invariants, d-dependent rank 328.
By the written bar: **FAIL**. No interacting additive momentum with range <= 2 and degree <= 2. The momentum row stays
unestablished. Not excluded: range > 2, degree > 2, period-2 or staggered quantities.
