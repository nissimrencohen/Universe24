# Schur–Horn structure of the first-order spectrum: assessment of the local session's claim (2026-12-13)

The claim was relayed by the lead from the local session ("research/local-massgap"). Its branch is **not** on the fork,
so the original derivation could not be read. This assessment is against Universe24-Q as defined in this repository.

> Claim, as relayed: "symmetry fixes the spin-1/2 pair's speed at exactly 1/3 for every covariant coin"; and "the same
> argument (Schur–Horn) may give round 5's Weyl and spin-1 parts on paper".

## Verdict (corrected 2026-12-13 after review; see "Correction: block regime" below)

- The mechanism holds and is stronger than SUMRULE_PROOF.md.
- "Fixed at exactly 1/3" is **false for the cluster slope**: at k much smaller than the quasi-energy splitting inside an
  irrep, 1/3 is only the maximum.
- It is **right in the block regime**: when that splitting is much smaller than k, which is much smaller than the gaps to
  other irreps, the spinor bands move at 1/3 for every coin.
- My first version called the claim refuted. That was wrong for the regime the claim most plausibly meant.

## Structure (PROVED; standard commutant argument plus Wigner–Eckart)

1. A covariant coin commutes with the left-regular action, so C = ⊕_ρ 1_ρ ⊗ C_ρ, with **C_ρ ∈ U(d_ρ) arbitrary**.
   - The parameter count is Σ d² = 48, exactly the dimension of the E17 coin family.
2. P_T is a right multiplication, so U(0) = ⊕_ρ 1 ⊗ W_ρ, with W_ρ = R_ρ(T) C_ρ.
   - W_ρ is also an arbitrary unitary, so its **eigenvalues** and its **eigenbasis** {m_j} are independent free data.
   - Eigenvalues: 18 k=0 quasi-energies in total.
   - Eigenbasis: a flag of dimension d² − d; 30 parameters in total.
3. By Wigner–Eckart (SUMRULE_PROOF.md, step 2), the first-order coupling of cluster j is s_j^α = ⟨m_j|A^α_ρ|m_j⟩. Here A^α_ρ
   is a **fixed, coin-independent** traceless Hermitian matrix on the multiplicity space.
   - The couplings depend only on the eigenbasis, never on the quasi-energies.
4. **Schur–Horn (for μ = 1).** The set of attainable coupling vectors (s_1, …, s_d) of an irrep is exactly the
   permutohedron: the convex hull of the permutations of spec(A_ρ).
   - The sum rule Σ_j s_j = 0 is only its trace condition.

## Numbers

Coin-independent spectrum of P_ρ N'_z P_ρ on each isotypic block. This equals the maximum attainable band speed.
Rationals were identified to 1e−6.

| Irrep | Block spectrum | Maximum speed | Measured over 200 step-4 coins |
|---|---|---|---|
| E1/2, E5/2 (Weyl) | ±1/3 | 1/3 | speeds 0.0024–0.328 (median 0.178), n = 400 per irrep |
| T1, T2 (spin-1) | ±1/2, 0 | 1/2 | 0.00007–0.479, n = 600 |
| G3/2 (μ = 2) | ±2/3, 0 | joint two-coupling set not yet derived | — |
| A1, A2, E | 0 | 0 (quadratic, F42) | — |

So the Weyl speed takes **every** value in [0, 1/3] as the coin varies. It equals 1/3 only when the eigenbasis of W_ρ
diagonalises A_ρ. A plausible reading of the claim is that the coin-independent block eigenvalue ±1/3 was taken for the
cluster speed.

## Consequences for round 5

- **U1 is feasible only for c ≤ 1/3** (the Weyl bound), with a further G3/2 condition not yet derived.
  - The spin-1 pattern (c, −c, 0) lies in the permutohedron of (1/2, 0, −1/2) iff c ≤ 1/2.
  - The E17 solutions have c = 0.115–0.208.
- The codimension count 12 lives entirely on the 30 eigenbasis parameters: 2 (Weyl) + 4 (spin-1) + 6 (G3/2).
- **The k=0 quasi-energies are free.** This is VERIFIED: re-spacing all 18 cluster frequencies of the certified U1 coin
  keeps it certified, and C' = P_T⁻¹ Σ_j e^{−iω'_j} Q_j stays covariant to 4e−15.
  - Equal spacing, min gap 0.349 = 2π/18 (the maximum possible): A − 1 = 1.2e−14.
  - Random spacing, min gap 0.001: A − 1 = 4.8e−13.
- **So F43's "gaps pinned at the 0.25 floor" is a solver artifact, not structure** (corrected in F47).
- Review C found 7 per-irrep shift directions that preserve the first-order equations. The full set of such directions is
  all 18 quasi-energies.

## Not assessed

- The local session's mass-gap statement ("needs only one tuning condition") could not be checked: the branch is not
  available, and it may concern a different model.
- In Universe24-Q the two Weyl clusters of an irrep have opposite couplings and independent quasi-energies (F39, F42).

## Correction: block regime (from review 1 of round 6; reproduced by us)

The cluster slope s_j describes only k ≪ the quasi-energy splitting δ inside the irrep. Those quasi-energies are free
(see above), so the opposite regime is reachable: δ ≪ k ≪ Δ_inter, the gaps to other irreps.
- In that regime the whole isotypic block acts together, with first-order generator P_ρ N' P_ρ.
- Its spectrum is coin-independent: speed 1/3 for E1/2 and E5/2, 1/2 for T1 and T2, isotropic.
- G3/2 is anisotropic: the reviewer measured 0.667 (axis), 0.608 (face) and 0.577 (body).

**VERIFIED by us.** On coin 4000, whose E1/2 cluster slope is 0.30, re-spacing the E1/2 pair to δ = 1e−3 (and to 0) gives
all four spinor bands |v| = 0.31–0.35 at k = 5e−3 to 1e−2.
- The values agree across the directions (1,0,0), (1,1,0), (1,1,1) and (1,2,3) to 1e−3.
- The scatter around 1/3 grows linearly in k: about ±6% at k = 0.01. INFERRED: this is second-order mixing with other
  irreps, which is not derived yet.

**DERIVED (review 1; to be checked in round 6, R4).** The E1/2 block is a Dirac Hamiltonian with c = 1/3, mass m = δ/2
and a chiral angle φ, where the cluster slope is s = c·cos φ.
- A massive Dirac fermion (pure mass) needs exactly one real condition per spinor irrep, s = 0. The mass δ/2 is free.
- This supports the local session's "one tuning condition".
- F39's "axial offset" is the other end of this one-parameter family.

**Exact identity.** Every n_g is a unit face vector ±e_i, so U(k + π(1,1,1)) = −U(k). Every node at Γ has a twin at R,
with quasi-energy shifted by π and the same couplings.
