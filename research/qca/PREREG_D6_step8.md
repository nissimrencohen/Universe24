# Pre-registration D6 step 8 (round 8): R4′, T-nodes, then own ideas — 14 Dec 2026, ~10:55 UTC, before any run

Queue (the user's 10:42 instruction, relayed: keep the cloud always running):
- R4′ Dirac re-check;
- locate the tensor nodes of R2;
- then own ideas.

The local PC owns P1, L2, #5 and #3-4D. This is the separate law Universe24-Q; the Engine is untouched.

## R4′: Dirac mass with explicit second-order lattice terms (re-check of F49)
- **Why.** F49 failed its 1e−3 bar, but the error is linear in m at fixed k/m (E18b). The common-mode shift β k² is
  isotropic and coin-dependent (0.011, −0.171, −0.006). The pair half-splitting also deviates (2.9e−3 to 5.4e−2 at
  k = 10m). This suggests standard second-order terms, not a failure of the Dirac form.
- **Model M2 (written now).** Let ε = ω − ω̄ for the 4 E1/2 bands. Then
  ε±(k) = β k² ± sqrt((m + μ k²)² + v² k²).
  - β is the common mode; μ is a Wilson-type momentum-dependent mass; v is the speed.
  - β, μ and v are isotropic constants per coin (anisotropy enters at O(k³), F53).
- **Procedure.**
  - Same closed-form coins as R4 (`e18_dirac_mass.build`, seeds 4000–4002, φ = π/2), the same 4 DIRS and the same
    21-point k grid.
  - **Fit** β, μ, v by least squares on m = 1e−3 data only, k ∈ [m/10, 10m], all 4 DIRS, all 4 bands.
  - **Predict** with no refit at m = 1e−2 (out of sample) and at m = 1e−4.
- **Bar (all must hold on all 3 coins):**
  1. |v − 1/3| ≤ 1e−6;
  2. in-sample max relative error of ε² ≤ 1e−4 at m = 1e−3 (R4's bar was 1e−3 without terms; we ask 10× tighter
     with 2 fitted terms);
  3. out-of-sample error ≤ 1e−3 at m = 1e−2 and ≤ 1e−4 at m = 1e−4;
  4. fitting β and μ separately per direction gives values that agree to ≤ 1e−3 relative (isotropy).
- **Control.**
  - Model M0 (β = μ = 0, v = 1/3) must reproduce R4's failure (error ≥ 1e−3 at m = 1e−2 on ≥ 1 coin).
  - Model M1 (β only) is reported as well, to show whether μ is needed.
  - φ = 0 coins: M2 fitted to them must fail bar 2 (they are not massive Dirac).
- **Meaning if passed.** The spinor block is Dirac to second order with standard lattice terms: a common-mode drift
  and a Wilson-type mass running. This corrects F49's reading from "bar failed" to "Dirac with O(k²) lattice terms".
  It is a re-check, not a new physics claim, and does not change the main conclusion.
  Novelty: Wilson-like terms are textbook (lattice fermions).
- **Fail** if any bar fails. Report which.

## T-nodes (descriptive): where are R2's 9 exact tensor-nulling solutions?
- **Points:** lm_tensor {0, 4, 6, 8, 10, 12, 14, 16, 18}, with u1_residual ≤ 1e−10 and second_max_tensor ≤ 1e−10.
- **Report per point:**
  - c;
  - the 18 quasi-energies up to global shift, sorted and as cyclic gaps;
  - invariants: spectra of S_T (tensor) and S_spinor, and min gaps;
  - the dimension of the solution set = U1-tangent dim − tensor second-order rank (from `e19.tangent_rank`, two step
    sizes);
  - pairwise distances between points in invariant space.
- **Questions:**
  - one node up to symmetry, or several?
  - isolated, or on a manifold (and of what dimension)?
  - where on it is the joint 18-cluster gap (A1) largest?
- No bar. Low cost.

## Own ideas
To be proposed after these two items, and pre-registered here before any run.
