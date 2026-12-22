# D1: conserved-quantity census, capacity-scatter48 (2026-12-22, before any run)

Law: `universe24.model.sector_map` (the repo's oracle of the Engine tensor): edge gate on quartets, then on-site relabel.
Engine unchanged; this script only imports the law.

**Linear (exact, all spatial weights).** F_t(x) = w_t . x with F_{t+1}(Ux) = F_t(x) for all x. By the weight-1 and weight-3
words of one quartet, w_t = P^T w_{t+1} must be constant on every quartet. So the space is: functions of channels that stay
quartet-constant under every power of the free permutation. Computed by union-find on L = 3..8 (all time phases included).

**Quadratic, range 1.** F = sum_s (-1)^(kappa.s) [sum w_a x_a(s) + sum w_ab x_a x_b], pairs on one site or two face neighbours,
kappa in {0,1}^3, F(Ux) = lambda F(x), lambda = +1 or -1, infinite lattice. Unique multilinear coefficients give a linear
system; nullity = unknowns - rank (rank modulo the prime 2^31-1).

**PHYSICS.md row:** "Maxwell light, Lorentz invariance and physical momentum: Unestablished". D1 addresses only the
momentum part (PHYSICS.md: the proxy P fails at a capacity collision; "it does not prove that no different conserved
account can exist").
**PASS:** there is a conserved 2O-vector account (three components that rotate as a vector under the 2O labels), linear
(any weights) or quadratic range 1, verified with `sector_map`. That gives a momentum candidate (not yet stress-energy).
**FAIL:** no such vector. If the only invariant is Q, the recorded result is: no momentum exists in this class; stop D1,
do not run G1. Extra scalar invariants without a vector are reported; the row stays unestablished.
**Controls:** the free law (no holding) must give many invariants; sector (kappa=0, lambda=+1) must contain Q.
Not covered: longer range, degree >= 3, longer periods for quadratic ones. Cost cap 10 CPU-h; 1 process.

Timing job (one sector, kappa = 0, lambda = +1): 0.1 s, nullity 10 (seen before the full run; vector content not yet
looked at). Full run estimate 30 s, hard cap 60 s. A momentum must be a vector with lambda = +1; lambda = -1 or
kappa != 0 vectors are staggered and are reported separately.

## Result (2026-12-22; full run 5 s, 1 process; not reviewed yet)
- **Bar met (PASS as written).** At kappa = 0, lambda = +1 the invariant space has dimension 10 = A1+A1+A2+A2+T1+T2. It
  contains one vector (T1):
  **M = sum_x sum_{central pairs {g, zg}} R_g(1,1,1) OR(z_g(x), z_zg(x))** (z = the central element of 2O).
- Meaning: on an isolated carrier M equals the PHYSICS.md proxy P; it counts an occupied central pair once, not twice.
  Explicit check with `sector_map`: 0 violations in 1500 updates (L = 3, 4, 5); P violated in 1426 of them.
- Why (by hand): on each quartet the slots {0,2} and {1,3} are the two endpoint pairs, and the gate keeps the number of
  occupied endpoint pairs (weight 2 moves them, weight 3 is held).
- **Limit, important:** M is conserved because the number of occupied pair slots on **each of the 8 body diagonals** is
  conserved separately (8 invariants; the other 2 are doubly-occupied counts). The law never moves occupation between
  directions, so there is no momentum exchange in a collision. This is a kinematic account, not a dynamical momentum,
  and not a stress-energy tensor. The PHYSICS.md row is not closed; its sentence "no different conserved account" can
  now be answered: one exists, of this limited kind.
- Also: linear invariants over all time phases: 6 classes (odd L), 24 (even L), free period 6. Staggered invariants
  exist (kappa != 0). Free-law control: 80 invariants (> 10). Checked by `sector_map` on random states.
- Not covered: range > 1, degree > 2 (8 counts make any function of them conserved too), longer periods.
