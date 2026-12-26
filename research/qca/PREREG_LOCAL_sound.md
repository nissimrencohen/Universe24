# Sound wave in the degree-5 momentum-exchange law. Registered 2026-12-25, before running

**Law.** F_S of PREREG_LOCAL_mindegree (not Universe24, degree 5, outside the degree-3 contract). It conserves number
and momentum; axis-aligned shear waves decay diffusively, anisotropically (PREREG_LOCAL_shear). Missing (cloud MIN_LAW_CHANGE rank 3): a
propagating wave. The cloud is working on 16-slot gates, not on this.

**Expected from textbook hydrodynamics.** Eight velocities +-1/3 per axis, so <v_i v_j> = delta_ij/9: sound speed
c = 1/3 per tick in every direction. Free flight is different: along (110) half the mode stays and half oscillates at
sqrt(2)/3; along (111) it mixes sqrt(3)/3 and 1/(3 sqrt(3)).
**Run.** Product state, bit density p, plus density waves 0.2 cos(k.x) at k = 2 pi/L times (1,0,0), (0,1,1), (1,1,1)
together. L = 64 and 128, p = 0.2 and 0.5. Fit rho_k(t)/rho_k(0) = a + exp(-g t) ((1-a) cos(w t) + s sin(w t)).
**Pass (at both p, L = 128):** all three w/|k| within 5% of 1/3, |a| < 0.2, fit rms < 0.05; and g(L=64)/g(L=128) for the
same direction in [2.8, 5.7] (g ~ k^2). **Fail:** otherwise; report which part.
**Control.** S = identity must fail on (110) with a near 0.5.
**Stop.** Time one job, cap 2x, at most 4 h. Result of either kind: record, no PHYSICS.md row. A pass is not Lorentz
invariance (one speed for sound only; particles and shear do not share it) and not Navier-Stokes.
**Prediction.** Pass 0.6.

## Result (2026-12-25): registered bar met. Reviewed (one subagent): holds with narrower wording
| L=128 | (100) | (011) | (111) |
| --- | --- | --- | --- |
| c, p=0.2 | 0.3333 | 0.3338 | 0.3349 |
| c, p=0.5 | 0.3333 | 0.3328 | 0.3326 |
Static part 0.00, fit rms <= 0.030; damping g(64)/g(128) = 3.7..4.0. Control S = identity: (011) static part 0.50 (fails);
(100) gives c = 0.3333 too, so (100) does not discriminate. Two seeds agree. Prediction pass 0.6: met.
**Allowed wording (reviewer's limits; their refit, mean field and extra runs, not rerun by me).** In F_S a small density
wave propagates with speed 1/3 per tick **on average** (a carrier hops one axis per tick), equal in the three directions.
That speed is forced by number plus momentum conservation with these eight velocities (expected lattice-gas result).
**Not isotropic:** damping/k^2 is about 1 : 9 : 13 for (100):(011):(111) at p=0.2. **Extra invariants:** besides number
and momentum there are period-3 "staggered momentum" modes (10 unit modes at k=0, not 4) that the initial state barely
excites. The three superposed waves interact ((100)+(011) = (111)); a single (111) wave gives the same speed. Not shown:
Galilean invariance, Navier-Stokes, Lorentz invariance. A changed law (degree 5): no PHYSICS.md row moves.
