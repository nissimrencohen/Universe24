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
