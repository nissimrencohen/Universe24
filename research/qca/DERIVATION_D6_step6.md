# D6 round 6, R4: the Dirac block of the 2O-covariant QCA (Universe24-Q, SEPARATE LAW)

Pre-registration: `qca/PREREG_D6_step6.md`, Addendum A4 (cdcce86). Code: `experiments/e18_dirac_mass.py` (registered
test) and `experiments/e18_dirac_scaling.py` (descriptive, post hoc). Outputs: `runs/E18_dirac_mass/`.

**Registered verdict: R4 is NOT significant.** Part 1 of the bar (the written derivation, below) is met. Part 2 (the
numerical bar: relative error ≤ 1e−3 over k ∈ [m/10, 10m] at m ∈ {1e−3, 1e−2}) **fails** on all three coins at
m = 1e−2 and on two of three at m = 1e−3. The derivation is a leading-order statement. The registered window reaches
k = 10m = 0.1, where the neglected O(k²/Δ) and O(mk) terms are larger than 1e−3. The bar is kept as registered; the
descriptive section below shows where the error comes from.

## 1. Setup (VERIFIED facts used)

- One step is U(k) = P_T D(k) C. Here D(k) = diag exp(−i k·n_g) over the 48 slots, and n_g ∈ {±e_i}.
- Write U(k) = D′(k) U₀, with U₀ = P_T C and D′(k) = P_T D(k) P_T⁻¹ = exp(−i k·N′). N′ is diagonal with entries
  N′_h = n_{hT⁻¹}.
- Covariance: C commutes with the left-regular action L_q of 2O, for every q. P_T is a right translation, so it also
  commutes with every L_q, and so does U₀. Hence U₀ = ⊕_ρ 1_{d_ρ} ⊗ W_ρ, with W_ρ ∈ U(d_ρ) arbitrary (F47).
- The isotypic projector P_ρ is fixed by the group alone, independent of the coin.
- The 2O irrep E1/2 has d = 2 and appears twice in the regular representation. Its isotypic space is
  V = ℂ²(spin) ⊗ ℂ²(multiplicity), which is 4-dimensional. The operators commuting with L on V are 1 ⊗ M₂(ℂ), spanned by
  P = P_ρ and the multiplicity Paulis τ_x, τ_y, τ_z.

## 2. Block reduction

- Let W_ρ have eigenphases ω̄ ± m. Write δ = 2m for the splitting and take the axis n̂ in multiplicity space. Then
  U₀|_V = e^{−iω̄} exp(−i m n̂·τ).
- Let Δ be the quasi-energy distance from ω̄ to every other cluster. Assume m, |k| ≪ Δ.
- Quasi-degenerate (Schrieffer–Wolff) reduction of U(k) = e^{−i k·N′} U₀ to V gives the block Floquet Hamiltonian

  H_V(k) = ω̄ + m n̂·τ + P(k·N′)P + O(m|k|) + O(k²/Δ).

- The O(m|k|) term is the Baker–Campbell–Hausdorff commutator of k·N′ with the block part of H₀. The O(k²/Δ) term is
  the second-order virtual coupling to the other clusters.

## 3. The first-order block operator is σ ⊗ (1/3) â·τ

- **(a) Wigner–Eckart.** Σ_h n_h = 0 and conjugation by L_q rotates the n's, so N′ is a vector operator (T1) under 2O
  (`experiments/e17_sumrule_check.py`, ALL ASSERTIONS PASS).
  - For E1/2, T1 appears once in ρ ⊗ ρ*, spanned by the spin matrices σ_i.
  - So P N′_i P = σ_i ⊗ A for one Hermitian 2×2 matrix A on the multiplicity space, the same A for every i.
- **(b) Sum rule (F42, PROVED in `qca/SUMRULE_PROOF.md`).** tr A = 0, so A = λ â·τ with λ ≥ 0.
- **(c) Block spectrum (F47, exact).** The spectrum of P N′_z P on the E1/2 isotypic space is {±1/3, ±1/3}.
  - spec(σ_z ⊗ A) = {±a₁, ±a₂}, so |a₁| = |a₂| = 1/3. Together with tr A = 0 this gives **λ = 1/3**.
  - This is a group constant: it does not depend on the coin.
  - Numerical check, all 12 constructed coins: the quadratic form f(n) = ‖Q_n N′_z Q_n‖²_F, with Q_n = (P + n·τ)/2, has
    eigenvalues {0, 0, 2/9}. That is rank one with top value 2λ² = 2/9, as (a)–(c) require. Without the sum rule, A would
    have a trace part and f would not be rank one.

## 4. The Dirac form

- To leading order: H_V − ω̄ = m (1 ⊗ n̂·τ) + (1/3) Σ_i k_i (σ_i ⊗ â·τ).
- Let cos φ = n̂·â. Squaring, with {n̂·τ, â·τ} = 2 cos φ:

  (H_V − ω̄)² = m² + k²/9 + (2m/3) cos φ (k·σ),

  so E² = (m ± (cos φ/3)|k|)² + (sin²φ/9) k².
- **Mass point, φ = π/2 (n̂ ⊥ â).** Set β = 1 ⊗ n̂·τ and α_i = σ_i ⊗ â·τ. All four square to 1 and pairwise
  anticommute, so H_V − ω̄ = c α·k + m β, with **c = 1/3** and **m = δ/2**: the standard Dirac Hamiltonian in the
  4-dimensional Dirac representation.
  - Spin is carried by the 2O irrep E1/2.
  - The particle/antiparticle (chirality) doublet is carried by the multiplicity space.
  - Neither is put in by hand: both come from the regular representation of 2O.
- **Identifications.**
  - c = 1/3 (a group constant);
  - m = δ/2, which is free, because the quasi-energies are free (F47);
  - φ = the angle between the coin's axis n̂ in multiplicity space and the group-fixed axis â.
- **The cluster slope** (k ≪ m) is s = c cos φ. A pure mass needs exactly **one real condition per spinor irrep**, s = 0.
- The same argument applies to **E5/2** (block spectrum also ±1/3, T1 multiplicity 1), so every coin has two Dirac blocks.
  It does not apply to G3/2: T1 multiplicity 2, block spectrum ±2/3 and 0, anisotropic (F48).
- **Check of the slope numerically.** The cluster slope s of the constructed coins (`slope_check`) is
  2.5e−15 (φ = π/2), 0.333333333333 (φ = 0) and 0.235702260396 (φ = π/4). The predictions are 0, 1/3 and 1/(3√2).

## 5. Registered numerical test (`e18_dirac_mass.py`)

- **Construction.** The coins are built in closed form, with no optimizer:
  - seeds 4000–4002 supply the bases of the other 16 clusters;
  - the E1/2 pair is set at ω̄ = 0 ± m along n̂ at angle φ from â;
  - the other clusters are set at equal spacing 2π/17.
- **Checks.** Covariance 8e−15 to 4e−14; unitarity 7e−15 to 4e−14.
- **Test.** 21 values of k in [m/10, 10m] × 4 directions. The four bands nearest ω̄ are compared with the predicted E².

| seed | m | case | max rel err (bar 1e−3) | at k = m/10 | at k = m | at k = 10m |
|---|---|---|---|---|---|---|
| 4000 | 1e−3 | mass | 3.49e−3 | 1.5e−6 | 1.5e−4 | 3.5e−3 |
| 4000 | 1e−2 | mass | 3.79e−2 | 1.5e−5 | 1.6e−3 | 3.8e−2 |
| 4001 | 1e−3 | mass | 1.53e−2 | 3.9e−6 | 4.2e−4 | 1.5e−2 |
| 4001 | 1e−2 | mass | 1.53e−1 | 3.8e−5 | 4.1e−3 | 1.5e−1 |
| 4002 | 1e−3 | mass | 1.24e−3 | 7.1e−7 | 6.8e−5 | 1.2e−3 |
| 4002 | 1e−2 | mass | 1.35e−2 | 7.3e−6 | 7.0e−4 | 1.4e−2 |

- **Registered result: FAIL.** No mass coin meets 1e−3 over the full window.
- **Controls (s ≠ 0, m = 1e−2).**
  - The bands follow their own φ form to the same accuracy as the mass coins: φ = 0 gives 2.3e−2, 1.2e−1, 5.5e−3, and
    φ = π/4 gives 2.9e−2, 1.3e−1, 7.1e−3.
  - Against the mass-gap formula they are off by 1.00–1.05 (φ = 0) and 0.71–0.75 (φ = π/4).
  - So the φ-dependence is resolved: a control coin does **not** look like a mass gap.

## 6. Descriptive: where the error comes from (post hoc, `e18_dirac_scaling.py`; does not change the verdict)

- **Continuum scaling.** At fixed x = k/m, the relative error is **linear in m** over m = 1e−4 → 1e−3 → 1e−2, for all
  three coins and every x. For example, coin 4000 at x = 10 gives 3.46e−4 → 3.49e−3 → 3.79e−2.
  - This is the scaling expected from the O(m|k|) and O(k²/Δ) terms of section 2.
  - So in the limit m → 0 at fixed k/m, the spectrum converges to E² = m² + k²/9 with corrections O(m) in lattice units.
  - At m = 1e−4 the error over the full registered window is ≤ 1.5e−3 (coin 4001) and ≤ 3.5e−4 (coins 4000, 4002).
  - The registered bar fixed m ∈ {1e−3, 1e−2}, so this does not rescue it.
- **Isotropic common-mode shift.** The pair centre moves as (ω₊ + ω₋)/2 = β k². β is the same in all 4 directions to
  4 digits, coin-dependent and independent of m: β = 0.0107 (4000), −0.171 (4001), −0.0064 (4002).
  - This is a non-relativistic band-centre (kinetic) term from the other clusters, the O(k²/Δ) piece.
  - Removing it (testing the half-splitting) reduces the error, by up to 9× on coin 4001. A residual O(mk) and O(k²)
    splitting correction remains.
  - Reading (INFERRED): getting the registered window at m = 1e−2 would need β ≈ 0, which is part of round-6 R2
    (second-order nulling).

## 7. Novelty and limits (DOCUMENTED / INFERRED)

- **Known in the literature.** Dirac automata reproduce E² = m² + c²k² at small k:
  - D'Ariano–Perinotti 2014 (BCC lattice);
  - Bisio–D'Ariano–Tosini 2015.
  There, the Dirac structure is part of the automaton's design.
- **What is specific here.**
  - The 2O covariance of the owner's 48-slot node forces it. The regular representation contains the E1/2 and E5/2
    spinors each with multiplicity 2, and the multiplicity doublet becomes the Dirac particle/antiparticle space.
  - The sum rule fixes the off-diagonal (chiral) coupling.
  - c = 1/3 is a group constant. The mass is one free quasi-energy splitting plus one angle condition.
- **What it is not.**
  - Not a derivation of Lorentz invariance: the other 40 states do not share c (F43, F44).
  - Not interacting matter.
  - Not a statement about the Engine.
- **Doubling and chirality** (each coin has two Dirac blocks, E1/2 and E5/2, and U(k + π(1,1,1)) = −U(k)) are left to R5.

---

# R2: second order. The isotropic part is a log-gas equilibrium (DERIVED + VERIFIED)

Pre-registration: `qca/PREREG_D6_step6.md`, A2 and R2 implementation notes 1–3. Reviews: `qca/REVIEWS_D6_step6.md`
(review 2). Code: `experiments/e19_second_order.py`.

**Setup.** The k² coefficient of band b of cluster c is ⟨b|M_c(k̂)|b⟩, with

  M_c(k̂) = Σ_{c′≠c} ½ cot((ω_c − ω_c′)/2) P_c K P_c′ K P_c,  K = k̂·N′.

- Review 2 confirmed this formula. It matches finite differences to about 1e−9 on every band kind of the U1 coins.
- Clusters in different sectors (spinor and tensor, split by the central element) do not couple.

**Lemma (trace part).**
- tr M_c(k) is an O-invariant quadratic form, hence λ_c|k|². Here λ_c = Σ_{c′} ½ cot((ω_c − ω_c′)/2) S_{cc′}, with
  S_{cc′} = tr(P_c N′_z P_c′ N′_z) = ‖P_c N′_z P_c′‖² ≥ 0.
- Define, within one sector, the log-gas energy E(ω) = Σ_{c<c′} S_{cc′} log|sin((ω_c − ω_c′)/2)|. Then
  **∂E/∂ω_c = λ_c exactly.**
- E ≤ 0. It is continuous and tends to −∞ when two coupled clusters collide. log|sin(x/2)| is concave on (0, 2π), so E is
  concave in each cell of fixed cyclic order.
- So E attains a maximum in the interior of each cell, and there **λ_c = 0 for every cluster of the sector at once**.
  The bases, and hence the first-order U1 conditions, are untouched, because the quasi-energies are free (F47).
- **Consequence.** On any U1 coin, the whole isotropic (trace) part of the second-order dispersion can be removed by
  placing the k=0 quasi-energies at the log-gas equilibrium.
  - This covers both Weyl (E1/2, E5/2) bands completely, since there M_c = λ_c·1.
  - It covers the common-mode band-centre shift βk² that dominated the R4 error (section 6 above).
  - The 0.25 gap rule is **not** guaranteed: the equilibrium of coin U1_0's spinor sector has a minimum gap of 0.093.
- **Verified:** gradient ascent on E from both U1 coins, both sectors, reaches max|λ_c| ≤ 1e−13. The row sums of S match
  2/3 − 2c² (Weyl) and 4/3 − 4c² (G3/2), as tr(P_c N′_z²) = d_c/3 requires.
- **Physical reading (INFERRED).**
  - The k=0 clusters behave like charges on the quasi-energy circle that repel through their N′ couplings.
  - Particle–hole symmetry of every massless band at order k² is the force-balance condition.
  - Whatever obstruction R2 has must sit in the **anisotropic** second-order terms: the G3/2 doubled-Weyl blocks (spinor
    sector) and the T helicity bands (tensor sector).

---

# R5: doubling and chirality (DESCRIPTIVE; `experiments/e20_chirality.py`, 10 generic coins, seeds 4000–4009)

- **3D winding (PROVED).** U(k) = e^{−ik·N′} U₀ with N′ diagonal. The winding number is additive and vanishes for the
  constant U₀. Each diagonal entry of e^{−ik·N′} depends on k only through the single 1-form n_h·dk, and that 1-form
  wedged with itself is zero. So **W₃[U] = 0 for every coin**.
  - In the Higashikawa–Nakagawa–Ueda accounting, the step has no Floquet chiral anomaly: chirality must balance as in a
    static lattice (Nielsen–Ninomiya).
- **Exact doubling (VERIFIED to 1.6e−16).** U(k + π(1,1,1)) = −U(k). Every k=0 node has a copy at π(1,1,1), shifted
  by π in quasi-energy, with the same charges.
- **Charges of the k=0 nodes.** These are the Berry monopole charges (FHS Chern numbers) of the top first-order band of
  each cluster. Two degenerate clusters per coin (A1, A2) are excluded.
  - **E1/2 and E5/2: always (+1, −1)** in 10/10 coins. This is PROVED by the sum rule: the two clusters have opposite
    slopes s and −s, hence opposite chirality. So each Dirac block of R4 is chirally balanced; the doubler is the other
    multiplicity copy.
  - **G3/2: (±3, ±3, ∓3, ∓3)**, net 0 in 10/10 (VERIFIED, not proved).
  - **T1 and T2: three clusters with charge ±2 each**, so the net charge per irrep is ±2. An odd count can never balance.
    The tensor sector net is 0 in 7/10 coins and ±4 in 3/10.
- **Reading (INFERRED).**
  - The spinor sector is chirally balanced at k=0 by symmetry: no doublers are needed elsewhere for it.
  - The tensor sector is not, per irrep. Given W₃ = 0, compensating band touchings must exist at k ≠ 0 (not located
    here).
  - Neither statement is about the Engine.
