# Sum rule for first-order couplings in covariant Universe24-Q coins: proof

**Status: proved.** The only inputs are three exact, coin-independent facts about the group, checked by
`experiments/e17_sumrule_check.py`. This replaces the INFERRED tag on F-step-4 and on the round-5 no-go, which had been
based on 200 coins. Written 2026-12-13, in response to the round-5 review. The scope is the SEPARATE law Universe24-Q
(D6, interpretation B), not the Engine.

## Setting

- G = 2O, order 48. The single-particle space ℂ^48 has basis |g⟩, and L_q|g⟩ = |qg⟩ is the left action.
- A covariant coin C commutes with every L_q. The turn P_T|g⟩ = |gT⟩ is a right multiplication, so it also commutes
  with every L_q.
- Hence U(0) = P_T C commutes with the left action.
- At k = 0, dU/dk_i = −i N'_i U, with N'_i = diag(n_{hT⁻¹})_i. The first-order generator of a k=0 cluster with
  projector Q is Q(k·N')Q (step-4 V5, verified).

## Exact facts

1. Σ_h N'_h = 0. The geometry vectors sum to zero over the group.
2. L_q N'_i L_q† = Σ_j R(q)_{ji} N'_j, where R is the rotation representation with the T1 character. So N' is a
   vector (T1) operator for the left action.
3. The multiplicity of T1 in ρ⊗ρ* is:
   - 1 for E1/2, E5/2, T1 and T2;
   - 2 for G3/2;
   - 0 for A1, A2 and E.

## Proof

**Step 1: decomposition into isotypic blocks.** Fix an irrep ρ of dimension d.
- In the left-regular representation, the isotypic block of ρ is ℂ^{d²} ≅ ρ ⊗ M, with M ≅ ℂ^d a multiplicity space.
- The left group algebra acts on the block as End(ρ) ⊗ 1, the full matrix algebra on the first factor.
- U(0) commutes with the left action, so on the block U(0) = 1 ⊗ W_ρ for a d×d unitary W_ρ.
- A k=0 cluster of irrep ρ with a non-degenerate W_ρ eigenvalue is ρ ⊗ |m_j⟩, where the m_j are orthonormal eigenvectors
  of W_ρ. There are d such clusters, and their projectors are Q_j = 1 ⊗ |m_j⟩⟨m_j|. These are the "d clusters per irrep"
  seen in step 4.

**Step 2: Wigner–Eckart.** Q_j commutes with L, so Q_j N'_i Q_j is a T1 operator on the cluster ρ ⊗ |m_j⟩ ≅ ρ.
- Let μ be the multiplicity of T1 in ρ⊗ρ*. Fix μ linearly independent T1 operators V^α_i ∈ End(ρ), with α = 1…μ.
- Then Q_j N'_i Q_j = Σ_α s_j^α (V^α_i ⊗ |m_j⟩⟨m_j|).
- The reference V^α is common to all d clusters, because it acts on the ρ factor only. The phase of m_j drops out.
- The signed couplings s_j^α are therefore well defined relative to one frame.

**Step 3: the trace identity.** Let X = V^{β}_i† ⊗ 1. It lies in the left group algebra, so X = Σ_g f(g) L_g restricted
to the block.
- tr(N'_i L_g P_ρ) = Σ_h N'_{h,i} ⟨h|L_g P_ρ|h⟩.
- With P_ρ = (d/48) Σ_q χ_ρ(q)* L_q, we get ⟨h|L_g P_ρ|h⟩ = (d/48) χ_ρ(g⁻¹)*, which does not depend on h.
- By fact 1, tr(N'_i X P_ρ) = 0 for every X in the left algebra.
- X is block-diagonal over the clusters, so this trace equals Σ_j Σ_α s_j^α tr(V^α_i V^β_i†).
- Summed over i, the Gram matrix K_αβ = Σ_i tr(V^α_i V^β_i†) is positive definite, because the V^α are linearly
  independent T1 operators. Summing the identity over i gives Σ_α (Σ_j s_j^α) K_αβ = 0.
  (Schur orthogonality also gives tr(V^α_i V^β_j†) = δ_ij K_αβ / 3, so the identity holds at fixed i too.)
- **Hence Σ_j s_j^α = 0 for every α.** ∎

## Corollaries (exact, for every covariant coin with non-degenerate k=0 clusters)

Scope:
- The proof needs W_ρ to be non-degenerate and clusters of different irreps not to merge at k = 0. The 0.25 gap rule of E17
  guarantees both.
- If W_ρ is degenerate, the merged cluster holds several copies of ρ and the speed corollaries below need not hold. Only
  the summed trace identity survives.
- The existence and position of the G3/2 "doubled-Weyl" isotropic line (H1² = c²I) are not proved here. They come from
  numerics (step 4, F38), and the feasibility of U1 depends on them.

- **A1, A2, E (μ = 0):** the first-order splitting vanishes identically. These species are always quadratic
  (massive-like) at k = 0. No tuning can make them linear at first order.
- **E1/2, E5/2 (μ = 1, d = 2):** s₁ = −s₂. The two Weyl species of an irrep always have equal speed and opposite
  chirality (Chern ±1). This proves step 4's observation of a massless Dirac pair with an axial offset.
- **T1, T2 (μ = 1, d = 3):** s₁ + s₂ + s₃ = 0. Three equal nonzero speeds are impossible: three numbers of modulus c that
  sum to zero would need an even count. **U0 is impossible, so H5-nogo is a theorem.** The numerical U0 run becomes a
  consistency check of the code. The richest pattern with equal speeds is (c, −c, 0).
- **G3/2 (μ = 2, d = 4):** Σ_j s⃗_j = 0 for the four 2-vector couplings.
- Equal speeds for all 14 linear species are therefore impossible. The maximal universal configuration is the U1 pattern
  (12 of 14 linear species, with two T clusters at zero slope). Under U1, A1, A2 and E (4 clusters, 6 states) stay
  quadratic in any case.

## Relation to step 4

The measured residuals were E1/2 1.2e−13, E5/2 1.2e−12, T1 5e−13, T2 3e−13, and 5.5e−15 for the G3/2 vector sum, over
200 coins. They are consistent with exact zero.
