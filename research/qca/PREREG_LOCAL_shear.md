# Prereg: does the degree-5 variant have viscous momentum transport? (2026-12-23)

Law: F_S of PREREG_LOCAL_mindegree (not Universe24). L=64, bit density p in {0.2, 0.5}, one seed.
Shear modes: bit probability p(1 + 0.3 v_a cos(k_m x_b)) summed over (a,b,m) = (y,x,1), (z,y,2), (x,z,4).
A_m(t) = that momentum Fourier amplitude / its t=0 value; tau_m = first A_m < 0.5; z = slope of ln tau vs ln(1/k).
**VISCOUS (pass):** z in [1.7, 2.3] at both p. **Ballistic:** z in [0.85, 1.15]. Else neither.
Control: S = identity must give z in [0.85, 1.15]. T <= 3000 steps. Estimate 10 min, cap 20 min.
Limits: diagonal velocities have known spurious invariants; a pass is not Navier-Stokes and not a PHYSICS.md row.

## Result (one seed, L=64; not reviewed)
| p | tau (m=1,2,4) | z |
|---|---|---|
| 0.2 | 301, 59, 18 | 2.036 |
| 0.5 | 414, 96, 23 | 2.084 |
Control S = identity: z = 1.006. By the written bar: **VISCOUS**. Caveat: nu = ln2/(k^2 tau) is 0.17-0.19 at p=0.5 but
0.24-0.31 at p=0.2, so the p=0.2 value is less clean. A second seed at p=0.2 follows (added after the result).
Second seed (p=0.2): tau 302, 59, 18; z=2.041. So the nu spread is not noise; its cause is not studied.

## Review (2026-12-26): holds narrower
The registered bar was met and reproduces. But the three registered waves are rotations of one case: wave vector along a
lattice axis. Post hoc, not registered, single waves at L=48 (reviewer): nu = 0.17-0.23 along (100) and for (110) with z
velocity; about 0.022-0.030 for (110) with (1,-1,0) velocity (its flux, sum vx^2 - vy^2, is zero for these velocities);
0.076-0.10 for (111). Builder recheck at L=32, p=0.5, another seed: 0.183 (100), 0.029, 0.084 (111).
**Wording to use:** in a changed degree-5 law (not Universe24), shear waves with wave vector along a lattice axis decay
diffusively. Momentum transport is strongly anisotropic; this is not isotropic hydrodynamics and not Navier-Stokes.
The identity control is ballistic for the registered orientations, not for every orientation. The reviewer also reports
that the unexplained p=0.2 spread comes from superposing the three waves (not rechecked by the builder).
