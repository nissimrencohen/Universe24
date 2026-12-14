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

## Amendment after the review (before any computation)
- **L1 kept.**
  - Clarification: λ_c = tr M_c(ẑ), and N′_z alone is exact. tr(hM) is an O-invariant cubic, of which O has none,
    so λ_c = 0 is the whole isotropic part, including for G3/2.
  - The S-graph has 4 structural zeros (E1/2–E5/2). Chambers are taken over all orderings. A maximiser that falls on
    an uncoupled-collision face gives a small gap and is reported as such. Connectivity is checked per point.
- **The PROVED branch is withdrawn.** The off-diagonal row sums are 2/3 − 2c² (Weyl) and 4/3 − 4c² (G3/2), so S
  varies with c. **A1a** (G* at the 36+ actual U1 points) is now **evidence only**. It also verifies the zero pattern
  and the row sums.
- **New A1b (the proof route): LP relaxation.**
  - For c ∈ {0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 1/3}, search ω ∈ T⁷ with every spinor gap ≥ 0.25 for feasibility of
    {S ≥ 0 symmetric, 4 zeros, row sums as above, Σ_j S_ij cot((ω_i − ω_j)/2) = 0 for all i}.
  - The set contains every U1 S, so infeasibility for all ω proves the isotropic no-go.
  - Search: 2×10⁵ random ω per c plus Nelder–Mead minimisation of the LP infeasibility (phase-I slack).
  - Outcomes:
    - feasible ω found: the relaxation is **inconclusive**, and the no-go needs realisability or anisotropic terms;
    - none found, with minimum infeasibility bounded away from 0: **evidence (search-based)** for the no-go. It is not
      called PROVED without a dual (Farkas) certificate covering ω-space.
  - scipy is installed in a scratch environment only; the repo is unchanged.
- **Controls.**
  - Spinor: λ_c from S·cot must match the independent mmat trace (≤ 1e−10), and F52's U1_0 equilibrium min gap
    (0.093) must be reproduced.
  - The tensor control is dropped: flat bands are not nulled, so λ_T = 0 is not required.
  - Tensor fit (only if A1a or A1b is feasible): use the lm_tensor ω with a free relative shift between sectors.
- **C2 dropped.** ⟨L⟩ = N₂/(2T) holds by construction, so the bar was a tautology. The exact transfer-matrix
  replacement costs more than its value as a method check. The PC's 4D CDT is unaffected.

## Results (13 Dec, 22:30–22:52 UTC)
- **Spinor control: pass.** S·cot gradient vs independent mmat trace: 1.1e−16.
  - Row sums are 0.62078 (Weyl) and 1.24157 (G3/2), i.e. 2/3 − 2c² and 4/3 − 4c² at c = 0.1515, as stated.
  - Zero pattern: exactly the 4 E1/2–E5/2 pairs (some points also show 1–2 accidental zero pairs). S-graph connected
    at all 43 points.
  - **Discrepancy recorded:** the reviewer quoted an equilibrium min gap ≈ 0.093 at U1_0. At lm_tensor_0, the
    own-chamber equilibrium gives 0.0178. Source of 0.093 not traced. It does not affect G*, which maximises over
    chambers.
- **A1a (evidence level), 43 points:**
  - G* lies in [0.576, 0.752] at every point: U1_0 basin ≈ 0.70–0.75, U1_15 basin ≈ 0.58–0.60, closed-form
    0.64–0.71. Newton gradient ≤ 6e−16. S relative spread 0.55.
  - **Within the spinor sector alone, isotropic nulling under the 0.25 gap rule is not obstructed** (with S held fixed).
- **Joint 18-cluster test (amendment "tensor fit").** Spinor G* arrangement plus the point's own tensor ω, with a free
  shift and reflection, 2×10⁴ shifts:
  - best min gap 0.087–0.176 at all 43 points, **< 0.25 everywhere**;
  - tensor-only min gap is 0.31–0.35.
- **A1b stopped.**
  - LP code check: infeasibility is exactly 0 at a known feasible equilibrium (min gap 0.59).
  - Random sampling found no feasible ω in ~15 min because the feasible set is thin. A1a already supplies feasible ω,
    so by the registered rule the relaxation is **inconclusive** (it cannot yield a no-go). Sweep killed to free cores.
- **Registered reading.** Neither registered branch applies:
  - not "evidence of no-go", because G* ≥ 0.25;
  - not "counterexample", because the joint fit is < 0.25.
- **Descriptive reading** (relaxation: S and tensor ω held fixed while spinor ω moves):
  - The isotropic-null spinor layout itself fits the gap rule.
  - It cannot be interleaved with the U1 tensor layout at gaps ≥ 0.25. The tension is **cross-sector crowding**, not
    an intra-spinor obstruction.
  - This is consistent with R2 (F52): the joint runs stalled through gap collapse.
  - Not a proof: in the real coin, S and the tensor ω move with the spinor ω.

## I1 results (descriptive; 13 Dec 22:43 – 14 Dec 02:47 UTC)
- **Script:** `experiments/i1_inverse.py`. Ran as registered in PREREG_D6_step6 (seeds 7000–7009, LM, maxit 300,
  finite-difference Jacobian, 3 parallel).
- **Residuals:**
  - λ_c: the even c₂ along ẑ (R3′ showed λ is isotropic).
  - b_c: from the odd c₃ along ẑ and (111), using Cauchy `band_coeffs` (r = 0.02, M = 16).
  - Gap rule: penalty 10·max(0, 0.25 − gap).
- **Disclosed limits:** b is fitted from 2 directions, not DIRS26; the LM history was not saved.
- **Result: null.** 10/10 seeds hit maxit with the min gap pinned at the 0.25 wall.
  - max|λ| ranges 2.1e−3 (seed 7008) to 4.6e−2.
  - max|b| ranges 2.6e−3 to 3.7e−2.
  - No start came near 1e−8, so the DIRS26 verification and the speed-spread gate were not reached.
- **Pattern:** the same wall-pinned stall as R2's guarded runs (F52). It fits the A1 cross-sector crowding reading.
