# Independent reviews: D6 round 6 (derivation track)

## Review 1: pre-registration critique (before any round-6 work)

Raw text: `REVIEWS_D6_step6_review1_raw.md`.

| # | Finding | Response |
|---|---|---|
| 1 | **The SCHUR_HORN_NOTE verdict is wrong in the block regime.** For δ ≪ k ≪ Δ_inter the spinor block moves at the coin-independent 1/3. The relayed claim looks right there. | **Reproduced by us** (coin 4000: |v| = 0.31–0.35, isotropic to 1e−3). The note was corrected and F48 added. |
| 2 | R1 is mostly implied by F47; numerically g* ≈ 1/3. | R1 is descriptive unless an exact g* is proved both ways and U1′ is done (A1) |
| 3 | R2 counts were off (17 quasi-energies; 18 basis directions + c). Mixing is mostly inter-irrep. The 10× κ₁% bar depends on the cubic term. | Counts corrected; the bar is now exact O(k²) nulling or a no-go (A2) |
| 4 | R3(i) is trivially negative: only 6 face neighbours, and D'Ariano–Perinotti 2014 already have the simple-cubic no-go. | Dropped and recorded as a lemma; reframed as R3′ (A3) |
| 5 | Literature: the multifold k·p family is known; Schur–Horn is standard. The block regime and the one-condition mass are the most interesting outputs. | Accepted; R4 registered (A4) |
| 6 | Missing: doubling U(k+π(1,1,1)) = −U(k), chirality per gap, Floquet anomaly. | R5 registered, descriptive (A5) |

## Review 2: R2 implementation note 1 (fresh-context reviewer, 13 Dec, before any R2 run on a U1 coin)

Full text: `qca/REVIEWS_D6_step6_review2_raw.md`. The reviewer ran short checks on U1 restarts 0 and 15. Nothing in the
repository was modified.

| # | Finding | Action |
|---|---|---|
| 1 | The formula is correct: the K²/2 term cancels and intra-cluster mixing enters at O(k³). Verified for all kinds (Weyl, T, G pairs) to ≤ 3e−9. Exact identity: Σ_c tr M_c = 0, also per sector. | Kept; the trace identity is added as a control (note 2) |
| 2 | **MUST-FIX.** The count was wrong. U(k) = U_spinor(k) ⊕ U_tensor(k) exactly, because K commutes with the central element (measured coupling 2e−15). G3/2 gives 3 conditions per cluster, not 4. The correct total is ≤ 24: spinor 16 (15 after the trace identity), tensor 8. Measured rank on the U1 tangent: spinor **13** (coins 0 and 15), tensor 8. So the spinor sector is locally over-determined by about 2. The test "r₂ > tangent dimension" can never fire. | Per-sector count and a generic rank over many U1 points; LM failure is not bar (a) (note 2) |
| 3 | The band selection is fair (the generous reading). Also requiring flat bands is trivially negative (a₀ = α − 2q, a_± = α + q forces M = 0). Symmetry gives a₊ = a₋, so R2 nulls a common-mode βk². | Justification and caveat added (note 2) |
| 4 | **MUST-FIX.** FD with Richardson at t = 1e−2 has truncation up to 1.2e−7. Sort-pairing of G pairs mis-assigns branches at a true solution (O(t) error). Also: np.round slope splitting; SOLVE_DIRS vs DIRS26. | Even-polynomial fit t = 1e−3 to 8e−3; G pairs via a 2×2 compressed block in a fixed basis; DIRS26 for both (note 2) |
| 5 | Both U1 coins have every gap pinned at 0.25. The 0.25 rule across sectors is physically irrelevant. Report \|a\|/c and flag any solution at the c floor. Novelty: D'Ariano–Perinotti Weyl automata have no k² term automatically, so success would only reach the literature's default. | Re-space to the interior first; gaps < 0.25 count as a fail; \|a\|/c reported; novelty caveat (note 2) |

## Review 3: try to break R1 before any significance claim (fresh adversarial reviewer, 13 Dec)

Full text: `qca/REVIEWS_D6_step6_review3_raw.md`. **Verdict: MET WITH CAVEATS.** The mathematics could not be broken.

| # | Finding | Action |
|---|---|---|
| 1 | `recert` is equivalent to Addendum B2, with tolerances unchanged. Omitting polish is stricter; rewrap is unnecessary. | None needed |
| 2 | The coins are genuine. Independent U_of_k finite differences over 30–40 random directions give 32 bands at c and 16 flat (U1), and 24/24 (U1′). | None needed |
| 3 | The g* ≤ 1/3 proof is valid: h is Hermitian, so the coefficients are real, and the doubled-Weyl line is unique by a rank-2 argument. The bound is numerical range ≤ spectral norm. | Uniqueness now cited by rank; Schur–Horn marked redundant |
| 4 | spec A_Σ = ±1/3 is **exact**: twirl(Σ_z P N′_z P)² = P/9 over Q(√2), for G3/2 and E1/2. The "why" can be made rigorous (SU(2) averaging; E*⊗E factorisation). | Exact check kept as `experiments/e21_exact_check.py` (re-run: True/True); the "why" rewritten as PROVED |
| 5 | Codimension 8 marks singular points of the constraint map, not a failure. The "no rarer" sentence misuses it. | Sentence replaced: the 0.08–0.17 range was a solver limit |
| 6 | This is a modest first-order lemma. It does not change κ₁% (about 1e−3), and R2 is unresolved. Only the rotation angles are truly closed form. | Claim phrased as "met the pre-registered bar (first-order, group-theoretic)" |

## Review 4: R3′ and I1 pre-registration (fresh reviewer, 13 Dec, before any run)

| # | Finding | Action |
|---|---|---|
| 1 | R3′ group theory is correct. xyz is forbidden under O (Sym²T1 has no T1; it is allowed under T and is exactly DP's term). Sym³T1 = A2 + 2T1 + T2, so ±(a\|k\|³ + bΣk̂_i⁴\|k\|³) is general. Extra sharp test: the even (helicity-symmetric) part has no t³ term under O. DP normalisation (c_i = cos(k_i/√3)?) could not be checked (arxiv blocked). | R3′ amended: Cauchy extraction; even/odd split; even-t³ = 0 test; DP form marked "to be checked" |
| 2 | I1: 23 parameters against 8 conditions, so success is nearly predictable. Gate 2 fails trivially unless s(E1/2)² = s(E5/2)². The starting-coin control is dominated by λ (useless; use the log-gas coin). "LV starts at O(k⁴)" is false while the isotropic a ≠ 0. | I1 downgraded to **descriptive, low priority** (amendment below); no significance claim possible from it |
| 3 | Finite-difference fits cannot verify 1e−8, and LM on fitted residuals is unworkable. Cauchy (complex-t) extraction is stable to about 1e−11. | Cauchy tool `e22_weyl_iso.py` adopted (built independently, same result: c₃ = −2.09918194) |
| 4 | Novelty: removing O(k²) is explained by O vs T plus the log-gas lemma; tuning O(k³) is the standard Naik/Symanzik improvement programme. It cannot change the round-5 null. | Accepted |
