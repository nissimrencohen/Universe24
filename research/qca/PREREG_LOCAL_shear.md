# Prereg: does the degree-5 variant have viscous momentum transport? (2026-12-23)

Law: F_S of PREREG_LOCAL_mindegree (not Universe24). L=64, bit density p in {0.2, 0.5}, one seed.
Shear modes: bit probability p(1 + 0.3 v_a cos(k_m x_b)) summed over (a,b,m) = (y,x,1), (z,y,2), (x,z,4).
A_m(t) = that momentum Fourier amplitude / its t=0 value; tau_m = first A_m < 0.5; z = slope of ln tau vs ln(1/k).
**VISCOUS (pass):** z in [1.7, 2.3] at both p. **Ballistic:** z in [0.85, 1.15]. Else neither.
Control: S = identity must give z in [0.85, 1.15]. T <= 3000 steps. Estimate 10 min, cap 20 min.
Limits: diagonal velocities have known spurious invariants; a pass is not Navier-Stokes and not a PHYSICS.md row.
