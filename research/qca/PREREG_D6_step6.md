# D6 round 6: reverse engineering from the target (derivation track). Pre-registration

Written 2026-12-13, before any of the work below. SEPARATE LAW (Universe24-Q). The Engine is not touched.
- Context: round 5 is null for significance (F46). The structure is now known analytically: F42 sum rule; F47 Schur–Horn,
  free quasi-energies.
- Mode: derivation first, with numerics only as cross-checks. Cores are busy with the round-5 tail, so runs are
  single-thread and short.
- Every analytic statement is labelled PROVED or DERIVED (with the steps written out), and gets a numerical cross-check
  with the step-4/E17 code.

## Questions, and what counts as significant

**R1. Closed-form map of the first-order spectrum.**
- Questions:
  - the attainable joint set of the two G3/2 couplings (μ = 2), and where the doubled-Weyl line lies in it;
  - c_max, the largest shared speed for U1 and U1′;
  - a closed-form construction (no optimizer) of a U1 coin for any c in the feasible range.
- **Significant for R1 iff all of:**
  1. a closed-form U1 coin at three values of c passes the round-5 recertification (Addendum B2, note 5 tolerances);
  2. c_max is derived. A constructed coin at c_max − 1e−6 certifies. A proof shows that no U1 coin exists above c_max.
- Expected: c_max = min(1/3, g*), where g* comes from G3/2. This is not a criterion.

**R2. Second order by derivation: can the shared cone be extended?**
- Question: derive the O(k²) terms of the continued massless bands as explicit functions of the cluster bases and the 18
  free quasi-energies. They are particle–hole asymmetry plus anisotropy, from intra-cluster second-order terms and
  inter-cluster mixing ∝ 1/Δω.
- Then decide whether they can be nulled on the U1 set: count the independent second-order conditions and compare with
  the free parameters (18 quasi-energies plus the 37 − 18 = 19 remaining basis directions).
- **Significant for R2 iff either:**
  - (a) a proof, or an exact rank computation backed by the derivation, that second-order nulling on U1 is infeasible.
    This is a no-go for an extended cone in this family; or
  - (b) an explicit certified U1 coin whose κ₁% exceeds 9e−3, i.e. ≥ 10× the round-5 value.
    - Reaching κ₁% ≥ 0.05 would justify a new, separately pre-registered packet test. It would not be claimed here.
- A partial result, such as a reduced spread without the 10× gain, is reported as descriptive.

**R3. Do published QCA derivations embed in Universe24-Q?**
- Targets:
  - D'Ariano–Perinotti, "Derivation of the Dirac equation from principles of information processing" (PRA 90, 062106,
    2014): the 2-component Weyl QCA on the BCC lattice, and the 4-component Dirac QCA;
  - Bisio–D'Ariano–Perinotti on Lorentz covariance (PRA 94, 042120, 2016).
- Questions:
  - (i) **Exact embedding:** is there a covariant coin C and a k-independent isometry J: ℂ^m → ℂ^48 with U(k)J = J U_QCA(k)
    for all k? Or a proof that none exists, naming the blocking feature. Candidates: the label-diagonal shift with one
    displacement per label; the cubic, not BCC, neighbourhood; the fixed turn P_T; covariance.
  - (ii) **Long-wavelength embedding:** do the E1/2 clusters reproduce the Weyl QCA's first-order Hamiltonian, up to speed
    and frame? This is expected from F42/F47. Is there a Dirac mass term? That needs a k=0 coupling between opposite-
    chirality partners.
- **Significant for R3 iff either:**
  - (a) an explicit exact embedding, verified numerically to 1e−12 on a k-grid; or
  - (b) a proof of non-embedding that names the axiom, with a numerical check of the key step. One example would be: no
    nonzero subspace is invariant under all U(k).
- Result (ii) is descriptive.

## Controls and negatives

- Each derived formula is checked against the step-4 measurements: 200 coins of E15 speeds; E17 solutions.
- Each constructed coin goes through the unchanged round-5 recertification.
- Failed derivations, wrong guesses and negative answers are reported in full.

## Process

- A fresh-context reviewer critiques this pre-registration before work starts.
- A second fresh reviewer tries to break any result before it is called significant.
- Both reviews and the responses go to `qca/REVIEWS_D6_step6.md`.
- Outputs:
  - `qca/DERIVATION_D6_step6.md`;
  - small scripts `experiments/e18_*.py`, with outputs in `runs/E18_*`;
  - findings F48+.

## Addendum A: response to review 1 (2026-12-13, before any round-6 work)

Raw review: `qca/REVIEWS_D6_step6_review1_raw.md`. Summary and responses: `qca/REVIEWS_D6_step6.md`. All changes below are
made before any work.

**A1. R1 becomes descriptive.**
- c ≤ 1/3 is already F47's Weyl bound.
- The reviewer's numerics put the G3/2 doubled-Weyl limit at g* ≈ 1/3 (residual 2e−11 at 0.333 vs 7e−3 at 0.3345).
  The Weyl and spin-1 closed forms are one rotation angle each.
- R1 is significant only if an exact g* is proved in both directions, with an explanation of why it equals 1/3, and c_max
  for U1′ is also found. Otherwise R1 is reported as descriptive.
- G3/2 (μ = 2) is a joint-diagonal problem for two matrices, not a Schur–Horn problem.

**A2. R2 counts are corrected and the bar replaced.**
- Of the 18 quasi-energies, one is a global phase, so **17** affect the dispersion. The other free parameters are 18 basis
  directions plus c.
- Second-order mixing is mostly inter-irrep: 6.44 of tr(N'_z²) = 16 lies inside blocks. It enters through cot(Δω/2)-type
  terms of the unitary step.
- **New R2 bar:**
  - significant iff (a) a proof or exact rank computation shows that exact nulling of every O(k²) coefficient of the
    continued massless bands on the U1 set is infeasible; or
  - (b) an explicit certified U1 coin has all O(k²) band coefficients zero, to ≤ 1e−8 by finite differences over the 26
    directions.
- κ₁% is reported descriptively. With the cubic term unchanged, a 10× gain is not reachable from second order alone:
  κ₁% ≈ 8.2e−3.

**A3. R3(i) is dropped as trivially negative and recorded as a lemma.**
- D(k) is diagonal in labels with n_g ∈ {±e_i}. So any m-dimensional subspace invariant under all U(k) splits along
  displacement classes and reaches at most m face neighbours.
- The D'Ariano–Perinotti Weyl QCA needs the 8 BCC neighbours in 2 dimensions. D'Ariano–Perinotti (2014) also show that the
  simple cubic lattice hosts no 2-component Weyl QCA under their axioms.
- R3 is reframed as **R3′**: equivalence to O(kⁿ) with a k-dependent J(k), in the block regime, compared with the
  D'Ariano–Perinotti small-k dispersion and its speed. Descriptive.

**A4. New registered question R4 (the Dirac mass), from the block regime.**
- Claim to test, DERIVED in review 1: the E1/2 (and E5/2) block is a Dirac Hamiltonian with c = 1/3, m = δ/2 (δ = the
  intra-irrep quasi-energy splitting) and chiral angle φ, with cluster slope s = c·cos φ. A pure Dirac mass needs exactly
  one condition per spinor irrep, s = 0.
- **Significant for R4 iff both:**
  1. a written derivation (block reduction, then the Dirac form, with the identification of m, c and φ); and
  2. a numerical verification on ≥ 3 coins with s = 0 constructed in closed form, at m ∈ {1e−3, 1e−2}. The four spinor
     bands must satisfy |ω − ω̄|² = m² + k²/9 to relative error ≤ 1e−3 for k ∈ [m/10, 10m]. Inter-irrep corrections are
     quantified separately and made small by taking Δ_inter = 2π/18-scale gaps.
- A control coin with s ≠ 0 must show the predicted φ-dependent form, not a mass gap.

**A5. New descriptive question R5 (doubling and chirality).**
- Using U(k + π(1,1,1)) = −U(k), compute the net chirality per quasi-energy gap and the 3D winding of U(k).
- Compare with Nielsen–Ninomiya doubling and with the Floquet anomaly (Higashikawa–Nakagawa–Ueda 2019).

**A6. The lead's queue items 3 and 4 are mapped onto this round.**
- Item 3 (continuum limit, coefficient by coefficient against Weyl and Dirac) is covered by R4 (first order and the mass)
  and R2 (second order).
- Item 4 (autodiff inverse search) is used only where R1, R2 or R4 show the target is allowed. It is pre-registered
  separately when reached.

**Order of work:** R4, then R2, R5, R3′, R1.

## Results log (append-only; criteria above unchanged)

- **R4 (13 Dec, run 12:50 UTC).** Part 1, the derivation, is met (`qca/DERIVATION_D6_step6.md`). Part 2, the numerical
  bar, **FAILED**: the max relative error is 1.2e−3 to 1.5e−1 against the bar of 1e−3. **R4 is not significant.**
  - Controls behaved as registered.
  - A post hoc descriptive scaling run (`e18_dirac_scaling.py`) is recorded separately. It does not change the verdict.
  - No second reviewer was needed, because nothing is claimed significant.

## R2 implementation note 1 (13 Dec, written before any R2 run on a U1 coin; the A2 bar is unchanged)

**Formula (DERIVED, checked numerically on generic coin 4000).**
- Write U(k) = e^{−iK} U₀, with K = k·N′. The diagonality of P_T D P_T⁻¹ is VERIFIED to 0.
- For a band b of cluster c, with first-order slope s_b and first-order eigenvector |b(k̂)⟩, the k² coefficient is

  a_b(k̂) = ⟨b(k̂)| M_c(k̂) |b(k̂)⟩,  where  M_c(k̂) = Σ_{c′≠c} ½ cot((ω_c − ω_{c′})/2) · P_c (k̂·N′) P_{c′} (k̂·N′) P_c.

- Check: this matches finite differences to 1.3e−7 on all four E1/2 Weyl bands of coin 4000 along (1,2,3)/√14. The
  finite-difference fit used t = 1e−3 to 4e−3 with terms t² to t⁴, so the agreement is limited by that fit.
- **Degenerate first-order subspaces** (the G3/2 doubled-Weyl ±c pairs): the coefficients are the eigenvalues of
  P_± M_c P_±.

**Which bands must be nulled.**
- The **32 cone bands of U1**:
  - E1/2 and E5/2 Weyl bands (4 clusters × 2);
  - helicity ±1 of the four T1/T2 cone clusters (4 × 2);
  - G3/2 doubled-Weyl bands (4 × 4).
- The 10 flat bands and the 6 quadratic (A1, A2, E) bands are **not** required: k² is their leading term. Their
  coefficients are reported descriptively.

**Symmetry upper bound on the number of independent conditions (DERIVED from cubic covariance, M_c(Rk) = ρ(q) M_c(k) ρ(q)†).**
- The k_i k_j part spans A1 ⊕ E ⊕ T2. Its couplings into End(ρ) give:
  - E1/2 and E5/2: 1 condition each (M = α k²·1), 4 in total;
  - T cone clusters: ≤ 2 each (isotropic part plus cubic anisotropy), 8 in total;
  - G3/2: ≤ 4 each, 16 in total.
- **Total ≤ 28**, against 36 free directions on the U1 set (37 minus the global phase). Counting alone therefore does
  **not** forbid nulling.

**Procedure.**
1. **Rank (part of bar a).** At each distinct recertified U1 coin, compute the second-order residual Jacobian restricted to
   the tangent space of the U1 set (the null space of the smooth first-order Jacobian, threshold 1e−6·σ_max). Report the
   rank r₂ and the singular values.
   - If r₂ > the tangent dimension, the system is over-determined by count. That is still **not** a proof; it is reported
     as INFERRED.
   - Bar (a) needs an analytic argument.
2. **Solve (bar b).** LM on the combined residuals, all with tolerances unchanged:
   - the smooth first-order U1 residuals of round 5;
   - the gap penalty ≥ 0.25;
   - the second-order residuals: a_b for the Weyl/T bands and the entries of P_± M P_± for G3/2, on DIRS26.

   Starts, maxit 400, solve tolerance 1e−12:
   - the 2 distinct recertified U1 coins;
   - the 18 other recertified U1/U1′ restarts converted to U1 roles where the pattern allows;
   - 10 random seeds 6000–6009.
3. **Certification of any solution with residual ≤ 1e−10.**
   - Full Addendum B recertification as U1.
   - Finite-difference k² coefficients of all 32 cone bands over DIRS26: central differences ω(t) + ω(−t) − 2ω(0) along
     the analytic (Rellich) branch, Richardson with t = 1e−2 and 2e−2. Bar: **max |a| ≤ 1e−8**.
   - κ₁% reported descriptively.
4. **Controls.**
   - The same second-order map on the 2 U1 coins before solving, and on 10 generic coins: the scale of a_b.
   - The flat and quadratic bands' coefficients at any solution, reported.

## R2 implementation note 2 (13 Dec, after review 2, before any R2 run on a U1 coin; the A2 bar is unchanged)

**Corrections from review 2** (`qca/REVIEWS_D6_step6.md`).
- **The two sectors are exactly decoupled.** U(k) = U_spinor ⊕ U_tensor for every k, split by the central element of
  2O. Counts are therefore per sector.
  - **Spinor** (E1/2 ×2, E5/2 ×2, G3/2 ×4; all 24 states are cone states): 4 + 4·3 = 16 conditions. The sector trace
    identity Σ tr M_c = 0 leaves 15.
  - **Tensor** (cone clusters of T1 and T2): 8 conditions.
  - Note 1's "≤ 28 vs 36" is withdrawn.
- **Band selection.** Excluding the flat and quadratic bands is the generous reading: they are not massless at first
  order. Requiring them as well forces M = 0 for the T clusters and is trivially negative.
  - Symmetry gives a₊ = a₋ for Weyl and T bands, so R2 mainly asks whether a common-mode (particle–hole) k² shift can be
    removed.
- **Bar (b)** still needs all 32 cone bands, both sectors, nulled to ≤ 1e−8 by finite differences.
- **Bar (a)** needs an analytic argument (an identity or an inequality valid on the whole U1 set) that excludes zero
  second-order residual. Rank deficits and LM non-convergence are **not** bar (a); they are reported as INFERRED.
  - Given the measured spinor tangent rank of 13 against 15 attainable, LM failure in the spinor sector is the expected
    outcome.

**Procedure (replaces note 1, steps 1–3).**
1. **Starting points.**
   - The 2 distinct recertified U1 coins, with quasi-energies re-spaced to the interior. Within each sector, use equal
     spacing in the round-5 cluster order; across all 18, gaps of 2π/18.
   - 18 further points from random walks along U1: tangent steps of size 0.2 in parameter space, each followed by
     polish; seeds 6100–6117.
2. **Generic rank** at all 20 points, per sector, on the U1 tangent. Report singular values, plus sensitivity to the
   difference step (1e−5, 1e−6) and to the threshold (1e−5, 1e−6, 1e−7 × σ_max).
3. **LM.**
   - On first-order U1 residuals + gap penalty + second-order residuals for **both** sectors, on DIRS26, from all 20
     points, maxit 400.
   - Separately, tensor sector only and spinor sector only (first-order kept in full in both cases).
   - Report the minimum second-order residual per sector, |a|_max / c, the active gaps, and whether c sits at the floor.
   - At a non-zero spinor minimum, record the left-singular residual direction J^T r ≈ 0. It is the lead for an analytic
     argument (bar a).
4. **Certification**, for any point with combined residual ≤ 1e−10:
   - full Addendum B U1 recertification;
   - FD k² coefficients over DIRS26 by an even-polynomial fit of ω(t) + ω(−t) − 2ω(0) at t ∈ {1, 2, 4, 8}·1e−3
     (Weyl and T bands);
   - for G3/2 pairs, the 2×2 block of U(t) compressed onto the pair's spectral projector in a fixed basis aligned to
     P_±(k̂) by polar decomposition, with its eigenvalues;
   - FD for every band, with the same fit, if mpmath (dps 30) is needed to resolve below 1e−8;
   - any gap < 0.25 is a fail.
5. **Controls.**
   - The trace identity Σ a (total and per sector) at every evaluated point.
   - Formula against FD on T and G3/2 bands at the 2 U1 coins.
   - The scale of a_b on 10 generic coins.

**Novelty caveat (fixed before running).** D'Ariano–Perinotti Weyl automata have no k² term automatically (SU(2)-valued
steps, odd dispersion). A positive (b) would be a feasibility result internal to Universe24-Q, matching the literature's
default, with κ₁% still bounded by the cubic term (A2). It would not be new physics.

## R2 implementation note 3 (13 Dec, 13:13 UTC, before any LM run; efficiency changes recorded first, the bar is unchanged)

- **Directions in LM.** LM uses the 7 directions SOLVE_DIRS (3 axes, (1,1,0), (1,1,1), (1,2,3), (3,−1,2)) instead of
  DIRS26, because one Jacobian costs about 7 s with 26 directions.
  - Justification: the second-order map is a covariant quadratic form of fixed small dimension (≤ 4 per cluster), so 7
    generic directions determine it.
  - Check: the rank step also reports the per-sector tangent rank with SOLVE_DIRS. If it differs from DIRS26 at any start,
    LM falls back to DIRS26.
  - **All reported residuals and coefficients are evaluated on DIRS26.**
- **Stagnation stop.** LM stops when Σr² has improved by less than a relative 1e−6 over 30 iterations, besides maxit 400
  and tolerance 1e−12.
- **Coupling inside second-order residuals.** Only same-sector clusters enter M_c. This is exact: P_c K P_c′ = 0 across
  sectors (review 2).
- **Runs.**
  - Starts: 20 points, all on U1 to ≤ 9e−15; the re-spaced coins have min gap 0.349, the walks 0.25–0.32.
  - Variants: 'both', 'spinor' and 'tensor', one process each on separate cores, one BLAS thread.

- **R2 interim (13:45 UTC), descriptive.**
  - Rank: spinor 13 and tensor 8 at all 20 starts, insensitive to step and threshold. SOLVE_DIRS gives the same ranks,
    so the note-3 equivalence holds.
  - LM, tensor-only: reaches exact nulling on U1 (start 0: U1 residual 4e−14, tensor second-order 1.9e−13).
  - LM, spinor-only: never below 3.8e−4. It leaves U1 (first-order residual 1e−3 to 5e−2), and the smallest residuals
    sit at the c floor 0.05. The anisotropic G3/2 part dominates.
  - **Post hoc probe, added before running it (DESCRIPTIVE, not part of the bar):** `e19_second_order.py cscan` minimises
    the spinor second-order residual at fixed c ∈ {0.05, 0.07, 0.1, 0.14, 0.2}, with first-order weight 1e3 to stay on
    U1, from starts 0–3. Question: does the minimum go to zero only as c → 0?
  - **cscan probe stopped (13:54 UTC), no result.** With first-order weight 1e3 the problem is ill-conditioned: 220 LM
    iterations at c = 0.05 lowered the spinor second-order residual only from 0.43 to 0.28. It was stopped to free a
    core. Nothing is concluded from it.
- **R1 (13 Dec, about 14:00 UTC): MET the registered bar (R1 + A1).**
  - Closed-form U1 coins at c = 0.1, 0.2 and 0.3 recertify.
  - A coin at c_max − 1e−6 = 1/3 − 1e−6 recertifies.
  - No coin exists above 1/3 (Weyl bound, now exact).
  - g* = 1/3 exactly, both ways, with an exact Q(√2) check and an explanation.
  - c_max(U1′) = 1/3, also constructed.
  - Review 3 (adversarial) found the bar met, with caveats about wording only; those are applied. Scope: a first-order,
    group-theoretic lemma.

## Pre-registration: R3′ (descriptive) and I1 (inverse search) — 13 Dec, 14:30 UTC, before any run

**R3′ (descriptive; A3): Weyl bands against the D'Ariano–Perinotti (DP) BCC Weyl automaton, order by order.**
- **DP form**, recalled from DP 2014 and to be checked against the paper: ω = arccos(c_x c_y c_z ∓ s_x s_y s_z).
  - Its small-k expansion, checked numerically, is ω = |k| ± k_x k_y k_z/|k| + O(k³).
  - So DP has an O(k²), helicity-odd, **A2-type** anisotropy. That term is allowed because DP's symmetry is tetrahedral,
    not the full O.
- **Claims to derive for Universe24-Q (2O covariance).** Weyl cluster c (E1/2 or E5/2), band ±:
  1. O(k): s σ·k (PROVED, F42/F47).
  2. O(k²): λ_c|k|², isotropic and the same for both helicities (End(E1/2) = A1 + T1 and Sym²T1 ∩ A1 = k²). The xyz
     term is forbidden because xyz is A2 under O. λ_c is nulled by the log-gas equilibrium (F52).
  3. O(k³): ±(a_c|k|³ + b_c Σk_i⁴/|k|). These are the two T1 couplings of Sym³T1 to σ: isotropic a and cubic b.
- **Numerics (descriptive).** On the 2 recertified U1 coins and 5 generic coins (seeds 4000–4004), with quasi-energies as
  given and also moved to log-gas equilibrium:
  - fit the Weyl bands along DIRS26 to order t⁴ from symmetric eigenphase data (t ∈ {1, 2, 4, 8}·1e−3);
  - report λ, a, b and the fit residual;
  - check that the forms in claims 2–3 hold (residual of the angular fit ≤ 1e−6 relative);
  - compare the anisotropy with DP's.

**I1 (queue item 4, the inverse search; allowed because R2 showed the isotropic part nullable): an isotropic Weyl/Dirac
species to third order.**
- **Target.** The cubic anisotropy b_c = 0 and λ_c = 0 for all four spinor Weyl clusters (E1/2 ×2, E5/2 ×2) of a coin
  that is **not** required to be on U1. This is a single-species question, not the universal cone.
  - Conditions: 8 (4 λ, 4 b).
  - Parameters: 7 spinor quasi-energy differences + 16 spinor basis directions.
- **Method.** LM with finite-difference Jacobians (no autodiff library is installed; finite-difference LM is the
  substitute, disclosed).
  - Residuals: λ_c from the analytic formula; b_c from a third-order formula.
  - Third-order formula: either derived, or a symmetric-difference fit along 7 directions with t ∈ {2, 4, 8}·1e−3,
    cross-checked on DIRS26.
  - Starts: 10 generic coins (seeds 7000–7009), maxit 300, single-thread, ≤ 4 processes.
  - Gap rule ≥ 0.25 kept (registered U1 practice).
- **Significant iff all of:**
  1. a coin with max|λ_c|, max|b_c| ≤ 1e−8, verified independently by fitting U_of_k eigenphases on DIRS26;
  2. the 8 Weyl bands' group-speed spread max|v|/min|v| − 1 stays < 1% for all |k| ≤ 0.05 over DIRS26. That is the
     κ₁% gate of round 5 (≥ 0.05) applied to this species; round 5 was 8.8e−4;
  3. a control at the same coin with b restored (the starting coin) fails 2;
  4. a second, adversarial reviewer agrees.
- **Meaning if met.** One 2O-covariant Weyl/Dirac species whose Lorentz violation starts at O(k⁴), against O(k²) in the
  DP BCC Weyl automaton.
  - It would not be a universal shared cone, and not Lorentz invariance of the model.
  - Whether it "changes the main conclusion" is judged against F46 by the reviewer.
- **Null if** no start reaches 1e−8 (report the minimum per condition), or gate 2 fails.

**Amendment after review 4 (before any run).**
- **R3′ (descriptive)** uses Cauchy extraction (`e22_weyl_iso.py`, r = 0.02, M = 16) on 5 generic coins (seeds
  4000–4004) and on the 2 U1 coins. For each Weyl cluster and each of DIRS26 it reports:
  - the even part (helicity-symmetric) coefficients: c₂ = λ (isotropic?), c₃ = 0 (**sharp O-versus-T test**, which must
    hold to the Cauchy accuracy of about 1e−9), and c₄;
  - the odd part: c₁ = ±s, and c₃ = ±(a + bΣk̂_i⁴), fitted to (a, b), with the fit residual reported.
- **I1** is downgraded to descriptive and low priority. It is not run unless the queue is otherwise empty. No
  significance can be claimed from it (review 4: predictable count, wrong meaning).
- **R3′ (descriptive, run 14:28 UTC):** even-t³ = 0 sharp test holds in 28/28 Weyl clusters (≤ 1e−10). λ is isotropic. The
  O(k³) odd part fits a + bΣk̂⁴ exactly, with b ≠ 0 everywhere. Two near-degenerate clusters were rechecked at smaller r
  (disclosed tool limit). See FINDINGS F53.

## R2 implementation note 4 (13 Dec, 14:50 UTC; method change recorded before any run. The A2 bar is unchanged)
**Why (disclosed exploratory diagnostic at the two U1 starts, no optimisation).**
- The spinor-relevant part of the U1 tangent is 17-dimensional (16 after the global phase). On it the spinor
  second-order Jacobian has rank 13, against rank 16 on the full parameter space.
- The 3 deficit directions are identities **consistent with r = 0**: the residual's components along them are ≤ 1e−6
  at both points. Locally, then, 13 effective equations face 16 effective unknowns. The rank deficit is **not** an
  obstruction, so the note-2 rank route to bar (a) is closed.
- The 20 penalty-LM spinor endpoints are not evidence of infeasibility:
  - all end off U1 (residual 1.4e−3 to 6.2e−2);
  - all have 7–12 gaps below 0.25;
  - most stopped by stagnation.
  F52's "obstruction INFERRED" is therefore withdrawn and replaced by "not tested by a feasible method".

**Method (sector-split Gauss–Newton projection).**
1. **Tensor block** is taken from each exact tensor solution (lm_tensor files with U1 residual ≤ 1e−12 and tensor second
   order ≤ 1e−12; at 14:45 UTC these are starts 0, 4, 6, 8, 16 and 18). c is held fixed at its value there.
2. **Spinor deformation.** Only the spinor block is deformed:
   - x = x₀ + S δ, where S is an orthonormal basis of the generator directions whose Hermitian matrix lies in the
     spinor isotypic block (expected dimension 24; checked).
   - Because the sector projector is central, the tensor block is unchanged exactly. This is checked by recomputing the
     tensor residuals at the end.
3. **Equations** F(δ) = 0, solved together:
   - the full U1 smooth residuals, including the gap hinge rows max(0, 0.25 − gap);
   - the spinor second-order residuals on SOLVE_DIRS.
4. **Solver.** Damped Gauss–Newton with minimum-norm pseudo-inverse steps (rcond 1e−8), because the identities make the
   Jacobian consistently rank-deficient.
   - Step halving on ‖F‖₂; at most 200 iterations.
   - Stop when ‖F‖∞ ≤ 1e−13, or when ‖F‖ fails to fall by 1e−3 relative in 20 iterations.
5. **Starts.** Per tensor solution:
   - (i) its own spinor block;
   - (ii) 5 random spinor-subspace perturbations δ₀ ~ N(0, 0.05²), seeds 8000 + 10·solution + j.
   No other starts. Work is single-thread; the R2 workers still running take priority over the 4-process cap.
6. **Gauge identities.** If rank-deficient components of F stay nonzero, that is reported as an obstruction candidate.
   It is not claimed as a no-go without an analytic derivation, so bar (a) still needs a proof.

**Certification for bar (b), unchanged and independent of the solver.** Every converged coin must pass all of:
- `E17` U1 recertification at the registered note-5 tolerances, with min gap ≥ 0.25 and c ≥ 0.05;
- every O(k²) band coefficient ≤ 1e−8 over **DIRS26**, by the formula (all 18 clusters);
- an independent symmetric finite-difference/Richardson fit of the eigenphases of U(k) itself:
  - t ∈ {1, 2, 4}·1e−3 along DIRS26;
  - for each first-order branch group, the power sums Σ(ω_i − ω₀) and Σ(ω_i − ω₀)², with the k² coefficient of each
    deviation ≤ 1e−6 (finite-difference precision limit; disclosed).

**κ₁% is descriptive** (A2 expects ≈ 8.2e−3 if met).

**Rule for claiming significance.** Bar (b) met triggers a second, adversarial reviewer before any claim. "Changes the
main conclusion" is judged against F44 (κ₁% ≈ 1e−3) and F46.
- *Erratum to note 4 (timestamps only):* the note was written at about 14:32 UTC, not 14:50. The list of tensor
  solutions is as of 14:32. The only pre-run work afterwards is the mechanics check `e23_spinor_gn.py check` on a
  generic (non-U1) coin: spinor subspace dimension 24, tensor block unchanged to 2e−15.

## Amendment 4a to R2 implementation note 4 (after review 5, before any run; the A2 bar is unchanged)
**Rewording (review 5 #2–3).**
- With c free, the spinor second-order residual lies, at linear order, in the 13-dimensional image of the Jacobian on
  the U1 tangent. One image direction is weak and dominated by c, and the linear null step is non-local.
- With c fixed, the rank is 12 and the residual is partly outside the image.
- The rank deficit is therefore **neither** a proven obstruction **nor** evidence of a nearby zero.
- The full-space rank of 16 partly reflects that P± is a projector only on U1.
- F52 is reworded to "spinor nulling not yet tested by a feasible method". The earlier "obstruction INFERRED" is
  withdrawn, and the deficit is not called benign either.
- Lead for bar (a): find the 4th left-null functional at fixed c analytically, and test whether it depends only on c
  along U1 (all 20 starts).

**Primary method: joint Gauss–Newton (`e23_spinor_gn.py joint`).**
- Unknowns: all 49 parameters (c free, floor kept through c = 0.05 + p₄₈²), plus one slack variable per active gap.
- Equations:
  - U1 first-order equality rows;
  - for each pair with gap < 0.30 at the start, gap − 0.25 − s² = 0. A gap that falls below 0.25 later is added to
    the active set and the solve restarts from there (at most 5 times);
  - tensor second-order rows and spinor second-order rows on SOLVE_DIRS.
- Solver: minimum-norm pseudo-inverse steps (rcond 1e−8) with step halving. At most 300 iterations. Stop at
  ‖F‖∞ ≤ 1e−13, or when ‖F‖ falls by less than 1e−3 (relative) over 20 iterations.

**Secondary method: the note-4 fixed-c sector split (`run`).** A stall there is **non-diagnostic**, declared in advance.

**Frozen starts (14:58 UTC).**
- (i) Exact tensor solutions lm_tensor {0, 4, 6, 8, 16, 18}, which are the U1_0 basin.
- (ii) E19 start 1 (U1_15_respaced, base 1, c ≈ 0.08).
- (iii) F50 closed-form U1 coins at c ∈ {0.06, 0.1, 0.2, 0.3}: `e21.build_coin`, seed-4000 basis, quasi-energies
  2πj/18.
- Total 11 joint runs. The secondary method runs only on (i), 6 runs, its own spinor block only.

**Certification (bar (b), independent of `mmat`; review 5 #5–7).**
- Bands: the 32 cone bands of the 12 cone clusters (Weyl ×4, T cone pairs, G3/2 ±c pairs). Flat and quadratic bands
  are descriptive.
- Per cluster, direction (DIRS26) and complex t = r e^{iθ} (r ∈ {0.01, 0.02}, M = 32):
  - Riesz projector Q(t) from the eigen-decomposition of U(t) (eigenvalues within the cluster's gap window);
  - X(t) = (B₀†QB₀)⁻¹B₀†UQB₀;
  - H_eff(t) = i log(e^{iω₀}X(t)) by eigen-decomposition.
- Taylor matrices H₁ and H₂ come from the FFT. The band coefficients are the eigenvalues of P±(k̂)H₂P±(k̂), with P± the
  spectral projectors of H₁ onto ±s.
- **Bar:** every coefficient |a| ≤ 1e−8, absolute, for every band and direction. Radii must agree to ≤ 1e−10.
- Controls, required before the check is used:
  - (C1) positive: at E19 start 0 it reproduces the formula's nonzero spinor and tensor coefficients to ≤ 1e−9;
  - (C2) at lm_tensor 0 it reproduces the formula's zero tensor coefficients (≤ 1e−10);
  - fallback if C1 or C2 fail: mpmath at 30 digits on U_of_k at real t (Richardson).
- In addition: E17 U1 recertification at the note-5 tolerances, min gap ≥ 0.25, c ≥ 0.05.

**Interpretation, committed in advance (review 5 #9–10).**
- **Success** (a certified coin): a registered second-order feasibility result. F44's κ₁% may move from about 1e−3
  to at most about 1e−2, measured and not extrapolated. F44's conclusion (a shared cone only at long wavelength,
  O(k³) anisotropy b ≠ 0 per F53, and the fine-tuning concern) and the F46 null **stand**. An adversarial reviewer
  is still required before any claim.
- **Joint stall** (no run reaches 1e−8): report the per-run minimum, c, and the active gaps. This is evidence, not a
  proof, of infeasibility. Bar (a) still needs the analytic functional.
- **Secondary stall:** non-diagnostic.
- **Certification controls (14:45 UTC, `e24_cert.py controls`, before any joint run): both pass.**
  - C1 (E19 start 0): Riesz-projector Cauchy and formula agree to 3.3e−12 on every cone band over SOLVE_DIRS, with
    nonzero values up to 0.47, G3/2 eigenvalues included.
  - C2 (lm_tensor 0): tensor cone coefficients are zero to 2.7e−12, an independent confirmation of the exact tensor
    solution.
  - Radius agreement is ≤ 3.3e−12.

## R2 implementation note 4b (14:52 UTC; implementation defect fixed before re-running. Bar and equations unchanged)
- **The first joint run (tensor0, 14:46) stopped at iteration 0. This was an implementation defect, not a result.**
  - At start, 12 gaps sit at 0.25 to about 1e−12, so the slack s ≈ 1e−6 and its Jacobian column 2s ≈ 2e−6. That is
    above the pinv cutoff.
  - The minimum-norm step reached norm 8e4, almost all of it in the slacks. No damping down to 1e−4 could reduce ‖F‖.
  - Debug at that start: the U1 rows and the second-order rows agree with the linear model to 1e−11. The gap block
    does not.
  - The run and its log were discarded. The queue was stopped after base1 had started and been killed; no other run
    started.
- **Fix:**
  - slack start s₀ = max(√(gap − 0.25), 0.05) (gaps start pushed open by at most 0.0025);
  - trust-region cap on the Gauss–Newton step: Δ₀ = 0.1, doubled after a full step (at most 1), shrunk by the accepted
    damping otherwise.
- The frozen starts, the stopping rules, the certification and the interpretation (4a) are unchanged. The whole frozen
  list re-runs from the start.

## R2 implementation note 4c (15:20 UTC; registered while the 4a/4b frozen list is still running, after 4 of 11 runs)
- **Observed (4 of 4 finished runs: tensor0, base1, cf0.1, cf0.06):** every run stalls through the same mechanism.
  - A gap that was not in the active set collapses: final min gap 0.039, 0.012, 3e−4 and 8e−5.
  - c falls to 0.050–0.078.
  - The spinor k² residual stays at 6e−3 to 0.21.
  - Cause: the 4a active set covers only gaps < 0.30 at the start, and the closed-form starts have every gap at 0.349.
    The unconstrained steps cross the 0.25 wall before a restart adds the pair.
  - So the 4a/4b runs test feasibility without a gap guard. Under 4a's interpretation they stay **joint stalls**
    (evidence, not proof).
- **Variant "guarded" (`e23_spinor_gn.py joint <start> guarded`).** Everything as in 4a/4b, plus a feasibility-preserving
  line search: a trial step is accepted only if **every** pair gap stays ≥ 0.25 − 1e−9 (any gap that comes within 1e−6
  of 0.25 joins the slack set). Steps are otherwise halved as before.
- **Starts:** the same 11 frozen starts. **Stopping rules, certification and interpretation:** unchanged.
- It runs after the 4a/4b list finishes; both result sets will be reported.

- **R2 joint Gauss–Newton, 4a/4b frozen list (finished 15:49 UTC): 11/11 joint stalls; bar (b) not met.** Every run
  lowered ‖F‖ by letting a pair gap collapse while c fell toward its floor. None was a certification candidate.

  | start | iterations | c | min gap | spinor k² max (DIRS26) | tensor k² max |
  |---|---|---|---|---|---|
  | base1 | 141 | 0.064 | 1.2e-02 | 2.1e-01 | 2.8e-01 |
  | cf0.06 | 202 | 0.058 | 8.1e-05 | 9.1e-03 | 3.3e-02 |
  | cf0.1 | 121 | 0.050 | 3.1e-04 | 6.3e-03 | 4.6e-02 |
  | cf0.2 | 181 | 0.057 | 3.0e-03 | 3.8e-03 | 2.6e-02 |
  | cf0.3 | 35 | 0.246 | 8.0e-06 | 1.4e-01 | 1.9e-01 |
  | tensor0 | 121 | 0.078 | 3.9e-02 | 3.9e-02 | 6.4e-04 |
  | tensor16 | 81 | 0.052 | 1.8e-02 | 4.0e-02 | 1.2e-03 |
  | tensor18 | 81 | 0.053 | 1.8e-03 | 6.0e-02 | 1.3e-03 |
  | tensor4 | 121 | 0.070 | 2.4e-03 | 9.1e-02 | 3.9e-04 |
  | tensor6 | 161 | 0.141 | 4.1e-02 | 4.8e-02 | 9.8e-04 |
  | tensor8 | 181 | 0.050 | 1.7e-02 | 3.2e-02 | 6.9e-04 |

  Under 4a these are evidence, not proof. The guarded variant (4c) runs next.

- **R2 guarded variant (4c), finished about 16:05 UTC: 11/11 stalls; bar (b) not met.**
  - The 6 tensor-solution starts sit on the gap wall (12 gaps at 0.25 + 1e−12). Every step is rejected at iteration
    0, so these runs are non-informative (a design limit of the guard at a pinned start).
  - The closed-form and base-1 starts reach the wall within 12–21 iterations and then cannot descend. Spinor k²
    stays at 0.27–0.54.

  | start | iterations | c | min gap | U1 residual | spinor k² | tensor k² |
  |---|---|---|---|---|---|---|
  | base1 | 14 | 0.078 | 0.250001 | 7.7e-05 | 2.7e-01 | 3.5e-01 |
  | cf0.06 | 12 | 0.199 | 0.250000 | 6.8e-03 | 5.4e-01 | 6.3e-01 |
  | cf0.1 | 21 | 0.195 | 0.250000 | 6.6e-03 | 5.1e-01 | 5.9e-01 |
  | cf0.2 | 15 | 0.231 | 0.250000 | 2.1e-03 | 4.5e-01 | 5.7e-01 |
  | cf0.3 | 16 | 0.295 | 0.250001 | 2.9e-03 | 4.3e-01 | 4.6e-01 |
  | tensor0 | 0 | 0.151 | 0.250000 | 4.2e-14 | 2.1e-01 | 1.9e-13 |
  | tensor16 | 0 | 0.177 | 0.250000 | 1.1e-14 | 2.1e-01 | 6.8e-14 |
  | tensor18 | 0 | 0.168 | 0.250000 | 1.1e-14 | 1.5e-01 | 8.9e-14 |
  | tensor4 | 0 | 0.152 | 0.250000 | 2.5e-15 | 1.9e-01 | 1.3e-14 |
  | tensor6 | 0 | 0.151 | 0.250000 | 2.9e-14 | 2.1e-01 | 1.1e-13 |
  | tensor8 | 0 | 0.155 | 0.250000 | 2.6e-15 | 1.9e-01 | 9.7e-15 |

  **Joint reading (4a interpretation; evidence, not proof).** In 22 runs the spinor k² residual decreased only
  while pair gaps collapsed and c fell toward its floor. With the gaps held at ≥ 0.25 it did not decrease. That
  suggests spinor second-order nulling conflicts with the registered 0.25 gap rule. Bar (a) still needs an
  analytic functional. The R2 run phase is closed: no further method variants are registered.
