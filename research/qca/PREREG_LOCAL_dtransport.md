# Prereg G1b: transport of the doubly-occupied charge d (capacity-scatter48)

Written before the run.

**Object.** d = 1 where both members of a central pair {g, zg} are set at a site. Total bits and every
pair-occupancy b are conserved along free flow, so total d is conserved. b is free (ballistic).
**Question.** Does d spread ballistically or diffusively in a filled background?
**Method.** L=64. Product state with bit density p. Among pairs with b=1, d gets probability
q0*(1+0.15*(cos k1 x + cos k2 y + cos k4 z)), k_m = 2 pi m / L. b stays uniform.
A_m(t) = Fourier amplitude of d at mode m, divided by its value at t=0. tau_m = first time A_m < 0.5.
z = fitted slope of ln tau_m against ln(1/k_m), m = 1, 2, 4. T = 300 steps.
**Bar.** DIFFUSIVE (PASS): z in [1.7, 2.3] for all p in {0.2, 0.5, 0.8}. BALLISTIC: z in [0.85, 1.15].
Anything else, or any tau_m not reached: report as neither.
**Controls.** Gate off (same p=0.5): must give z in [0.85, 1.15], else the method is wrong.
**Limits.** One seed per p. Finite k only. It cannot close a PHYSICS.md row by itself: a diffusion law
would only say that this sector carries no waves at long wavelength.

## First run and amendment (2026-12-22, made after seeing the first run)
T=300 was too short: tau not reached, so the first run is **neither** by the bar. Control passed (z=0.998).
The first run looks diffusive (same D at all three k), so the change is disclosed as result-informed.
Change only T: p=0.2: 700, p=0.5: 3000, p=0.8: 22000. Bar, seed and method are unchanged.
Estimated 17 min for the longest job; hard cap 35 min.

## Result
| p | tau (m=1,2,4) | z |
|---|---|---|
| 0.2 | 482, 119, 30 | 1.996 |
| 0.5 | 2352, 643, 157 | 1.953 |
| 0.8 | 11680, 3283, 955 | 1.806 |
Gate off: z=0.998. By the written bar: DIFFUSIVE at all three p.

**Review (one reviewer), which narrows the claim.**
- Diffusion is supported for p=0.2 and p=0.5 only. L dependence at p=0.2 was not tested.
- p=0.8 is **not established**: at fixed k=0.393, D depends on box size (L=32 .0059, checked again by me; L=64 .0047;
  L=96 .0042, reviewer) and the decay is not a clean exponential. The cause is unknown.
- d is really two separately conserved densities (two sets of 12 pairs); D1 already counted these invariants.
- Holds (reviewer): d conserved, b free, product state invariant, no axis artifact, amplitude 0.04 gives the same D.
- One seed in the main runs (reviewer: a second seed at p=0.2 gave z=2.05).
- No PHYSICS.md row is closed or changed.
