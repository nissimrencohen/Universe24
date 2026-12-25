# Sound wave in the degree-5 momentum-exchange law. Registered 2026-12-25, before running

**Law.** F_S of PREREG_LOCAL_mindegree (not Universe24, degree 5, outside the degree-3 contract). It conserves number
and momentum; shear momentum decays viscously (PREREG_LOCAL_shear). Missing (cloud MIN_LAW_CHANGE rank 3): a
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
