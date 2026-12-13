# Referee review: PREREG_D6_step6.md (fresh context, before work starts)

Checks I ran (single-thread, each under 1 min; scratch script `g32.py` in the scratchpad):
- block spectra of P_ρ N'_k P_ρ;
- the G3/2 doubled-Weyl ×4 feasibility as a function of c;
- one near-degenerate re-spacing of coin 4000.

## 1. Main correction: SCHUR_HORN_NOTE's verdict depends on the regime (must fix)

The algebra in the note is right:
- C_ρ, and so W_ρ, is arbitrary.
- Schur–Horn holds for μ=1.
- max cluster speed = max|μ(A)|·max|λ(V)| = top eigenvalue of the block. I reproduced ±1/3, ±1/2 (×2, rest 0) and ±2/3 (×4).

The verdict "fixed at 1/3 is false" is wrong as a statement about the law.
- s_j is the slope for k ≪ Δω_intra.
- In the window Δω_intra ≪ |k| ≪ Δω_inter, the effective generator is the whole block V·k ⊗ A. Its spectrum does not depend on the coin.
- Test: coin 4000 (cluster slope 0.3006), E1/2 pair re-spaced to Δω = 1e−3, others ≥ 0.6 away. All four spinor bands move at 0.332–0.333 for k = 5e−3 to 1e−2.
- F47 makes the quasi-energies free, so this window is reachable.
- The window gives coin-independent speeds of 1/3 (Weyl) and 1/2 (spin-1). G3/2 is anisotropic: max eigenvalue 0.667 on the axis, 0.608 on the face diagonal, 0.577 on the body diagonal.

The same structure settles the relayed mass-gap claim, which the note left unassessed.
- E1/2 block: H = ω̄ + mτ_z + c σ·k (cosφ τ_z + sinφ τ_x), with c = 1/3, m = Δω/2 and s = c·cosφ.
- So E = ω̄ ± √(m² + c²k² ± 2mck·cosφ).
- A massive Dirac fermion needs exactly one real condition per spinor irrep, s = 0, which is inside the permutohedron. The mass is then free.
- So "one tuning condition" looks correct. F39's "axial offset, not mass" is one end of a one-parameter family.
- Inter-irrep mixing corrects this at O(k/Δω_inter); that should be derived.

## 2. R1 is mostly implied already (must fix)

- The upper bound c ≤ 1/3 is F47's Weyl bound.
- G3/2 numerics (16-parameter LM over the multiplicity basis, 3 restarts per c): residual 1e−14 at c = 0.30 and 2e−11 at 0.333, but 7e−3 at 0.3345 and 0.03–0.18 at 0.34–0.37. So g* ≈ 1/3.
- That makes c_max = 1/3, and "a proof no U1 exists above c_max" is already in hand.
- Closed forms for Weyl and spin-1 are one rotation angle each (s = (1/3)cos2θ).

Fix: count R1 as significant only with an exact g* (constructive lower bound plus proof of the upper bound), an explanation of why it equals the Weyl bound, and the U1′ value. Note that G3/2 (μ=2) is a joint-diagonal problem for two non-commuting matrices. No permutohedron or convexity theorem applies, so do not cite Schur–Horn for it. Otherwise demote R1 to descriptive.

## 3. R2 counting and bar (must fix)

- 18 quasi-energies include a global phase that does not change the dispersion, so 17.
- "37 − 18 = 19 basis directions" is 18 basis directions plus c.
- The E basis (2 parameters) has no first-order role.
- Only 6.44 of tr(N'_z²) = 16 lies inside the isotypic blocks. Second-order mixing is mostly between different irreps, and it enters as cot(Δω/2)-type unitary perturbation terms, not 1/Δω.
- Count the second-order conditions first by representation theory. The number of A1 in Sym²(T1)⊗End(ρ) gives about 1 per Weyl cluster, 3 per spin-1 and 4 per G3/2. That suggests nulling is underdetermined, not a no-go; please verify.
- The 10× bar is tied to third order. With F44's fit S ≈ 11.5k + 147k², removing every O(k²) term still gives κ₁% ≈ 8.2e−3 < 9e−3 if the cubic term stays.
- Better bar: exact nulling of all O(k²) band coefficients on the cone clusters, certified by finite differences, with κ₁% and the third-order floor reported descriptively.

## 4. R3(i) is trivially negative (must fix)

- D(k) is diagonal, so U(k) is a Laurent polynomial supported on the 6 vectors ±e_i. The BCC Weyl QCA uses 8 neighbours (in lattice coordinates ±e₁, ±e₂, ±e₃, ±(e₁+e₂+e₃)).
- U(k)J = J U_QCA(k) with injective J forces the supports to match, which is impossible under any GL(3,Z) relabelling.
- D'Ariano–Perinotti (2014) already show the simple cubic lattice hosts no 2-dimensional Weyl QCA under their axioms.
- Informative replacements:
  - equivalence up to O(kⁿ) with a k-dependent J(k);
  - U² on its FCC sublattice;
  - the mass question in §1.

## 5. Literature and novelty

- Multifold k·p (Mañes 2012; Bradlyn et al., Science 2016): the spin-1 and spin-3/2 cones and the two-parameter fourfold family with doubled-Weyl and spin-3/2 lines are known.
- Schur–Horn and majorization are standard in physics (quantum marginals, Nielsen's theorem), so applying them here is model-specific, not new.
- DP and Bisio et al. give closed-form dispersions, and R2 should be benchmarked against them. I could not confirm whether their O(k²) term vanishes; check before claiming any advantage.
- The block-window universality and the one-condition Dirac mass (§1) are the most interesting results, but they are also elementary.

## 6. Missing, better-value questions

- **Doubling and chirality budget.** Every |n_g| = 1, so D(π,π,π) = −1 and U(k+(π,π,π)) = −U(k). Every Γ node has an exact R twin, shifted by π, with the same couplings.
  - The charges at Γ need not cancel for T and G3/2. Spin-1 charges ±2 with signs (+,+,−) give net 2.
  - So compute the net chirality per quasi-energy gap and the 3D winding of U(k): Nielsen–Ninomiya against the Floquet anomaly (Higashikawa–Nakagawa–Ueda 2019).
- **Mass requirements per irrep.** Spin-1 and G3/2 analogues of s = 0. A1/A2/E are always quadratic.
- **A control:** compare against the classical shadow and generic coins, and report how wide the near-degenerate window is.

## Priorities

Must fix:
1. Correct the SCHUR_HORN_NOTE verdict and F47 wording; add the block-window regime.
2. Raise the R1 bar to exact g* and U1′, or demote R1.
3. Fix the R2 counts; replace the κ₁% 10× bar with exact second-order nulling.
4. Drop or reframe R3(i); make the Dirac-mass condition a registered question.

Nice to have: the chirality and doubling budget; per-irrep mass conditions; a DP dispersion benchmark.

**Recommendation: reframe.** The prereg's best questions are close to answered already, or answered trivially. The block-window and mass structure is the derivation target with the most value for the effort.
