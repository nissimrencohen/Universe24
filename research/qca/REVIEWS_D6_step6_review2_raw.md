# Review 2 of D6 round 6 (R2 implementation note 1): reviewer's report

Fresh-context reviewer, 13 Dec. Recorded as returned, lightly formatted. The reviewer's check scripts lived in the
session scratchpad and are not part of the repository.

## 1. Formula: correct
- With λ = e^{−iω}, second-order perturbation theory gives ω₂ = Σ_{c′≠c} ½cot((ω_c−ω_c′)/2)⟨K P_c′ K⟩.
- The K²/2 term of e^{−iK} cancels exactly against −ω₁²/2. Intra-cluster first-order mixing only enters at O(k³).
- In the degenerate case, P₊ K P₋ = 0 inside the cluster, so the eigenvalues of P_± M P_± are correct.
- Checked numerically on coin 0 for every kind (Weyl, T ±1/0, G3/2 pairs). It matches a 4-point even-polynomial fit
  (t = 1e−3 to 8e−3) to ≤ 3e−9. The note's check covered only the E1/2 bands.
- Exact identity, worth adding as a control: Σ_c tr M_c = 0, because cot is antisymmetric. It holds per sector too.
  Checked to 4e−16.

## 2. Count wrong; the aggregate hides the binding constraint (MUST-FIX)
- The model splits into two sectors that never couple. K commutes with the central element, so U(k) = U_spinor(k) ⊕
  U_tensor(k) for all k. The measured coupling between sectors is 2e−15.
  - Second-order conditions only see quasi-energy differences within a sector. So there are two irrelevant phases, not
    one, and 35 free directions, not 36.
  - The aggregate "≤ 28 vs 36" should be replaced by a count per sector.
- G3/2 gives 3 conditions per cluster, not 4. The covariant M-space has dimension 4, but one combination is invisible to
  P_± M P_±. Checked on DIRS26 plus generic directions. Weyl gives 1 and T gives 2, as the note says. The correct total is
  ≤ 24.
- Spinor sector (all 24 spinor bands are cone bands):
  - 4 + 12 = 16 conditions.
  - The sector trace identity makes the attainable set a 15-dimensional hyperplane.
  - The parameters that can act are at most 7 quasi-energy differences + 8 basis directions + c = 16.
  - Measured rank on the U1 tangent: 13 at both coins, with a clean singular-value gap.
  - So locally the spinor system is over-determined by about 2 (INFERRED).
- Tensor sector: 8 conditions, tangent rank 8, so locally solvable.
- The note's step-1 test "r₂ > tangent dimension" can never fire, since rank is at most the tangent dimension.
  - Replace it with: generic tangent rank per sector compared with the attainable dimension (15 spinor, 8 tensor).
  - Sample many U1 points (random walks along U1) to establish the generic rank, not just 2 coins.
  - State in advance that LM failure is expected and is not bar (a).
  - Bar (a) still needs an analytic argument that 0 lies outside a set of dimension ≤ 13. Leads: residuals are linear in
    the cot vector for fixed basis data, and the 3 invisible spinor directions should be identified.

## 3. Band selection fair, but say why
- The flat and quadratic bands are not massless, so excluding them is the generous reading. It should be justified.
- Requiring them too would make the answer trivially negative.
  - For a T cone cluster, a₀ = α − 2q while a_± = α + q, so nulling all three forces M = 0.
  - The tensor sector would then have about 23 conditions against about 20 parameters.
- Also state that symmetry gives a₊ = a₋ for Weyl and T bands. So R2 mostly nulls a common-mode βk² (particle–hole
  asymmetry), not anisotropy.

## 4. FD certification would wrongly fail a true solution (MUST-FIX)
- Truncation: Richardson at t = 1e−2 and 2e−2 differs from the analytic value by up to 1.2e−7 (median 6e−10) on coin 0.
  That is above the 1e−8 bar even when a is known exactly.
  - Fix: use t of about 1e−3 to 8e−3 with an even-polynomial or multi-level Richardson fit, or a Cauchy contour integral.
- Branch mis-assignment: at a G3/2 solution both pair members have a = 0, so they split only at t³. That t³ term flips
  order under t → −t, so `fd_coeffs`' sort-and-pair matches the wrong branches.
  - The result is a ± (d₁−d₂)t/2, an O(t) error that Richardson cannot remove.
  - Fix: certify the pair sum, plus the 2×2 effective block obtained by compressing U(t) with the spectral projector of
    the pair, in the fixed P_±(k̂) basis.
- Small bugs:
  - `np.round(e, 9)` can split a degenerate slope into two entries and duplicate values.
  - The solver uses `SOLVE_DIRS` (7 directions), but the note says DIRS26.

## 5. Confounds, controls, novelty
- Gaps: both U1 coins have every gap pinned at 0.25 (min gap 0.2500000013).
  - Re-space to the interior first (allowed by F47). Then report the active gap constraints at any solution, and treat a
    gap below 0.25 as a fail.
  - The 0.25 rule between spinor and tensor clusters is physically irrelevant, since the sectors are exactly decoupled.
    Keep it, but disclose this.
- Trivial solutions: c is held at or above 0.05.
  - Report |a|/c and the crossover scale c/|a|, and flag any solution sitting at the c floor.
  - Clusters cannot merge under the gap rule.
- Controls to add:
  - Σ a_b = 0 in total and per sector;
  - formula against FD for T and G3/2 bands;
  - the rank test at many U1 points, and its sensitivity to the FD step and threshold.
- Novelty: the D'Ariano–Perinotti Weyl QCA is automatically free of k² terms, because it is SU(2)-valued with
  ω(−t) = −ω(t). So success would only match the literature's default (Lorentz violation starting at O(k³)), with κ₁
  unchanged.
  - It would be a feasibility result internal to this model, not new physics. The note should say so.

## Required vs suggested
- Must-fix:
  - the count per sector (24 rather than 28; spinor 16 against 13 measured);
  - replace the void rank test;
  - FD truncation;
  - G3/2 branch pairing;
  - state what would satisfy bar (a).
- Suggested:
  - the trace-identity control;
  - interior re-spacing;
  - report |a|/c;
  - fix the DIRS mismatch;
  - a novelty caveat.
