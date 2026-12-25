# Row items from the PC's ranking (installed law, Boolean prepared states). 2026-12-25
Prereg PREREG_rows.md. Proposals for docs/PHYSICS.md only; that file is not edited here.

## E-check: the d fluctuation diffuses, exactly. Reviewed (one subagent)
Setting: infinite lattice, product Bernoulli bits of density p; q = 1-(1-p)^2 pair density; T = h q_on^-1 (q_on onsite
turn). By the blocking and d-linearity theorems a tagged d sits on a b carrier and each update either **holds**
(partner carrier present: r -> r q_on^-1, no move) or **moves** (r -> r T, x -> x + n_r).
**No carrier is ever queried twice** (so holds are independent Bernoulli(q)). Checked: all histories to depth 18
(tag_recollision.py), 7,500 random 600-tick histories. **Proof for all depths (the reviewer's; not re-derived line by
line here):** r_t T^-t = s0 D_t with D_t a diagonal sign matrix; a hold multiplies D by H_t = rotation of T^t h T^-t
(+1 on axis (t+1) mod 3, -1 on the others). In the s0 frame the queried carrier has label D_t H_t and time-0 position
Q = Y_t + D_t (I - H_t) Z_t, Z_t = sum of e_(k mod 3), k<t, plus e_t/2; a hold sets Y = Q. Axis j is relevant when
t mod 3 is j or j+1; by induction the queried values on it fill an interval with Y_j at one end fixed by D_j, so every
query is a new extreme on the side given by its label. Two times always share a relevant axis. QED
**Result.** Exact finite Markov walk (24 channels, two closed classes of 12). Averaged over initial channels the second
moment is isotropic and **D = lim MSD/6t = (1-q)/(12 q)** per update (tag_chain.py; the reviewer also by hand).
Correlations: Cov(d_t, d_0) = p^2 (1 - p^2/q) P_tag + (p^2/q)^2 q(1-q) [free flight]. So the d field **at fixed b**,
d - (p^2/q) b, has no propagating long-wavelength mode in equilibrium; the raw d correlation also has a ballistic b part
(the PC registration's "d-d correlation is exactly one tag's law" omits it).
**Limits.** Linear two-point response in this equilibrium only. At small q there are damped waves at short times and
lengths; q = 0 is ballistic, q = 1 frozen; higher moments are not isotropic; a torus recurs.
**Row "Maxwell light / Lorentz": narrowed** (no equilibrium light-like mode: b flies on fixed directions, delta-d
diffuses).

## Six conserved d counts (found by the reviewer, checked here)
With s = r T^-t, the class s V4 never changes along a tag hop, so the number of full pairs in each of the 6 classes is
conserved in every Boolean state, up to that relabelling in time (dclass_check.py: 720 states, L = 3,4,5, 0 violations).

## B: the pair-occupancy moment of a finite state (reviewed, narrowed)
b is free flight and every pair moves (+-1,+-1,+-1) per 3 updates, so for a finite nonempty state on the infinite lattice
and any fixed point c, S_b(c,t) = sum over occupied pairs |x - c|^2 = N t^2/3 + beta t + gamma(t mod 3). The occupation
moment satisfies S_b <= S_Q <= 2 S_b. Checked on model.sector_map at every sixth update, 6 densities.
**Withdrawn:** "exactly one smallest size, no recollapse" (channels 30, 12, 1 at (0,0,0), (-1,-1,-1), (-3,-3,-3) give two
local minima). It is a moment about a fixed point, so rigid drift counts. Not a scale factor or expansion history.

## A: Bell (reviewed, narrowed)
The update has range one edge per update. CHSH <= 2 holds when settings a, b are initial data in regions R_a, R_b, each
outcome in [-1,1] is defined in every trial and is a fixed function of a region at its readout time, R_b lies outside the
past cone of Alice's readout and R_a outside Bob's, and (a,b) are jointly independent of all other initial bits.
**Withdrawn:** the version without the separation condition (a pair pulse sent by Alice's setting gives CHSH = 4).
