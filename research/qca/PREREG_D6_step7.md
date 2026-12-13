# Pre-registration, round 7 (13 Dec 2026, 22:30 UTC, before any computation)
The local PC owns P1 and L2. This cloud session runs A1, then C2, then I1.

## A1: can the spinor k² term be cancelled under the 0.25 gap rule? (analytic + finite check)
- **Lemma L1 (to be written as PROVED).**
  - E_S(ω) = Σ_{c<c′} S_cc′ log|sin((ω_c − ω_c′)/2)|, with S_cc′ = tr(P_c N′_z P_c′ N′_z) ≥ 0 over the 8 spinor
    clusters.
  - E_S is strictly concave, modulo the global shift, inside each cyclic-order chamber when the S-graph is connected,
    because (log|sin(x/2)|)″ = −1/(4sin²(x/2)) < 0.
  - Since ∂E_S/∂ω_c = λ_c (F52), all isotropic spinor k² terms vanish **iff** the spinor ω is the unique maximiser of
    E_S in its chamber.
- **Computation.**
  - Points: S_spinor at every available U1 point: the 20 E19 starts, the 9 exact lm_tensor solutions, and closed-form
    U1/U1′ coins at c ∈ {0.06, 0.1, 0.15, 0.2, 0.25, 0.3, 1/3}.
  - For each point and each of the 7! = 5040 orderings (cluster 0 fixed), maximise E_S by Newton. Record G* = max
    over orderings of the min spinor–spinor gap at the maximiser.
  - Also record whether S is constant across U1 (max relative spread).
- **Outcomes (registered):**
  - **PROVED no-go for the isotropic part, hence for full spinor nulling,** iff S is constant on all tested U1
    points (spread ≤ 1e−10, with an algebraic reason stated) and G* < 0.25 − 1e−6 with gradient ≤ 1e−12 at every
    maximiser.
  - **Evidence only** if G* < 0.25 everywhere but S varies.
  - **Counterexample to the isotropic route** if some point has G* ≥ 0.25 and the 10 tensor points also fit at gaps
    ≥ 0.25. That fit is checked by also maximising the tensor-sector E_T and testing all 18 points. The no-go would
    then have to come from the anisotropic G3/2 terms; report it and stop A1.
- **Control:** at an exact lm_tensor solution, the same Newton procedure on the tensor sector must recover the known
  tensor quasi-energies (λ_T = 0) to ≤ 1e−10, up to a global shift.

## C2: 2D CDT method check (replaces the PC's #3; cheap)
- 2D causal dynamical triangulation on a torus: T = 32 slices, N₂ ∈ {2000, 4000, 8000} triangles.
- Monte Carlo with (2,2) flips and (2,4)/(4,2) moves, with volume fixed by a quadratic penalty.
- **Bar (known exact result):**
  - mean spatial length ⟨L⟩ ∝ N₂^{1/2} at fixed T/√N₂ scaling, i.e. Hausdorff dimension d_H = 2.
  - Fitted d_H = 2 ± 0.2 from ⟨L⟩ and the spatial-length autocorrelation scaling.
- **Stop rule:** if it only reproduces d_H = 2, stop. The result is a method check, not a finding.

## I1 (inverse search)
Descriptive and low priority (review 4). It runs after A1 and C2, as registered in `PREREG_D6_step6.md`.

**Rules:** one reviewer for A1 and C2 now; a second only for a significance claim. Reports ≤ 5 lines.
