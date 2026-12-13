# Local research queue after L2 (draft for review, 2026-12-13)

Context. L2 (`PREREG_LOCAL_mi_late.md`) is running: the 27-qubit step-2 law to t = 2048, MI readout, TPQ thermal controls, and the projected-ensemble test of the core idea (H-L3b). So queue item 1 (projected ensemble) is already inside L2.
Not to duplicate (cloud queue): round 5 universal light cone; round 6, what 2O allows and forbids; continuum-limit matching to Weyl and Dirac; gradient inverse coin search.
The mass-gap round was closed by a derivation (`REVIEW_LOCAL_massgap.md` on research/local-massgap).

Machine: 12 cores / 16 threads, 32 GB RAM (about 26 GB free when nothing else runs), no useful GPU. Largest exact state: 2^30 complex128 (16 GB) or 2^31 complex64. The numba 3-qubit-block kernel makes one 27-qubit step take 2.3 s.

## Dropped, with evidence

**D1. Two-particle bound states ("an emergent massive body") in an interacting 48-label QCA.**
A true bound state needs a gap in the two-particle continuum at fixed total momentum. Check (`scratchpad cont_cover.py`, 12³ k-grid, coins from seeds 4000–4002):
* one-particle bands: the largest gap on the quasienergy circle is 0.012–0.016 rad, which is the grid resolution;
* two-particle K = 0 continuum: the largest gap is 1.2e−3 to 1.3e−3 rad over 4.0e6 points.
So any bound state would be embedded in the continuum and would decay for a generic coin. The predictable answer is "resonances only". Not worth a round.

## Candidates, ranked by my estimate of expected value for effort

**C1. Size dependence of the step-2 / 4B results on non-cubic tori (the user's "larger sizes" question, as far as exact states allow).**
* What: extend the research-only `Model` to Lx×Ly×Lz tori. tet2 at 2×2×2 (8 qubits), 2×2×3 (12), 2×3×3 (18), 3×3×3 (27); diag4 (d = 4) at 2×2×3 (24 qubits); many parameter draws per size at the small sizes, run in parallel.
* Question: at matched late times, do the 4B readout (precision P, ratio R) and the step-2 verdicts (single-cell saturation, region MI curve) converge with N, or do they drift? diag4 was only tested on 2³, which is below the repo's L ≥ 3 minimum (F27).
* Why it could be significant: if the late-time readout ratio R grows with N at fixed thermal β, the readout is more than O(β²) thermal correlation. Expected: it does not (thermal correlations are N-independent at fixed β).
* Limits: no direction can exceed 3 at 27 qubits; L = 2 directions have doubled edges, so the trend mixes geometry with size. face6 and vert8 cannot reach 12 cells (6^12 × 16 B = 35 GB).
* Effort: about 1 day of code and checks; small sizes are fast; 27 qubits reuses L2.

**C2. Anderson localisation with site-random covariant coins (3D, large lattices).**
* What: the single-particle 48-label law with an independent covariant coin per cell, coin = exp(i(H0 + W·h_x)), on L up to 64 (48·64³ = 12.6e6 amplitudes, 0.2 GB). Many disorder samples in parallel.
* Question: is there a disorder strength W_c where spreading turns from diffusive to localised (a 3D Anderson transition), and which symmetry class does the 2O spinor structure give (the central −1 suggests a symplectic class)?
* Why it could be significant: localised states would be the first stable "matter-like" localised objects in Universe24-Q. But they are put in by disorder, not emergent. Literature: Anderson transitions in disordered quantum walks and kicked rotors are known, so novelty is the symmetry-class identification only.
* Effort: about 1 day of code; runs are CPU-bound (16 workers).

**C3. Asymptotic cell–position entanglement across the coin family (closest single-particle form of "the cell holds a superposition").**
* What: for a particle started in one cell, the long-time reduced 48×48 internal state has an exact momentum-space formula (stationary phase: ρ∞ = ∫ Σ_a P_a(k) ρ0 P_a(k) dk / (2π)³). Compute its entropy for many coins and initial labels.
* Question: how much of the 48-dim internal space a cell keeps in superposition at long times; which coins maximise or minimise it.
* Why it could be significant: weak. Known style of result (1D Hadamard walk asymptotic entanglement). It is cheap and it speaks to the proposal's core image directly.
* Effort: hours; light CPU.

## What I would run next

C1 first, because it is the only candidate that answers a question the user listed (larger sizes) and because its negative answer is informative. C3 as a cheap side result while CPU is full. C2 only if the reviewer finds the symmetry-class question new.

## Status after review 0 (same day)

See `REVIEW_LOCAL_composite.md`. D1 withdrawn (flat-band coins give a real two-particle gap). C1 dropped. C2 last, C3 footnote. Next round: P1, `PREREG_LOCAL_composite.md` (draft v1, awaiting the pre-run review).
