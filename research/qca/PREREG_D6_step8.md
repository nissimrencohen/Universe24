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

## Amendment after review (before any run)
Review verdict: not OK as written. All points are adopted.
- **Disclosure.** The reviewer looked at band gaps at 8 (m, k) points (seeds 4000/4001) and found a pair splitting of
  ~2vν k³/E, with ν ≈ 0.03 to 0.09.
- **Why M2 is wrong.** It misses the helicity-odd O(k²) term. H₂ = k²(β + b·τ) has a free b (E1/2⊗E1/2 = A1+T1).
  Also, v and μ are degenerate at a single m. M2 and its bars 1–4 are withdrawn.

**R4′ (amended): a zero-parameter prediction.**
- **P2.** H_eff(k) on the 4-dim E1/2 block, with P = Q₊ + Q₋, is
  m(Q₊ − Q₋) + P K P + Σ_{a,b∈±} Σ_{c′∉block} ¼[cot((ω_a − ω_c′)/2) + cot((ω_b − ω_c′)/2)] Q_a K P_c′ K Q_b,
  with K = k·N′.
  - This is the e19 formula with symmetrised quasi-degenerate denominators.
  - The predicted ε are the eigenvalues of this 4×4 matrix. Nothing is fitted.
  - Neglected: O(k³) and higher. With symmetrised denominators the O(m k²) part is kept.
- **Bar (all 3 coins, seeds 4000–4002, φ = π/2, same 4 DIRS):**
  - (A) At each fixed x = k/m ∈ {0.1, 1, 10}, the R4-norm relative error of ε² for P2 falls with log–log slope ≥ 1.8
    in m over m ∈ {1e−4, 1e−3, 1e−2} (least-squares slope).
  - (B) The pure-Dirac M0 (ε² = m² + k²/9), on the same data, has slope ≤ 1.2. This is a regression check: it shows
    that P2 captures the O(k²) physics that M0 misses.
  - (C) Ablation **P2 without ν** must have slope ≤ 1.2 at x = 10 on ≥ 1 coin. Here the b·â component (helicity-odd)
    is removed by projecting it out of the second-order term in the {1,σ}⊗{1,τ} decomposition.
- **Descriptive:**
  - β, μ, ν, λ from the decomposition of the second-order term (per direction; isotropy is a theorem at O(k²));
  - absolute errors;
  - an M2′ fit with v fixed at 1/3, plus a synthetic-recovery check of that fit;
  - a near-mass coin, cos φ = 1e−3, run through P2 (P2 is general in φ, so it should also show slope ≥ 1.8; reported);
  - E5/2: not tested (stated).
- **Meaning if passed.** The E1/2 block is Dirac at leading order, plus non-Lorentz O(k²) lattice terms that are
  predicted exactly: a common mode β, helicity splitting ν, and mass running μ.
  - F49 stays FAIL.
  - This explains the size and scaling of F49's error. It is not a Lorentz-invariant Dirac spectrum, and it does not
    change the main conclusion.

**T-nodes (amended, still descriptive):**
- **Sample.** All 9 points are from the U1_0 basin, at different c (0.146–0.207). "One node or several" refers to this
  basin only.
- **Solution-set dimension.** Kernel of [first-order U1 rows; tensor second-order rows], with and without the active
  gap equalities (gaps within 1e−6 of 0.25). Report:
  - the full singular-value lists at h = 1e−5 and 1e−6;
  - the singular-value gap.
  The kernel dimension is an upper bound (Zariski tangent).
- **Continuation check (on lm_tensor_0 only):** step t ∈ {1e−3, 3e−3, 1e−2} along 3 random kernel directions, re-solve
  with e19 LM (tensor), and report the distance moved off the tangent. Scaling ∝ t² supports a manifold.
- **Invariants.** Full S matrices compared up to cluster permutation (sorted-entry multisets per irrep-pair type), plus
  the cyclic gap sequence up to shift. The ω → −ω reflection is not quotiented (not shown to be a symmetry).
- **A1 joint gap:** reported for the 9 points only (from `runs/A1_loggas/joint.json`). No optimisation.

## R4′ results (14 Dec, ~10:50 UTC by container clock; `experiments/e25_dirac_m2.py`, `runs/E25_dirac_m2/result.json`)

**Slopes of the P2 relative error vs m (x = 0.1 / 1 / 10):**

| Coin | x = 0.1 | x = 1 | x = 10 |
|---|---|---|---|
| 4000 | 1.81 | 2.00 | 2.00 |
| 4001 | 1.85 | 2.00 | 1.98 |
| 4002 | **1.77** | 2.01 | 2.00 |

- **Bar A: NOT met.** 1 of 9 slopes is below 1.8 (seed 4002, x = 0.1).
- **Bar B: met.** M0 slopes are 0.99–1.02.
- **Bar C: met.** The no-ν slopes are 1.01–1.13.
- **Registered verdict: FAIL.**

**Diagnosis (post hoc, does not change the verdict).**
- At x = 0.1 the m = 1e−4 errors are 1.1e−11 to 1.3e−11 on all coins.
- This is the float floor of the R4 norm at ε² ~ 1e−8, consistent with the reviewer's ≤ 1e−9 estimate.
- Between m = 1e−3 and 1e−2 the x = 0.1 ratio is 100 (slope 2.00) on all coins.
- The bar did not exempt points below the floor. That is our design error, and it is recorded rather than re-run.

**Descriptive.**
- The σ-part of H₂ is 1e−14 relative, so H₂ = k²(β + b·τ) is confirmed.
- Seed 4000: β = 0.0107 → 0.0111 (m = 1e−4 → 1e−2), ν = −0.0327.
- P2 absolute error over k ∈ [m/10, 10m]:
  - m = 1e−3: max 3.3e−5 / 1.6e−4 / 1.3e−5. The original R4 1e−3 bar is met with zero fitted parameters.
  - m = 1e−2: 3.4e−3 / 1.4e−2 / 1.3e−3. This is O(k³).
- The near-mass coin (cos φ = 1e−3) gives slopes 1.67 / 2.00 / 2.00. The low x = 0.1 value is the same floor.
- The M2′ fit and its synthetic-recovery check were **not run**: the zero-parameter prediction supersedes them.
- E5/2 was not tested.

## Own ideas (registered before any run; one reviewer for all three)

Context: R2, A1 and I1 all stall at the 0.25 gap wall. The tensor-null set around R2's nodes has a kernel of dimension
21–24 with the active gaps included (T-nodes, below).

### N3 (cheapest): the E5/2 Dirac block, the same zero-parameter P2
- Same as R4′ with 'E5/2' in place of 'E1/2': same coins, m-grid, x-grid and controls.
- **Float-floor exemption, registered now:** points with P2 error < 1e−10 are dropped from slope fits. A slope needs
  ≥ 2 points.
- **Bar:**
  - P2 slope ≥ 1.8 at every (coin, x) with ≥ 2 points;
  - M0 slope ≤ 1.2;
  - no-ν slope ≤ 1.2 at x = 10 on ≥ 1 coin.
- **Meaning.** The second spinor irrep has the same Dirac + O(k²) structure. Completes F56. It does not change the
  main conclusion.

### N4: is spinor nulling locally obstructed on the tensor-null manifold?
- At each of the 9 nodes:
  - K = orthonormal kernel basis of [tensor second-order; active-gap equalities] within the U1 tangent (as in T-nodes);
  - J_s = Jacobian of the spinor second-order residual r_s (DIRS26);
  - **report:** rank(J_s K) with singular-value gap; dim K; the number of spinor rows of effective rank;
    f = ‖r_s − J_s K (J_s K)⁺ r_s‖ / ‖r_s‖, the part of r_s that no first-order move along the manifold can reduce.
- **Registered readings:**
  - f ≤ 1e−6 at all 9 nodes: **no first-order local obstruction.** The stalls are then inequality-driven (gap wall) or
    global.
  - f ≥ 0.1 at all 9 nodes: **local codimension obstruction.** Spinor nulling is not reachable to first order from the
    tensor-null manifold.
  - Otherwise: mixed, reported per node.
- Not a proof either way: first order only. Low cost.

### N1: is the 0.25 gap rule the whole obstruction? (only if N4 gives "no local obstruction")
- Joint LM: U1 + both sectors' second order. Starts: the 9 T-nodes. Gap floor g ∈ {0.20, 0.15, 0.10, 0.05}, as the
  e17 GAP constant, overridden.
- **Bar for "the gap rule is the obstruction":**
  - full nulling (max residual ≤ 1e−10, both sectors and U1) at some g ≥ 0.10 from ≥ 2 starts;
  - Riesz-certified by `e24_cert.py` (an independent method);
  - the achieved min gap is reported, together with the largest g that succeeds.
- **Null:** no success at g ≥ 0.05.
- **Meaning if met.** Universal second-order nulling is possible only by crowding the quasi-energy circle below 0.25,
  i.e. near-degeneracy.
  - It does not by itself change the main conclusion (the gap rule is our registered practice).
  - A second reviewer is required before any significance claim.

## T-nodes results (descriptive; `e26_tnodes.py`, `e26b_continue.py`, `runs/E26_tnodes/`)
- **9 distinct points** (U1_0 basin only). They differ in c (0.146–0.207) and in their S matrices by type: for
  example, the G3/2–G3/2 entries are 0.0949 / 0.0818 / 0.0960. All sit on the gap wall with 5–8 active gaps.
- **Dimension.**
  - U1 tangent: 37 of 49 parameters.
  - Tensor second-order rank: 8, so the tensor kernel is 29.
  - With the active gap equalities the kernel is **21–24**, varying with the number of active gaps.
  - Robust: identical at h = 1e−5 and 1e−6 and at thresholds 1e−5 to 1e−7. Singular-value gap ~2e−2 against ~4e−9.
- **Continuation (lm_tensor_0, kernel dim 21; 3 random directions × t ∈ {1e−3, 3e−3, 1e−2}).**
  - Every step re-solves (U1 and tensor ≤ 1e−12) in 2–4 LM iterations.
  - Off-kernel drift: 1.2–1.7e−7 at t = 1e−3 (LM floor), 4.5–7.0e−7 at t = 3e−3, 4.5–7.5e−6 at t = 1e−2. The last
    ratio is ≈ ×10 for ×3.3 in t, close to t².
  - Reading: the tensor-null set is locally a smooth manifold of dimension ≈ 21 (upper bound: Zariski tangent).
    Every tested kernel direction continues.
- **Global phase** is one of these directions (not quotiented). Other continuous symmetries are not identified.
- **A1 joint gap at the 9 nodes:** 0.120–0.137, all < 0.25.
- **Answer.**
  - Within this basin, the nodes are not isolated: there is a smooth ~21-dim family of exact tensor-nulling U1 coins.
  - The 9 points are samples of it, not one node up to symmetry.

### Amendment after the own-ideas review (before any run)
**N3** is OK with amendments.
- The block structure is verified for E5/2 by the reviewer (τ algebra 2e−16, form {0, 0, 2/9}).
- The irrep is now a parameter in `e25`.
- Float floor:
  - cells at x ∈ {1, 10} must keep all 3 points;
  - a cell with < 2 points is **INCONCLUSIVE**, not a pass;
  - dropped points are reported.
- Meaning: a pass is a consistency check, low information.

**N4 is replaced by N4-KKT.** The reviewer showed f is predetermined: the sectors decouple, and the step is
non-local (‖δ‖ ~ O(1)).
- **Points:** the 11 guarded stall points of R2 (`runs/E23_spinor_gn/joint_*_guarded.json`):
  - 5 that ran 12–21 iterations;
  - 6 that stopped at iteration 0 on the wall.
- **Objective:** Φ(p) = ½‖R‖², with R = [U1 first-order rows; second-order rows of both sectors on SOLVE_DIRS]. This is
  e23's joint objective without slack.
- **Constraints:** gaps g_ab(p) ≥ 0.25 for the active pairs (gap < 0.25 + 1e−4). The set with 1e−3 is reported too.
- **Method:**
  - central finite-difference gradients, h = 1e−6;
  - μ* = argmin_{μ≥0} ‖∇Φ − Gμ‖ (NNLS, scipy, scratch env);
  - s = ‖∇Φ − Gμ*‖ / ‖∇Φ‖.
  - d = −(∇Φ − Gμ*) is then a first-order feasible descent direction (complementarity). A line search along d,
    checking Φ and all gaps ≥ 0.25, verifies it.
- **Readings:**
  - s ≤ 0.05: **KKT point.** The gap wall locally stops descent, which supports N1's hypothesis.
  - s ≥ 0.3 **and** the line search lowers Φ while staying feasible: **optimizer stall, not the wall.**
  - Otherwise: mixed.

**N1** (only if N4-KKT gives KKT at ≥ 6 of 11) is amended per the review.
- **Floors:** within-sector gaps stay ≥ 0.25. Only the cross-sector (spinor–tensor) floor g_x ∈ {0.20, 0.15, 0.10, 0.05}
  is lowered. The sectors decouple exactly, so crossings are true crossings.
- **Exclusions and starts:**
  - a solution within 1e−3 of the c = 0.05 floor does not count;
  - "≥ 2 starts" means ≥ 2 endpoints that differ in invariant distance;
  - maxit 300; the g_x values run independently.
- **Certification:** `e24` with window < g_x/2, a sector-restricted projector (1 ∓ L_CEN)/2, radii < g_x/(4c), and the
  threshold cone residual and radius difference ≤ 1e−9.
- **Bar:** max residual ≤ 1e−10 including the U1 rows and a hard check that the min cross gap is ≥ g_x.
- **Three-way reading:**
  - success at g_x ≥ 0.10;
  - success only at 0.05;
  - none. "None" is read as an **optimizer null**, not as "the gap rule is not the obstruction", because the unguarded
    E23 runs never nulled.
- **Report:** κ₁% at any success point against the T-nodes. F44 and F46 are unchanged. Cost is ~13 CPU-h.

## N3 result (`e25_dirac_m2.py n3`, `runs/E25_dirac_m2/n3_e52.json`): PASS (consistency check)
- **E5/2 P2 slopes:** 1.988–2.001 at all 9 (coin, x) cells. One point was dropped per coin, (x = 0.1, m = 1e−4), at the
  floor. No cell is inconclusive.
- **Controls:** M0 slopes 0.994–0.997; no-ν slopes 1.01–1.07.
- **P2 absolute error at m = 1e−3:** ≤ 5.5e−5.
- **Reading.** Both spinor irreps are Dirac at leading order, plus exactly predicted non-Lorentz O(k²) lattice terms.
  Low information, as registered. Does not change the main conclusion.

## N4-KKT result (`e27_kkt.py`, `runs/E23_spinor_gn/kkt_*.json`)

| Point | s | Active gaps | μ>0 | Feasible descent (Φ drop) |
|---|---|---|---|---|
| base1 | 1.000 | 1 | 0 | yes, up to −2e−2 |
| cf0.06 | 0.974 | 1 | 1 | yes |
| cf0.1 | 0.973 | 1 | 1 | yes |
| cf0.2 | 0.964 | 1 | 1 | yes |
| cf0.3 | 1.000 | 1 | 1 | yes |
| tensor0 | 0.834 | 8 | 2 | yes |
| tensor4 | 0.782 | 6 | 3 | yes |
| tensor6 | 0.817 | 6 | 3 | yes |
| tensor8 | 0.811 | 7 | 2 | yes |
| tensor16 | 0.937 | 8 | 6 | **no** (gap −8e−10 at α = 1e−4, ∝ α²: curvature) |
| tensor18 | 0.984 | 7 | 3 | yes |

- The numpy NNLS matches scipy's to 1e−6 at every point. The 1e−3 active set gives the same s.
- **Registered reading:**
  - **optimizer stall, not the gap wall,** at 10/11 points (s ≥ 0.3 and a feasible Φ decrease verified);
  - tensor16 is **mixed**: s = 0.94, but the first-order-feasible step violates the gaps at second order.
- **Consequence.**
  - N1's condition (KKT at ≥ 6/11) is not met, so **N1 is not run**, as registered.
  - R2's guarded stalls (F52) are not evidence that the gap rule blocks descent. F52's "bar not met" stands. Its
    mechanism reading ("stalls at the wall") is now known to be an optimizer limit.

## N5: second-order nulling with a proper constrained solver (registered before any run)
- **Why.** F58: R2's guarded stalls are not KKT points, so the null was an optimizer null.
- **Method.**
  - scipy SLSQP (scratch env: scipy 1.18.1, numpy 2.5.5; repo code imported unchanged) minimises
    Φ(p) = ½‖R‖², with R as in N4-KKT (U1 first order + both sectors' second order, SOLVE_DIRS, refs from each start).
  - Constraints: all 153 pairwise gaps ≥ 0.25 (`omegas_aligned`), and c ≥ 0.051.
  - Central finite-difference gradients and constraint Jacobians, h = 1e−6.
  - Starts: the 11 guarded stall points. maxiter 300, ftol 1e−20. 4 parallel.
- **Bar for "second-order nulling achieved" (this would reverse F52; second reviewer required):**
  - at ≥ 1 endpoint, max|R| on SOLVE_DIRS ≤ 1e−10, and also on DIRS26 (`so_residuals` default);
  - min gap ≥ 0.25 − 1e−9, c ≥ 0.051;
  - certification by `e24_cert.py` as registered for R2 (note 4a), with spinor speed spread κ₁% reported.
- **Otherwise, at each endpoint:**
  - Φ, max|R| per block, min gap, the number of active gaps;
  - the KKT ratio s (the e27 method, active tol 1e−4).
- **Readings:**
  - s ≤ 0.05 with Φ > 1e−6 at ≥ 6/11: **genuine constrained local minima with non-zero residual.** This is evidence
    of an obstruction, local only, not a proof.
  - s > 0.05 at the end: **optimizer null again.** Reported plainly. No further solver variants without a new
    registration.
  - A mix: reported per point.
- **Cost:** ~15 s per iteration, ~1 h per start, ~3 h wall time.

### N5 amendment after review (before any run)
Verdict: OK with amendments. All are adopted.

**Solver.**
- **Primary is GN-SQP**; SLSQP-on-Φ is dropped. BFGS on a rank-deficient zero-residual problem would give an
  uninformative null.
- Each step:
  - solve the QP min ½‖R + J d‖² subject to g_adj + G d ≥ 0.25 (the 18 adjacent circular gaps; when they hold,
    non-adjacent gaps are ≥ 0.5), c + ∂c·d ≥ 0.051, and ‖d‖_∞ ≤ Δ;
  - the QP is solved by scipy SLSQP on d with an exact quadratic and its gradient;
  - accept only if the true Φ decreases and the true min adjacent gap is ≥ 0.25 − 1e−9;
  - Δ doubles (cap 1) after an accepted full step and is quartered on a rejection.
- J is from central differences of R (h = 1e−6). R and the gaps come from one cached evaluation. A cluster count other
  than 18 means the step is rejected.
- Stop at max|R| ≤ 1e−11, Δ < 1e−10, or 300 iterations. Accepted iterates are feasible, so the last one is the best
  feasible one.

**Refs.**
- Refs are from `joint_start(name)`, as in R2 and e27. The ref-matching margin (best minus runner-up overlap) is logged
  each iteration.
- When the margin is < 0.3, refs are rebased to `roles(p)` / `roles_full(p)` if the multiset of roles is unchanged;
  otherwise the run stops ("matching lost").
- **Control:** Φ at iteration 0 must equal `kkt_*.json` to 1e−10 (scratch env numpy 2.5.5 vs repo venv numpy 2.4.6).

**Starts.** 22 runs: the 11 guarded stall points plus the 11 original joint starts (`joint_start`). 4 parallel, about
25 min each, about 2.5 h in total.

**Bar** (unchanged in substance, spelled out).
- At an endpoint, in the repo venv with refs `roles_full(p_end)`:
  - max|R| ≤ 1e−10 on SOLVE_DIRS **and** DIRS26;
  - E17 U1 recertification;
  - min gap ≥ 0.25 − 1e−9;
  - c ≥ 0.051 with the c-constraint inactive;
  - `e24_cert.py` certification.
- SOLVE_DIRS ≤ 1e−10 but DIRS26 not: **negative**, reported.

**Readings.**
- At each endpoint report:
  - s = ‖∇Φ − Gμ*‖/‖∇Φ‖ **and** the absolute measure ‖∇Φ − Gμ*‖/(‖J‖·‖R‖);
  - whether the c-constraint is active (μ_c > 0: **"floor-limited"**, not counted for the obstruction reading);
  - the residuals relative to c²;
  - 20 random feasible probes (step 1e−4 inside the linearised feasible cone).
- "KKT" means a **constrained stationary point**. It is called a minimum only if no probe decreases Φ.
- **Obstruction evidence** requires s ≤ 0.05 (or absolute ≤ 1e−6) and Φ > 1e−6 at ≥ 6 of the non-floor-limited
  endpoints.
- Endpoints with 1e−11 < max|R| ≤ 1e−4 and no further GN-SQP progress get an e23 guarded-GN polish on the active set.

### N5b (new registration, written after seeing 6/22 N5 runs; N5 continues unchanged as registered)
- **Observation that motivated it.** In all 6 finished N5 runs the trust radius collapsed to 1e−5 to 5e−5 with
  min gap = 0.25. Status is maxit or "trust region collapsed", with Φ reduced only from 2.4 → 2.0 (base1) and
  16.9 → 8.3 (cf0.06).
  - Diagnosis: the strict acceptance (true gap ≥ 0.25 − 1e−9) against second-order gap curvature caps steps at
    ~√(1e−9/κ). This is a Maratos-type effect, an optimizer limit.
- **Change** (everything else exactly as N5):
  - (i) **interior margin:** the QP uses g + G d ≥ 0.25 + ε, with ε = 1e−4;
  - (ii) **one second-order correction:** if a trial step fails only the gap test, re-linearise the gaps at p + d,
    re-solve the QP from p with the shifted constraint g + G d ≥ 0.25 + ε − (g(p + d) − g − G d), and re-test;
  - (iii) acceptance is unchanged: true Φ decreases and the true min gap is ≥ 0.25 − 1e−9.
- **Runs:** the same 22 starts, after N5 completes (4 cores).
- **Bar and readings:** as N5. The final gaps may sit up to 1e−4 above 0.25, which is irrelevant to the bar.
- If N5b also stalls (Δ < 1e−6 with s > 0.05), it is read as the third optimizer null. No further solver variants in
  this round.

#### N5b amendment after review (before any N5b run)
Review verdict: OK with amendments. All are adopted.
- **(a) Diagnosis corrected.**
  - The logs show Δ quartered early, then fixed for over 100 accepted iterations. The persistent tiny steps come from
    the N5 Δ-growth rule (it needs ρ > 0.75 **and** a step at the boundary), not only from gap rejections.
  - N5b uses the standard rule: accept if the true Φ decreases and the gaps are feasible; Δ ← min(2Δ, 1) if ρ > 0.75;
    Δ ← Δ/4 if ρ < 0.25.
  - The QP success flag is checked; a failed QP counts as a rejection.
  - Each iteration logs ρ, |d|∞/Δ, the QP status and the rejection cause.
- **(b) Adaptive margin.** ε_k = min(1e−4, 0.1·Δ·min_i‖G_i‖₁). If the QP is infeasible, retry with ε = 0; if it is
  still infeasible, Δ/4.
- **(c) Final phase.** After the main loop, up to 50 iterations with ε = 0, so that activity and s are measured against
  0.25 (endpoint evaluation unchanged).
- **(d) SOC wording.** Evaluate g(p + d) only; G stays at p. One SOC per iteration. If the SOC trial fails, Δ/4.
- **(e) Precedence.**
  - Positive bar: either N5 or N5b may supply the existence certificate.
  - Obstruction evidence: counted at a start only if **both** the N5 and N5b endpoints have s ≤ 0.05 (or absolute
    ≤ 1e−6) and Φ > 1e−6.
- **(f) Stall threshold.** The code stops at Δ < 1e−10 or after 300 iterations. "Third optimizer null" means: no start
  meets the bar, and ≥ 1 endpoint has s > 0.05.
- **Implementation note (before the N5b runs).** SLSQP returns status 8 ("positive directional derivative") with
  feasible, near-optimal d whenever ftol = 1e−30 cannot be reached; this was checked at Δ ∈ {1e−1 … 1e−4}. N5b
  therefore treats a QP as OK when status ∈ {0, 8} **and** the violation of the linear constraints and box is ≤ 1e−10.
  - N5 ignored the flag altogether, so its steps were unaffected.

## N5 primary result (22/22 runs; `runs/E23_spinor_gn/n5_*.json`)
- **No run meets the bar.**
  - 20/22 ended at maxit. 2 had the trust region collapse (cf0.1 and cf0.2 stall points; no progress).
  - Every endpoint sits on the gap wall (min gap 0.25000).
- **Φ: start → end.**
  - base1: 2.4 → 2.0 (stall start), 2.8 → 1.5 (original start);
  - cf starts: 11–23 → 4.3–12.4;
  - tensor starts: 0.51–0.83 → 0.49–0.76. Tensor stall and start points coincide, because the guarded runs stopped at
    iteration 0.
  - max|R| at the end is 0.15–0.59.
- **Δ remained 1e−5 to 5e−5** in the main runs. As the N5b review showed, this is the Δ-growth rule (diagnosis
  corrected there).
- **Endpoint KKT/probe evaluation (`e28b_endpoint.py`) is deferred** until N5b frees a core (4-job limit). The
  registered reading follows then.
- **Implementation note (endpoint probes).** N5b endpoints have up to 18 gaps within 1e−4 of the wall, so rejection
  sampling of directions with G d ≥ 0 never terminated (job killed). Probes now project each random direction onto the
  linearised cone (d = v + Gᵀλ, λ = NNLS(Gᵀ, −v)). The N5 endpoints were evaluated before this change. For them, both
  samplers satisfy the same constraint.

## N5 / N5b results (endpoint evaluation `e28b_endpoint.py`; `runs/E23_spinor_gn/n5{,b}_endpoints.json`)
- **Bar (existence of full second-order nulling): NOT met.** The best endpoint is N5b tensor18, with max|R| = 2.4e−2.
  - Spinor DIRS26 residuals are 1.5–2.3e−2 at the tensor starts (N5b), against 1e−10.
- **N5:** Φ 0.49–14.5. Every endpoint has s ≥ 0.75, and feasible probes decrease Φ: still not stationary.
- **N5b:**
  - Φ is 10–50× lower than N5: 8.2e−3 to 1.2e−2 from the tensor starts, 0.09–0.33 from base1 and cf.
  - The tensor residual rose from ~1e−3 to ~1e−2, so N5b trades tensor residual for spinor residual.
  - s ranges 0.004–1.0. Four endpoints have s ≤ 0.05 with no decreasing feasible probe: base1 stall/start, cf0.1
    start, cf0.3 stall. Their Φ is 0.09–0.32.
  - Tensor starts: s 0.12–0.16, with some decreasing probes.
- **Registered readings:**
  - **obstruction evidence: none.** The precedence rule (e) requires N5 and N5b to agree at a start, and no N5
    endpoint is stationary;
  - **third optimizer null: yes.** No start meets the bar, and ≥ 1 endpoint has s > 0.05.
- **Descriptive (not a registered claim).** Four N5b endpoints look like genuine constrained stationary points on the
  gap wall with Φ ≈ 0.1–0.3. The lowest residuals (Φ ≈ 0.008) sit near c ≈ 0.10–0.14.
- As registered, **no further solver variants this round.**

## N6: third-order Lorentz nulling of the tensor (Maxwell-like) sector on the tensor-null family (registered before any run)
- **Why.**
  - F52/F57: the tensor sector (T clusters, h = c·S, helicity ±1 cone plus a flat longitudinal band) is exactly
    nullable at second order, on a smooth ~21-dim family.
  - The spinor line is closed (F59).
  - Open question: can the photon-like sector also have zero O(k³) dispersion, so that Lorentz violation starts at
    O(k⁴)?
- **Conditions.** For each T-type tensor cluster (6 expected), each of its two cone bands (slope ±c) and k̂ ∈ {z, (110),
  (111)}: the Cauchy third-order coefficient c₃ (`e22.band_coeffs`, r = 0.02, M = 16) must be 0. That is 36
  eigenvalue-based, gauge-free residuals.
  - By O symmetry (F53 analogue): helicity-odd c₃ = ±(a + bΣk̂⁴), helicity-even c₃ = 0. So there are 12 independent
    conditions; the third direction is a check.
- **Step 1 (cheap): rank test at the 9 nodes.**
  - Directional derivatives of the 36 residuals along the orthonormal kernel K (dim 21–24) of [U1 first; tensor
    second; active gaps], by central differences (t = 1e−5).
  - Report the rank (singular-value gap), the effective number of independent conditions at the node (rank of the
    residual set), and f = the part of r₃ outside range(J₃K).
- **Step 2 (if rank(J₃K) ≥ 12 at ≥ 1 node).**
  - LM (e19 style, central-difference Jacobian over the 49 parameters) on [U1 first order; tensor second order
    (DIRS26); 36 c₃ residuals; gap penalty as `smooth_residuals`]. The spinor sector is ignored.
  - Starts: the 4 nodes with the largest rank margin. maxit 80, 4 parallel.
- **Bar ("photon sector Lorentz to O(k³)"; a second reviewer is needed for significance):**
  - at ≥ 1 endpoint: U1 ≤ 1e−10, tensor second order ≤ 1e−10 (DIRS26), and all c₃ ≤ 1e−8 on z/(110)/(111);
  - min gap ≥ 0.25;
  - independent check: c₃ re-extracted with r = 0.01, M = 32 on all DIRS26 directions ≤ 1e−7;
  - a direct eigenphase fit at |k| ∈ {0.005, 0.01, 0.02} along DIRS26 shows |ω ∓ c|k|| / |k|³ → 0, i.e. the
    residual scales as k⁴ (log-slope ≥ 3.8).
- **Control.** At the start node (c₃ ≠ 0), the same fit must show a k³ slope (2.8–3.2).
- **Meaning if met.**
  - The O-covariant automaton admits a Maxwell-like (helicity ±1, transverse) sector whose dispersion is linear to
    O(k³), with Lorentz violation first at O(k⁴), while the U1 first-order cone holds for all bands.
  - Not Lorentz invariance of the model (spinors still fail at O(k²)), not dynamics, not about the Engine.
  - Novelty: compare with the QCA theory of light (Bisio–D'Ariano–Perinotti 2016–17) and DP's Weyl-automaton O(k³)
    corrections.
- **Null:** no endpoint reaches the bar → report the minimum residual per block.

## N7 (secondary, descriptive): fixed-c profile of the best second-order residual
- After N6: N5b's GN-SQP with c frozen at c ∈ {0.06, 0.10, 0.15, 0.20, 0.25, 0.30}, from the 2 best N5b endpoints
  (tensor6, tensor0), with c set by a single projection step.
- Report Φ*(c) and Φ*(c)/c⁴. No bar.
- Question: does the obstruction shrink only as c → 0 (lattice artefact scaling)?

### N6/N7 amendment after review (before any registered run)
Review verdict: OK with amendments. All are adopted.
- **(a) Count corrected.**
  - There are 6 T clusters, but 2 of them are vec0 (h ≡ 0, flat). Only **4 cone (vec) clusters** remain. My first
    timing evaluation showed the same thing.
  - So: 24 residuals (4 clusters × 2 bands × 3 directions), **8 independent** (a, b per cluster), rank gate 8.
  - Helicity-even c₃ = 0 is **derived and checked**. c₃₊(−n̂) = −c₃₋(n̂), so the even part is odd on the sphere, and
    the lowest odd O-invariant has degree 9. Numerically the ± pairs are exactly opposite, and a + bΣk̂⁴ holds to 4
    digits.
- **(b) Spot check disclosed.**
  - The reviewer computed J₃K at node 0: rank **5 of 8** (singular values 4.6e−2 … 1.2e−3, then ≤ 1.9e−6), with 8.3%
    of r₃ outside the range.
  - **Rank < 8 is not a no-go** (F52 note 4a): it is first-order only.
  - **Step 2 runs regardless.** The rank only shapes the reading. The 3 deficit directions are reported (possible
    sum-rule identities).
- **(c) Residual and step.** The residual is Re c₃ (|c₃| is not smooth). Jacobian step t = 1e−4.
  - Accuracy: (r, M) = (0.02, 16), (0.01, 32) and (0.005, 32) agree to ≤ 9e−10.
- **(d) k⁴ check.**
  - Residual |ω − ω₀ ∓ c₁k|, with each band's own Cauchy c₁.
  - Float floor: points with residual < 1e−13 are dropped; a fit needs ≥ 2 points.
  - The control slope at node 0 is ≈ 3.00.
- **(e) Meaning narrowed.** A pass means "four helicity-±1 cone-band pairs (8 of the 24 tensor bands) linear to
  O(k³)".
  - The longitudinal, vec0 and A/E bands keep O(k²) curvature, and "transverse" holds only at O(k).
  - With ~20 free directions against 8 conditions, success is generic O(k³) improvement: **low novelty.**
  - U1 includes flat bands; the U1 sentence is corrected accordingly.
- **Step 2 details.**
  - Starts: the 4 nodes with the highest rank(J₃K) (ties broken by spread in c).
  - LM on [smooth_residuals (gap penalty + U1); tensor second order DIRS26; 24 Re c₃]. maxit 80, 4 parallel.
- **(f) N7.**
  - Warm-started continuation in c (from c = 0.10 up and down).
  - Stationarity s reported at each c, plus Φ/c² and Φ/c⁴. Gap compatibility is checked at c = 0.25–0.30.
  - N7 does not change F59.

## N6 step 1 result (`runs/E26_tnodes/n6_rank_*.json`)
- **Code error, recorded.** The code's rank cut (1e−6·σ₁ ≈ 5e−8) sat below the finite-difference noise (~2e−6), giving
  impossible ranks of 21–23. The rank is read from the **singular-value gap**: ~1e−3 down to ~2e−6, i.e. 3 decades.
  The code now uses the largest log-gap.
- **rank(J₃K):** 5 at nodes 0, 4, 6, 8, 12, 16, 18; 4 at node 10; 6 at node 14. Always < 8, which matches the
  reviewer's spot check at node 0.
  - Even part ≤ 5e−11, Im c₃ ≤ 8e−11, max odd c₃ 0.032–0.036.
  - f (outside range) with the gap rank will be recomputed when a core is free; the logged f used the wrong cut.
- **Reading (as amended):** first-order rank deficit of 2–4 against 8 conditions. Not a no-go.
- **Step 2:** launched from nodes 14 (rank 6), 16, 18 and 12, spanning c = 0.146–0.177.
- **N6 step 2, implementation error (recorded).** The node-16 run crashed at iteration 8: the number of detected cone T
  clusters changed at an FD-perturbed point (1269 vs 1275 residuals). `c3_res` now returns None unless exactly 4 cone
  clusters are found, and LM treats None as a rejected point. Node 16 was restarted from scratch; the other runs were
  unaffected.
- **Node 16 is unusable for N6.** After the guard, its restart stopped at iteration 0: the cone-cluster count changes
  under the 1e−4 FD step. It is replaced by node 8 (rank 5, c = 0.1547), the next start by the registered rule. This
  is recorded before node 8's results.
- **Root cause (node 8 failed the same way at iteration 0).** The cone-cluster test used slope > 1e−3. LM steps
  perturb U1 at ~1e−3, so vec0 (flat) clusters crossed the threshold. The threshold is now 0.03 (cone slope = c ≥ 0.05).
  Nodes 16 and 8 are rerun with it. Nodes 14, 18 and 12 are unaffected: their counts stayed at 4, since they did not
  crash.
- **Correction.** Nodes 14, 18 and 12 also crashed in the original launch (Traceback, same shape mismatch, at
  iterations 9–10). Before the crash they had stalled: c₃ was flat at 2.8–3.1e−2 and U1 at about 1e−3. They are rerun
  with the 0.03 threshold (14 and 18 now; 12 when a core frees up; log n6_lm_c.log).
- **Node 16 (rerun).** It stalled at iterations 8–11 (no accepted step; c₃ 1.03e−2, U1 9.7e−3, tensor2 2.2e−3). It
  then stopped on "cluster count changed" inside the FD Jacobian (h = 1e−4), i.e. a cluster-merge edge next to the
  stall point. Recorded as a stall, far from the bar.
- **f with the gap rank (rank rerun, `n6_rank_b.log`).** The fraction of c₃ outside range(J₃K) is 0.05–0.16 (node 14: 0.046; node 10: 0.159) at all
  nodes, i.e. 84–95% of c₃ is first-order removable. Ranks are unchanged.

## N7 implementation notes (before results)
- Script `experiments/e30_n7_cprofile.py`. It is N5b's GN-SQP unchanged (same Prob, residuals, FD, SOC, ε schedule,
  final ε = 0 phase) with d[48] = 0, so c is frozen. Per c: maxit 100 + 30 final iterations.
- c is set by one projection of p[48]. If that leaves the gaps infeasible, a **restoration step** (box LP maximising
  the linearised min gap, accepted only if the true min gap increases) runs before any Φ step. This was not in the
  registration. It is needed because N5b's acceptance requires a feasible iterate.
- s uses the KKT NNLS of e28b with the gradient restricted to the 48 free coordinates.
- Starts tensor6 and tensor0 (N5b start-mode endpoints, c ≈ 0.104).

## N6-KKT (own idea; pre-registered before running; reviewer pending)
- **Question.** Are the N6 LM endpoints (nodes 16, 8, 18, 14 and 12 when done) stationary points of the N6 objective?
  N6 has no hard constraints (gaps enter as a penalty), so the test is unconstrained.
- **Measures, at each endpoint p (`n6_lm_{i}.json`).**
  - J by central FD (h = 1e−4, as in N6) of the full N6 residual. s = ‖Jᵀr‖/(‖J‖_F‖r‖), plus ‖Jᵀr‖/‖r‖.
  - Gauss–Newton model decrease: the predicted decrease of the min-norm LS step, relative to Φ.
  - 20 random unit probes at 1e−4 in the 49-dim p-space, with the fraction that decrease Φ.
  - Block shares of Φ (U1/gap, tensor2, c₃).
  - Endpoints are taken as they are, even when FD hit the cluster-merge edge.
- **Bar.**
  - **"Local minimum"**: s ≤ 1e−3 and no decreasing probe.
  - **"Optimizer stall"**: s ≥ 0.1, or a GN predicted decrease ≥ 10% of Φ.
  - Anything else: inconclusive.
- **Meaning.** Even "local minimum" does not mean the c₃ = 0 target is impossible: it is local to the family branch.
  It does not change F59.

## N6 step 2 result (`runs/E26_tnodes/n6_lm_{16,8,18,14,12}.json`)
- All 5 runs (threshold 0.03) ended with "cluster count changed" in the FD Jacobian, after 12–24 iterations. Each had
  stalled with no accepted step for ≥4 iterations first.
- **max|c₃|: 2.0–2.5e−2 → 6.2e−3 to 1.03e−2.** The bar is 1e−8. **Bar not met at any node; the k⁴ check did not run.**
- **Trade-off.** LM bought the c₃ reduction by leaving the tensor-null family:
  - U1/gap block: ~1e−3 → 0.86–1.36e−2;
  - tensor second order: ~4e−4 → 1.1–2.4e−3;
  - c drifted from 0.146–0.177 to 0.098–0.121.
- **Reading.** No third-order-null point was found on or near the family. First-order removability is 84–95%
  (f = 0.05–0.16), but LM could not exploit it without breaking U1 and tensor second order.
  - This is not an obstruction proof (fourth optimizer-type null). N6-KKT asks whether the endpoints are stationary.

## N8 (own idea; pre-registered before running; reviewer pending): family-constrained c₃ descent
- **Motivation.** N6's unconstrained LM lowered c₃ only by leaving the tensor-null family (F60). N8 keeps U1 = 0 and
  tensor second order = 0 exactly, and moves only along the family.
- **Method.** Projected Gauss–Newton with retraction. At each iteration:
  1. K = orthonormal kernel of [tensor second order; active gaps] within the U1 tangent (e26b `kernel`, dim ~21).
  2. J₃K by central FD along K (t = 1e−4), as in N6 rank.
  3. z = −lstsq(J₃K, r₃), clipped to ‖z‖ ≤ Δ (Δ₀ = 0.02).
  4. Retract q = p + Kz onto the family with e19 `lm_combined(sectors=('tensor',), maxit=200)`.
  5. Accept if the retraction gives U1 and tensor2 ≤ 1e−10, all gaps ≥ 0.25 and max|c₃| decreases. Then Δ ← 2Δ (cap
     0.2); otherwise Δ ← Δ/4.
  - Stop at max|c₃| ≤ 1e−8, Δ < 1e−6, 60 iterations, or a change in the cone-cluster count.
- **Starts.** Nodes 14 (rank 6) and 0 (control node); nodes 4 and 6 if cores are free.
- **Bar.** As N6: max|c₃| ≤ 1e−8 on the family, then the registered k⁴ slope check (≥ 3.8), plus a second reviewer.
- **Report.** The c₃ trajectory, kernel dimension, c, and whether descent stalls with s₃ = ‖(J₃K)ᵀr₃‖/(‖J₃K‖‖r₃‖)
  small (a family-local minimum) or large.

### N6-KKT review (fresh reviewer) and decision
- **Verdict.** OK with amendments, but the reviewer's own 0.2 s check changes the reading of N6.
  - At the node 16 and 14 endpoints, one cone T cluster has slope **0.0300**, exactly the `tclusters` cutoff, and a
    second is at 0.0304.
  - The U1/gap block (9.74e−3 at node 16) ≈ c² − 0.03². LM gave up the U1 cone to flatten a cone band, which shrinks
    its c₃.
  - The "cluster count changed" stops are the cone count dropping 4 → 3 at the cutoff (6/98 and 13/98 ±h
    evaluations). The 18-cluster count did not change and no omegas merge.
  - Min dω is 0.247–0.249 < 0.25, so 6–7 hinge-penalty terms are active.
  - Correction: `lm_step2` returns at the first rejected step, so the logged iterations were accepted creeping steps
    at large λ, not "no accepted step".
- **Decision.** N6-KKT is **withdrawn before running**. Its endpoints sit on a heuristic classification wall, so no
  stationarity reading would be meaningful (the reviewer's point 7). The design question passes to N8, which keeps
  U1 = 0 exactly, so every cone slope equals c ≥ 0.05, well clear of 0.03.
- **N6 result reading corrected.** Part of the c₃ "reduction" in N6 comes from degrading a cone (smaller slope), not
  from third-order nulling. N6 is a null with an artefactual trajectory.
- **Amendments carried into N8.**
  - (i) Report c₃/c alongside c₃.
  - (ii) Cone criterion: slope ≥ c/2, checked at every accepted point.
  - (iii) Report all 6 T-cluster slopes, min dω and the active-gap count at the endpoint.

### N8 amendment after review (fresh reviewer; before any run). All amendments adopted.
- **A (blocking bug).**
  - Plain `lstsq` inverted FD-noise singular values (≤ 2e−6), which gives ‖z‖ ~ 1e3 along pure-noise directions.
  - Now: J₃K is truncated at the gap rank (largest log-gap, as in N6 rank). The step is a trust-region LM solve
    min‖J̃z + r̃‖ with ‖z‖ ≤ Δ, with λ found by bisection. Δ is updated with ρ = actual/predicted decrease
    (ρ > 0.75: 2Δ; ρ < 0.25: Δ/4).
- **1. Retraction.** Log d_ret = ‖q_ret − q‖ and the tangent mismatch ‖Kᵀ(q_ret − p) − z‖/‖z‖. Reject and shrink Δ if
  d_ret > 0.5‖Kz‖ or the mismatch is > 0.3.
- **2. Normalisation.**
  - The objective is r̃ = r₃/c, with the FD Jacobian of r₃/c. Accepted points need c ≥ 0.10.
  - **Bar:** max|c₃| ≤ 1e−8 **and** max|c₃|/c ≤ 1e−7 (on the family), then the registered k⁴ check and a second
    reviewer.
- **3. Active-set gaps.**
  - The kernel is that of [tensor second order] within the U1 tangent, without pinned gaps.
  - Gaps whose linearised value under the trial step falls below 0.25 + 1e−4 are added as equality rows (zero
    linearised change) and the step is re-solved, up to 5 rounds.
  - A gap at the wall leaves the active set when the unconstrained step increases it.
  - Acceptance: all gaps ≥ 0.25 − 1e−10, 18 clusters, 4 cone T clusters with slope ≥ c/2.
- **4. Predetermined-outcome guard: a separate structural outcome is registered.**
  - At every accepted point, record the gap rank and the deficit left-singular subspace U⊥ of J̃.
  - At the endpoint, run 10 random family probes. Each is a step t ∈ {1e−3, 1e−2} along a random kernel direction,
    then retracted. Report ‖U⊥ᵀ(r̃(q) − r̃(p))‖ against ‖r̃(q) − r̃(p)‖ at both t.
  - **"Structural obstruction"** is registered if all of the following hold:
    - the gap rank stays ≤ 6 at every accepted point;
    - ‖U⊥ᵀ r̃‖ at the endpoint is ≥ 0.5 × its value at the start, using the start U⊥ projected on both;
    - the t = 1e−2 probes change U⊥ᵀ r̃ by ≤ 1e−3 × ‖Δr̃‖.
    This is a stronger reading than an optimizer null. Anything else is an optimizer null or inconclusive.
- **5. Preflight**, stopping on failure of (a) or (e):
  - (a) retract at z = 0 returns p to ≤ 1e−10 and keeps c;
  - (b) J̃ at t = 1e−4 vs 3e−5 gives the same gap rank, with the largest principal angle of the top subspace ≤ 1e−2;
  - (c) the first step at Δ = 1e−3 has ρ ∈ [0.8, 1.2];
  - (d) node 14 reproduces rank 6;
  - (e) the cone-cluster count stays at 4 throughout.
  Note: the 1e−8 bar is only ~10× above the c₃ extraction error (≤ 9e−10).
- **6.** Accept on ‖r̃‖₂ and report max|c₃| separately.
- **N8 implementation note (smoke test at node 14, before the run).** Without pinned gaps the kernel is 29-dim
  (21 + 8 gaps at the wall). The gap rank of J̃ is **7** (σ: 0.39 … 2.7e−3, then 1.5e−5). Preflight (d) expected 6:
  that figure was for the gap-pinned kernel. The rank is recorded as found. The structural-outcome condition
  "rank ≤ 6" therefore already fails at node 14 unless the rank drops along the path.
- First trial step at Δ = 1e−3: 5 gaps pinned, predicted decrease 6e−4 of Φ̃.

## N7 result (`runs/E23_spinor_gn/n7_{tensor6,tensor0}.json`; descriptive, no bar)

| c | Φ* (tensor6 / tensor0) | max\|R\| | s | Φ/c² |
|---|---|---|---|---|
| 0.06 | 0.0085 / 0.0081 | 0.03 | 0.09–0.11 | 2.3 |
| 0.10 | 0.0075 / 0.0075 | 0.03 | 0.10 | 0.75 |
| 0.15 | 0.0085 / 0.0083 | 0.02 | 0.29 | 0.37 |
| 0.20 | 0.0081 / 0.0080 | 0.03 | 0.51–0.53 | 0.20 |
| 0.25 | 0.0145 / 0.0145 | 0.03 | 0.0004–0.0016 | 0.23 |
| 0.30 | 0.0350 / 0.0350 | 0.06 | 0.005 | 0.39 |

- All points ended at maxit, feasible, with min gap 0.25 at the wall. No restoration step was needed. The two starts
  agree to ≤ 5%.
- **Reading.**
  - For c ≤ 0.20, s = 0.09–0.53, so these Φ* are **upper bounds** (not stationary). For c ≥ 0.25 the endpoints are
    stationary (s ≤ 0.006) with Φ* = 0.0145 and 0.035.
  - Φ* is flat (~0.008) from c = 0.06 to 0.20, and **Φ/c² grows ~10× as c → 0.06**. So within this optimizer's
    reach the obstruction does **not** shrink like a lattice artefact (c² or c⁴) as c → 0.
  - This is descriptive only, with non-stationary points below 0.25. It does not change F59.
- **N8 implementation error (recorded).** The node 0 run reached maxit = 60, then crashed in the final `json.dumps` on a
  numpy bool. Its final p and the structural test were lost. Its log is kept as `n8_0_crashed.log`.
  - Last logged values: ‖r̃‖ 0.5212, max|c₃|/c 0.1666, c 0.1131, rank 7, s₃ 0.070.
  - Nodes 14, 4 and 6 had the same bug and were stopped. The serialiser is fixed (numpy scalars → Python). All four
    nodes are rerun with the identical registered settings.

## N9 (own idea; pre-registered before running; reviewer pending): a linear sum rule on the cone c₃/c?
- **Observation (N8 nodes 0 and 4, not a registered outcome).** Along accepted family paths of length ~3.8–3.9 in
  p-space, ‖r̃‖ fell 0.75 → 0.52, but the start-deficit projection ‖U⊥ᵀr̃‖ stayed at 0.1275 → 0.1275 (node 0) and
  0.2489 → 0.2486 (node 4). The probe ratios perp/full are ≤ 3.3e−4.
  - Hypothesis H9: the image of the tensor-null family in the 8-dim space of normalised cone coefficients
    x = (a_j/c, b_j/c)_{j=1..4} (c₃ = a + bΣk̂⁴, + band) lies in an affine hyperplane {wᵀx = w₀} with w₀ ≠ 0.
  - That would be a sum rule giving a lower bound ‖x‖ ≥ |w₀|/‖w‖ > 0, i.e. a structural obstruction to third-order
    nulling.
- **Data.** x at:
  - the 9 T-nodes;
  - the N8 endpoints;
  - 40 retracted random family probes at large steps (t ∈ {0.05, 0.1, 0.2, 0.3}, 10 each, from 2 nodes), each
    accepted only if U1 and tensor2 ≤ 1e−10 and gaps ≥ 0.25 − 1e−10.
  - (a, b) come from a least-squares fit of the 3 directions (z, 110, 111) with Σk̂⁴ = 1, 1/2, 1/3; the fit residual
    is reported.
  - Clusters are ordered by ω (the same 4 cone clusters).
- **Test.** Center the x points and take the SVD, giving σ₁ ≥ … ≥ σ₈.
  - **H9 supported:** σ₈/σ₁ ≤ 1e−3 with σ₇/σ₈ ≥ 30, and the fitted w₀/(‖w‖·rms‖x‖) ≥ 0.1, i.e. the hyperplane misses
    the origin. Then w is reported and checked on 10 fresh held-out probes: |wᵀx − w₀| ≤ 1e−3·|w₀|.
  - **H9 rejected:** σ₈/σ₁ ≥ 1e−2.
  - Otherwise inconclusive.
- **Caveat.** Probes stay within one connected family branch reachable by retraction. Cluster ordering must be
  stable (a reorder is reported and the run is stopped).

## N8 result (`runs/E26_tnodes/n8_{14,0,4,6}.json`, rerun after the serialisation fix)

| node | ‖r̃‖ start → end | max\|c₃\|/c | c | ranks seen | ‖U⊥ᵀr̃‖ start → end | t = 1e−2 probe perp/full | s₃ end |
|---|---|---|---|---|---|---|---|
| 14 | 0.736 → 0.5211 | 0.1666 | 0.1130 | 6, 7 | 0.0574 → 0.0574 | 2.6e−4 | 0.069 |
| 0 | 0.752 → 0.5212 | 0.1666 | 0.1131 | 6, 7 | 0.1275 → 0.1275 | 1.9e−4 | 0.070 |
| 4 | 0.753 → 0.5211 | 0.1666 | 0.1130 | 6, 7 | 0.2489 → 0.2486 | 3.3e−4 | 0.070 |
| 6 | 0.783 → 0.5211 | 0.1666 | 0.1130 | 6, 7 | 0.1659 → 0.1659 | 1.5e−4 | 0.070 |

- **Preflight.**
  - (a) passed at all nodes (move ≤ 5e−11).
  - (b) passed only at node 14. Nodes 0 and 6 had angles 0.017 and 0.029; node 4 had rank 7 vs 6 at t = 3e−5. The 7th
    singular value is near FD noise at some nodes.
  - (c) first-step ρ = 1.000 at all nodes.
  - (e) the cone count stayed at 4.
- **All 4 starts converge to the same endpoint:** c = 0.1130, ‖r̃‖ = 0.5211, max|c₃| = 1.88e−2, max|c₃|/c = 0.1666.
  The descent was creeping at maxit = 60 (s₃ = 0.07, not stationary).
- **Bar not met** (1e−8 vs 1.9e−2).
- **Registered structural outcome: NO** at all nodes. The rank reached 7 > 6. The other two conditions held:
  - perp invariant along paths of length ~3.8;
  - probe ratios ≤ 3.3e−4.
- **Reading.** A fifth optimizer-type null. But family-constrained descent from 4 different starts reaches **one
  common point** with c₃/c far from 0. And the start-deficit component of r̃ is conserved to ≤ 3e−3 relative along
  every path. Whether this is a real sum rule is tested by N9 (pre-registered, under review).

## N8b (descriptive extension; registered before running)
- **Question.** Is the common N8 endpoint a family-local minimum of ‖r̃‖, or did the descent only stop at maxit?
- **Method.** The same code continues from `n8_14.json` and `n8_6.json` endpoints with maxit = 300. The CLI gains
  only a start file and maxit; the method is unchanged. Preflight and the structural test are recomputed there.
- **Report.** Final ‖r̃‖, max|c₃|/c, c, s₃ trajectory and status. No bar.
  - **Local minimum:** s₃ ≤ 1e−3 or "trust region collapsed" with s₃ ≤ 1e−2.
  - **Still creeping:** otherwise.

### N9 review (fresh reviewer) and amendment (before any N9 run). All amendments adopted.
- **Reviewer findings (its own checks, scratch scripts).**
  - At all 4 N8 points: helicity-even ≤ 5e−10 and the (a, b) fit residual ≤ 4e−10. So U⊥ = 16 trivial directions
    plus one normal n, and "perp" is |n·r̃|.
  - J in x-space: σ = 0.56, 0.29, 0.067, 0.026, 0.008, 0.006, **6e−4** (2.75e−4 at node 4), then 2e−6. That is
    effectively a 2D near-null plane.
  - The four N8 runs are **one chord**: starts are 0.01 apart in x, ends 5e−4 apart. Their start normals differ by
    ~23° within the plane. The "invariance" is that this chord is nearly orthogonal to the plane, **not** evidence of a
    single hyperplane.
  - Shared direction (within 1.7°): w·x 0.02929 → 0.02946, offset ratio **0.077** (< 0.1). Σ_j c₃,z/c goes
    −0.6101 → −0.6093 (near-invariant, not exact).
  - **Analytic.** Unit face shifts give D³ = Σk̂⁴·D along z, 110 and 111, i.e. a **lattice baseline
    c₃/c = −Σk̂⁴/6** (a = 0, b = −1/6). The endpoint mean b is −0.169.
    - This explains my earlier "1/6" note: the family endpoint sits near the pure-lattice value.
    - det U gives Σ_bands c₃ = 0 (helicity-even only), so it cannot bind x. No exact cone-only rule was found. The
      identity od_z − 4·od_110 + 3·od_111 = 0 is homogeneous (w₀ = 0).
- **Amended N9 design.**
  1. **Prespecified normals, frozen before probes.** n₀ and n₄ are the x-space left-null directions (7th left
     singular vector) of J at the node 0 and node 4 N8 starts, recomputed in the script before any probe. Test
     statistic per normal: std(w·x)/rms‖x − x̄‖ over held-out probes.
  2. **Data independence.** Probes come only from nodes 8, 10, 12, 16 and 18 (not 0, 4, 14 or 6, which were N8
     starts). Near-duplicate nodes in x are reported first.
  3. **Probes.** t ∈ {0.05, 0.1, 0.2}, 10 accepted per (node, t), i.e. 150 total.
     - Accepted if U1 and tensor2 ≤ 1e−10, 4 cone clusters, and c ≥ 0.10. No gap requirement (an identity does not
       need it); gaps are reported. The reject rate is reported.
     - Cluster identity by irrep label plus circular-ω continuity from the base node.
  4. **Cloud SVD.** All σ₁…σ₈ are reported. Coverage requires σ₆/σ₁ ≥ 1e−2; otherwise sampling is degenerate and the
     result inconclusive.
  5. **Outcomes.**
     - **H9 supported (for a prespecified normal):** statistic ≤ 1e−3 and |mean w·x| ≥ 100·std(w·x).
     - **H9 rejected:** statistic ≥ 1e−2 for both n₀ and n₄, **and** σ₈/σ₁ ≥ 1e−2 (no other flat direction).
     - Otherwise inconclusive; the plain-SVD σ₇ and σ₈ normals are reported descriptively.
  6. **Descriptive.**
     - Per-cluster deviation of (a, b)/c from the lattice baseline (0, −1/6) over the cloud.
     - A fourth direction (1, 2, 3)/√14 (Σk̂⁴ = 1/2), checking a + bΣk̂⁴ beyond the 3 symmetric rays.
     - The bound converted to max over directions of |a + bΣk̂⁴|.
- **N9 correction before probes.**
  - The N8 U⊥ normal is the **σ₈** left singular vector (σ₈ ≈ 4–5e−6). σ₇ (6.3e−4 and 2.8e−4) is the weak 7th
    direction. Both n₇ and n₈ at nodes 0 and 4 are tested (4 prespecified normals). "Supported" may come from any of
    them; "rejected" uses n₈ at both nodes plus σ₈/σ₁ of the cloud.
  - The normals were frozen in `runs/E26_tnodes/n9_normals.json` before any probe. Node 0 σ =
    0.558 … 0.0058, 6.3e−4, 4.2e−6; node 4 similar. The n₀–n₄ angle is 23–24° for both n₇ and n₈ (as the reviewer
    found).
  - Script: `experiments/e33_n9_sumrule.py`. Probes: nodes {8, 10, 12} and {16, 18} on 2 cores.

## N8b result (`runs/E26_tnodes/n8b_{14,6}.json`)
- Both continuations ended with **trust region collapsed**: node 14 after 58 iterations, node 6 after 68.
  - ‖r̃‖ 0.52114 → 0.52112, max|c₃|/c = 0.16662, c = 0.1130.
  - s₃ = 0.069 at collapse; the last rejection was "no decrease" at Δ ~ 1e−7.
  - The pinned-gap set jumps between 7 and 10, with 6 (node 14) and 3 (node 6) gaps at the wall at the end.
- **Registered reading: "still creeping"** (s₃ > 1e−2), i.e. **not** a smooth family-local minimum.
- **Descriptive.** Collapse with large s₃ and an oscillating active set points to a **nonsmooth corner of the
  gap-wall constraints**, not a smooth stationary point. The common N8 point is where the descent jams against
  several 0.25 gap walls.

## N10 (own idea; diagnostic; pre-registered before running; reviewer pending): is the 0.25 gap rule what blocks c₃?
- **Motivation.** N8 and N8b jam at a corner of several 0.25 gap walls (s₃ = 0.07, not stationary).
- **Method.**
  - The N8 code is unchanged except that the gap floor is the module constant E17.GAP. The literal 0.25 in
    `e32_n8_family.py` (active set, acceptance, wall count) is replaced by E17.GAP; at 0.25 the behaviour is
    identical.
  - E17.GAP also sets the hinge penalty in the retraction.
  - Runs: floor 0.20 and 0.15, each from (i) the common N8 endpoint `n8_14.json` and (ii) the node 14 T-node start.
    maxit 60, all else as N8.
  - Points with gaps < 0.25 violate the model's registered gap rule. **This is a diagnostic only**; nothing found
    here counts toward any bar.
- **Readings** (on final max|c₃|/c, compared with N8's 0.1666):
  - **"Gap rule binding":** at floor 0.20, max|c₃|/c ≤ 0.08 from either start.
  - **"Not binding (intrinsic)":** ≥ 0.15 at both floors from both starts.
  - **"Partly binding":** otherwise.
  - Also reported: s₃, the walls touched and whether descent becomes smooth (s₃ → 0).

### N10 review (fresh reviewer) and amendment (before any run). All amendments adopted.
- **Floor consistency confirmed.** Every gap check on the N8 path reads E17.GAP at call time (hinge, trial, acceptance,
  wall count). The hard-coded 0.25 in e26 `gap_rows` and e19/e27/e28 is off the path. Cluster detection does not
  depend on the floor.
- **Outputs.**
  - A wrapper `e34_n10_gapfloor.py <floor> <end|start>` sets E17.GAP and writes
    `n8_g<floor>_<end|start>_14.json`. This **avoids overwriting N8 evidence** (the reviewer caught that the default
    tag would have).
  - The JSON records GAP. T-cluster ω is logged per accepted point. Walls are listed as adjacent cluster-pair
    indices.
  - **Control:** floor 0.25 from both starts (6 runs in total).
- **Reject causes split** in `e32` `accept_ok`: clusters / U1/tensor / gap / c<CMIN / cone. Behaviour is unchanged;
  only the labels are new.
  - **c-floor confound:** if late rejections are mainly c < CMIN, or the final c ≤ 0.101, the reading is "confounded
    by c floor".
- **Readings tightened.**
  - **"Binding"** needs max|c₃|/c ≤ 0.08 at floor 0.20 **and** a monotone fall 0.25 → 0.20 → 0.15, with walls
    re-forming at the new floor.
  - **"Not binding (intrinsic)"** needs ≥ 0.15 at both floors **and** stationarity: s₃ ≤ 1e−2, or trust-region
    collapse with no gap at the new floor. Otherwise "inconclusive (creeping)".
  - Also reported: ‖r̃‖/0.550 (the pure-lattice norm) and each band's deviation from −Σk̂⁴/6.
- **Reviewer context.**
  - At the N8 endpoint, 11 of 18 clusters form an evenly spaced comb exactly 0.25 apart. The floor almost certainly
    binds, so only the size of the effect is informative.
  - max|c₃|/c = 0.16663 is one T2 z-band at the lattice baseline. ‖r̃‖ = 0.521 is only ~5% below the lattice norm
    0.550.
- **Extraction check:** at the endpoint with the smallest gaps, c₃ is compared between `band_coeffs` r = 0.01 and
  r = 0.02.

## N9 result (`runs/E26_tnodes/n9_result.json`; 150 held-out probes from nodes 8, 10, 12, 16 and 18)
- **Registered verdict: inconclusive (coverage).**
  - Cloud σ/σ₁ = 1, 0.80, 0.21, 0.12, **3.7e−3, 3.2e−3, 2.0e−3, 4.0e−4**. The coverage condition σ₆/σ₁ ≥ 1e−2 fails
    (3.2e−3). At probe steps t ≤ 0.2 the family's image in x-space is effectively **4-dimensional**, with 4 thin
    directions.
  - Reject rate: 3 of 153 (retraction). Nearest pair of base nodes: Δx = 0.040.
- **Prespecified normals** (std(w·x)/rms Δx):
  - n₇@0: 0.054; n₈@0: 0.021; n₇@4: 0.042; n₈@4: 0.042. All > 1e−3, so **none is invariant** over independent nodes.
  - The N8 "perp invariance" is therefore path-specific, as the reviewer read it.
  - "Rejected" is not reached: it also requires σ₈/σ₁ ≥ 1e−2, and σ₈/σ₁ = 4e−4.
- **Descriptive.**
  - The a + bΣk̂⁴ form holds to ≤ 5.4e−10 on the 3 symmetric rays, and to **≤ 6.8e−10 on the generic direction
    (1, 2, 3)/√14**. This confirms F53's form beyond the fitted rays.
  - Cluster means (a/c, b/c): (−0.218, 0.079), (−0.229, 0.106), (−0.016, −0.163), (−0.068, −0.113). Clusters 3 and
    4 lie near the lattice baseline (0, −1/6); clusters 1 and 2 are far from it.
  - The smallest max|c₃|/c over all probes is **0.173**; no probe beats N8's 0.1666.
- **Reading.**
  - No single-hyperplane sum rule is supported. The family's c₃ image is thin (rank ~4 at the scale of the probes),
    so plain sampling cannot separate a curved 4-dim image from additional flat constraints.
  - The structural question is open, but N9 found no linear rule.
- **N9 descriptive addendum (post-hoc, from the same 155 points; not a registered outcome).** Per-direction
  c₃/c (+ band):

  | cluster | z | 110 | 111 |
  |---|---|---|---|
  | 1 | −0.143 … −0.132 | −0.215 … −0.160 | −0.242 … −0.167 |
  | 2 | −0.126 … −0.121 | −0.205 … −0.150 | −0.232 … −0.159 |
  | 3 | −0.199 … −0.171 | −0.100 … −0.095 | −0.075 … −0.060 |
  | 4 | −0.202 … −0.172 | −0.133 … −0.111 | −0.119 … −0.090 |

  - **Every component keeps one sign and stays ≥ 0.06 from zero** over the sampled family.
  - Lattice baseline magnitudes: 0.167, 0.083, 0.056.
  - At the N8 and N10 endpoints the z-components of clusters 3 and 4 sit at |c₃/c| = 0.166–0.167, i.e. at the
    lattice baseline.
  - A sign-definite bound would be a structural no-go for third-order nulling. This is a hypothesis for a future
    pre-registration, not a result.

## N11 (own idea; pre-registered before running; reviewer pending): can a single cone c₃/c component reach zero?
- **Hypothesis H11** (from the N9 addendum): on the tensor-null family each + band component c₃/c (4 clusters ×
  {z, 110, 111}) keeps one sign and is bounded away from zero.
  - If even one component cannot reach 0, third-order nulling is impossible on the family. That would be a
    structural no-go, stronger than the optimizer nulls F60/F62.
- **Method.** N8's projected descent (same kernel, retraction, acceptance and gap floor 0.25, c ≥ 0.10) on a
  **scalar** objective ½(c₃,ⱼ/c)², for the 3 components closest to zero in N9:
  - cluster 3 along 111 (−0.060);
  - cluster 4 along 111 (−0.090);
  - cluster 3 along 110 (−0.095).
  Each starts from the N9 base node with the smallest |value|, maxit 60. Scalar mode: no rank truncation; the TR step
  is along the gradient with an LM model.
- **Readings.**
  - **H11 rejected:** any component reaches |c₃,ⱼ/c| ≤ 1e−3 at an accepted family point.
  - **H11 supported (locally):** all 3 end at ≥ 0.03 with s = ‖∇‖/(‖J‖‖r‖) ≤ 1e−2 or trust-region collapse, and the
    reject causes are not dominated by c < CMIN.
  - Otherwise inconclusive.
- **Limits.** Local search on one connected family branch. "Supported" is not a proof. The c and gap floors are
  reported as possible confounds, as in N10.

### N11 review (fresh reviewer) and amendment (before any run). All adopted, except where noted.
1. **(Blocking) Stationarity.** For a scalar residual s ≡ 1, so the planned test was empty.
   - Replaced by a KKT test. The free-subspace gradient ‖P_free∇_K(c₃ⱼ/c)‖ must be ≤ 1e−2 × its start value. P_free
     is the kernel minus the pinned gap and c rows.
   - NNLS multipliers are reported for the pinned gaps and the c bound.
   - Trust-region collapse alone is **not** stationarity.
2. **(Blocking) Floors.** Every run is done at floors A (gap 0.25, CMIN 0.10) and B (gap 0.15, CMIN 0.06); the
   parametrisation keeps c ≥ 0.05.
   - New outcome **"floor-bound"**: the support level is met only with floors A, or the minimiser sits on a floor.
   - **"Supported"** only if |c₃ⱼ/c| ≥ 0.03 at a KKT point under floors B. Even then it is stated as local, for
     c ≥ 0.05.
3. **Rejection.**
   - H11 is also rejected on a sign change between accepted points, confirmed by bisection along the retracted
     segment to |value| ≤ 1e−3.
   - Clusters are tracked with N9's `matched` (irrep + ω continuity). The cone check is kept. The endpoint is checked
     with `band_coeffs` at r = 0.02 vs 0.01.
4. **Start values** (the −0.060/−0.090/−0.095 came from probe points whose p was not saved) are replaced by
   amendment 5.
5. **Selection.**
   - The linearised distance |rⱼ|/‖P_free∇rⱼ‖ is computed for all 12 components at nodes 8, 10, 12, 16, 18 and the
     N8 endpoint, and saved before any descent run (`n11_select.json`).
   - The 3 components with the smallest distance are run, each from its 2 nearest nodes, under both floor settings:
     12 runs.
6. **Analytic note (reviewer, hand derivation, not FD-checked).** The coin contribution splits into the lattice term
   (s³ − ⟨K³⟩)/6, a negative-definite csc² term, and an indefinite remainder that cancels 35–65% of it. So there is no
   sum-of-squares sign argument. Logging the three parts along paths is **not implemented**: the formula is not
   verified. This is noted as a deviation.
7. **Risk acknowledged:** toward "supported". It is controlled by 1, 2 and 5.
- **N11 selection (`n11_select.json`, before any descent run).** The plan is components 2 (cluster 1, 111), 5
  (cluster 2, 111) and 4 (cluster 2, 110), each from n8end and node 8 or 16. Minimum linearised distances: 0.080,
  0.093, 0.246.
- **Disclosed before descent: the addendum's sign claim does not hold globally.**
  - At the N8 endpoint, components 2 and 5 are **+0.0075 and +0.0117**. In the N9 cloud they were −0.24 … −0.17.
    So the N8 path (a chain of accepted family points) already crossed zero in these components. The N9 cloud never
    visited that region.
  - I missed this in the earlier N8/N10 printout (the e[0] band showed −0.0075). The addendum's "every component
    keeps one sign" is true only of the N9 cloud.
  - The registered N11 runs go ahead unchanged. Rejection of H11 (one component reaching |y| ≤ 1e−3) is now
    expected; one zero component does not imply full c₃ nulling.

## N11 result (`runs/E26_tnodes/n11_2_n8end_A.json`)
- **H11 rejected** (the registered rule: any component reaches |c₃ⱼ/c| ≤ 1e−3 at an accepted family point).
  - Component 2 (cluster 1, 111, + band) from n8end under floors A went 0.00752 → **1.8e−5** in 3 iterations, at
    c = 0.1166.
  - Accepted point: U1 and tensor2 ≤ 1e−10, gaps ≥ 0.25, 4 cones. Extraction check r = 0.01 vs 0.02: 3.5e−11.
- **The remaining 11 runs were cancelled** after this result. The registered outcome is decided by one rejection; the
  method is unchanged and the cancellation is recorded here. The partly started run 2/n8end/B was discarded unread.
- **Reading.** Single cone c₃/c components **can** vanish on the family, so no sign-definite no-go exists at the
  level of individual components. Full nulling needs all 8 (a, b) to vanish together; N8 and N10 show the joint
  descent jamming at ‖r̃‖ ≈ 0.51–0.52.
  - The third-order question stays open: no optimizer reached it, and neither N9 nor N11 found a structural
    obstruction.

## N10 result (`runs/E26_tnodes/n8_g{0.25,0.2,0.15}_{end,start}_14.json`)

| floor | start | status | c | ‖r̃‖ | max\|c₃\|/c | s₃ | walls at end | rejects |
|---|---|---|---|---|---|---|---|---|
| 0.25 (control) | end | TR collapsed | 0.1130 | 0.5211 | 0.1666 | 0.069 | – | reproduces N8b |
| 0.25 (control) | start | maxit | 0.1130 | 0.5211 | 0.1666 | 0.070 | – | reproduces N8 node 14 exactly |
| 0.20 | end | maxit | 0.1041 | 0.5100 | 0.1668 | 0.034 | 0 | no decrease 12 |
| 0.20 | start | maxit | 0.1040 | 0.5100 | 0.1668 | 0.034 | 0 | no decrease 10, c<CMIN 1 |
| 0.15 | end | TR collapsed | 0.1000 | 0.5034 | 0.1674 | 0.017 | 1 | **c<CMIN 17** |
| 0.15 | start | TR collapsed | 0.1000 | 0.5033 | 0.1674 | 0.019 | 1 | **c<CMIN 16** |

- Extraction check at a 0.15 endpoint: r = 0.01 vs 0.02 differ by 3.0e−10.
- **Registered verdict: inconclusive.**
  - "Binding" fails: 0.1668 > 0.08 at floor 0.20, with no dose response.
  - "Not binding" lacks stationarity at 0.20 (creeping, s₃ = 0.034, no gap at the wall) and is **c-floor confounded**
    at 0.15 (c = 0.1000, rejects all c < CMIN).
- **Descriptive.**
  - Lowering the gap floor does **not** lower max|c₃|/c at all (0.1666 → 0.1668 → 0.1674). ‖r̃‖ falls slightly
    (0.521 → 0.510 → 0.503).
  - At floor 0.20 no gap is at the wall, yet descent still creeps. So the jam seen in N8b is not only the gap corner.
  - The max component stays at the lattice-baseline z-band of clusters 3 and 4.

## N10b (extension of N10; registered before running)
- **Purpose.** Remove the c-floor confound at gap floor 0.15.
- **Method.**
  - Identical to N10 (reviewed design) with CMIN = 0.06, i.e. N11 review floor setting B; the parametrisation keeps
    c ≥ 0.05.
  - **maxit 150** instead of 60 to address creeping. This is declared before running.
  - Starts: end and start (node 14). Wrapper `e34_n10_gapfloor.py 0.15 <end|start> 0.06 150`, tag
    `_g0.15_c0.06_<which>`.
- **Readings.** As N10: "binding" if max|c₃|/c ≤ 0.08; "not binding" if ≥ 0.15 with stationarity and c not at its
  floor. Otherwise inconclusive.

## N10b result (`runs/E26_tnodes/n8_g0.15_c0.06_{end,start}_14.json`)
- Both runs ended with TR collapsed (57 and 69 iterations): **c = 0.0600 at the new floor**; rejects mostly c < CMIN
  (17 and 14).
  - ‖r̃‖ = 0.5024, max|c₃|/c = **0.1646**, s₃ = 0.013, walls 1 and 0.
- **Registered verdict: inconclusive (c-floor confounded again).** Whenever allowed, descent drives c to its floor.
- **Descriptive, combining N8, N10 and N10b.** Along the family descent, max|c₃|/c stays at **0.165–0.167** while c
  runs from 0.146 to 0.060, and ‖r̃‖ improves only 0.75 → 0.50.
  - So c₃ ∝ c with a ratio near the lattice baseline 1/6: no sign of c₃/c → 0 at any c in reach.
  - Lowering the gap or c floors does not change this.

## N13 (descriptive, no bar; registered before computing): coin correction to c₃/c versus c
- **Data.** Saved family points only, no new descent: T-nodes 0, 4, 6, 8, 10, 12, 14, 16, 18 (c = 0.146–0.207) and the
  N8, N10 and N10b endpoints (c = 0.113, 0.104, 0.100, 0.060).
- **Per point.** All 12 + band c₃/c values (clusters matched as in N9), and their deviation from the lattice baseline
  −Σk̂⁴/6 + c²/6 (the reviewer's lattice term).
- **Report.** max and rms deviation against c, with a log–log slope. A slope ≈ 2 would mean the coin correction to
  c₃/c is O(c²), so c₃/c → −Σk̂⁴/6 ≠ 0 as c → 0. That would make third-order nulling impossible near the continuum
  limit on this family.

## N13 result (`runs/E26_tnodes/n13.json`; descriptive)
- **T-nodes** (c = 0.146–0.207): max|c₃/c| = 0.175–0.240. Deviation from the lattice term −Σk̂⁴/6 + c²/6: max
  0.12–0.19, rms 0.064–0.091.
- **Descent endpoints:**

  | point | c | max\|c₃/c\| | rms deviation |
  |---|---|---|---|
  | N8 | 0.113 | 0.1666 | 0.041 |
  | N10 0.20 | 0.104 | 0.1668 | 0.041 |
  | N10 0.15 | 0.100 | 0.1674 | 0.041 |
  | N10b | 0.060 | 0.1646 | 0.042 |

- **Reading.**
  - Along the descent path the coin correction is **flat in c** (rms 0.041–0.042 as c falls 0.113 → 0.060). So it
    is O(1), not O(c²).
  - The pooled log–log slope of 0.80 mixes two regions (T-nodes vs the descent path) and is not meaningful.
  - The family's coin part does not vanish as c → 0, and it never cancels the lattice baseline in all components
    together. The max component (a z-band at ≈ 1/6) is the one the coin barely touches.

## N14 (descriptive, no bar; registered before computing): coin sensitivity of each cone c₃/c component
- **Question.** The z-bands of clusters 3 and 4 sit at the lattice value ≈ 1/6 through every descent. Is that because
  they are insensitive to the coin altogether, or only within the family?
- **Method.** At the N8 endpoint and T-node 14, for all 12 + band components y_j = c₃,ⱼ/c, compare:
  - ‖∂y_j/∂p‖ over the full 49-dim parameter space (central FD, h = 1e−5);
  - ‖P_K ∂y_j/∂p‖ within the family kernel.
- **Report.** Both norms per component and their ratio.

## N14 result (`runs/E26_tnodes/n14.json`; descriptive)
- **Axial (z) components, all 4 clusters, at both points:**
  - full-space ‖∂y/∂p‖ = **0.58–0.83**, the largest of all 12 components;
  - within the family **0.005–0.014**, i.e. ratio **0.01–0.02**.
- **110 and 111 components:** family/full ratio 0.03–0.36 (largest for clusters 1 and 2).
- **Reading.**
  - The constraints that define the family (U1 + tensor second order = 0) almost **lock the axial third-order
    coefficients**. The coin moves them strongly in general, but hardly at all along the family.
  - Consistent with the N9 cloud: z spans are only 0.005–0.030.
  - Not an exact identity: the ratio is 1–2%, not 0. So it is a near-degeneracy.
- **Consequence.**
  - The max component (z-band ≈ 1/6) cannot be reduced on the family without leaving it.
  - That explains why every family-constrained descent (N8, N8b, N10, N10b) stays at max|c₃|/c ≈ 1/6, and why
    unconstrained LM (N6) lowered c₃ only by breaking U1 and tensor second order.
  - Third-order nulling on the tensor-null family therefore needs ~12–33 units of family motion in the z-components (linear extrapolation)
    (|y| ≈ 0.17 at gradient 0.005–0.014), far outside the explored scale.
  - This is strong evidence, not proof, that it is unreachable on this family.

## Round 8, batch after the 22:55 instruction: N15 (analytic), N16 and N17 (own ideas). Pre-registered before running; one reviewer for the batch.

### N15 (analytic, F67): exact third-order formula and the origin of the axial lock
- **Exact identity** (unitary U(κ) = e^{−iκD}U₀, D = k̂·N′): if Uψ = e^{−iω}ψ, then ω′ = ⟨ψ|D|ψ⟩. So
  - c₂ = Re⟨ψ′|D|ψ⟩;
  - c₃ = (1/3) Re(⟨ψ″|D|ψ⟩ + ⟨ψ′|D|ψ′⟩).
  - Off-cluster components: ⟨m|ψ′⟩ = ⟨m|(D − ω′)|ψ⟩·(i/2·cot(θ_m/2) − 1/2), with θ_m = ω_m − ω.
  - In-cluster components fixed by degenerate perturbation theory (H1, then e19 M).
- **Step 1 (numeric, bar).** Implement c₃ from this formula and compare with the Cauchy extraction (`band_coeffs`) on
  all 24 cone values at 5 family points. **Bar: max difference ≤ 1e−8.**
- **Step 2 (only if step 1 passes; descriptive).** Split the axial (z, D³ = D) c₃ into:
  - the lattice term −c(1 − c²)/6;
  - the inter-cluster |⟨m|D|ψ⟩|² terms;
  - the in-cluster terms.
  Then ask which terms are fixed by the family constraints, i.e. are functions of U1 data and tensor c₂ = 0 along z.
  The aim is an analytic statement explaining the 1–2% family gradient. If no such statement emerges, report the
  decomposition only.

### N16 (own idea; descriptive Pareto front): the cost of leaving the family
- **Question.** How much tensor second-order violation is needed to lower max|c₃|/c (N6 did so only by also breaking
  U1)?
- **Method.**
  - Keep U1 exact (retraction e19 `lm_combined(sectors=())`, U1 + gap hinge only, floor 0.25, c ≥ 0.10).
  - Minimise ‖r̃‖² + λ‖t₂/c²‖² in the U1 tangent: TR-LM, retraction, acceptance as N8 without the tensor2 condition.
  - λ ∈ {10, 1, 0.1, 0.01}, from the N8 endpoint. maxit 60.
- **Report.** max|c₃|/c and max|t₂| at each λ: a Pareto front. No bar.
  - Reading: if max|c₃|/c ≤ 0.01 needs max|t₂| ≳ 1e−3, the second- and third-order targets are in direct conflict
    near this family.

### N17 (own idea; cheap independent check of N11): eigenphase k⁴ fit at the N11 zero
- At the N11 endpoint (component cluster 1 / 111 / + band, c₃/c = 1.8e−5): fit ω(k) − ω₀ − c₁k − c₂k² from direct
  eigenphases of U(k) (`qca.dispersion.U_of_k`) for k = 10^{−3…−1.5}, using that band's own Cauchy c₁ and c₂.
- **Bar.** log–log slope ≥ 3.8 for the target band. The control band (cluster 1 / z, c₃/c ≈ −0.149) must give a
  slope of 2.8–3.2. Points below 1e−13 are dropped (float floor).
- **N15 implementation note (smoke test before review; not counted toward the bar).**
  - Verified U(k) = e^{−iκD}U₀ with D diagonal (|Δ| = 6e−17), and D³ = Σk̂⁴·D for the face shifts (8e−17).
  - `experiments/e38_n15_c3exact.py` implements c₁, c₂ and c₃ from ω′ = ⟨ψ|D|ψ⟩ with the parallel-transport gauge.
    ψ′ off-cluster comes from order 1, in-cluster from order-2 solvability; ψ″ off-cluster from order 2, and the gauge
    part is −s‖ψ′‖².
  - At the N8 endpoint, clusters 1–2 × 3 directions: c₃ matches `band_coeffs` to **≤ 7e−11**; c₂ comes out at float
    zero (≤ 2e−15).

### Review of N15–N17 (one fresh reviewer for the batch) and amendments (before any registered run)
- **N15: OK with amendments.**
  1. The **prereg text's off-cluster factor was wrong.** The correct form is
     ⟨m|ψ′⟩ = −i⟨m|D|ψ⟩/(1 − e^{−iθ_m}) = (−½cot(θ_m/2) − i/2)⟨m|D|ψ⟩. The code (`e38`) already uses the equivalent
     i·l₀⟨m|D|b⟩/(λ_m − l₀); the reviewer's independent implementation also matches Cauchy, to 8.6e−11.
  2. The gauge is stated as parallel transport: ⟨ψ|ψ′⟩ = 0 and ⟨ψ|ψ″⟩ = −‖ψ′‖².
  3. ψ″ off-cluster from R₂. The in-cluster ψ″ drops out of c₃. In-cluster ψ′_j = ⟨j|M|ψ⟩/(λ_ψ − λ_j) (e19 mmat).
  4. The r = 0.01 vs 0.02 extraction is logged.
  5. **Step 2 redefined.**
     - The "lattice term" is **not** a separate piece of the formula, so it is dropped.
     - Step 2 now reports, for the z components, the family gradient vs the full gradient (as in N14) of the three
       registered pieces: gauge −s‖ψ′‖²/3, out Re Σ conj⟨m|ψ″⟩⟨m|D|b⟩/3, and ⟨ψ′|D|ψ′⟩/3.
     - Plus a structural test of whether in-cluster ψ′ ≈ 0 (3e−13 at N11) holds for a generic coin (5 random p) or
       only on the family.
- **N16: OK with amendments.**
  1. `lm_combined(sectors=())` crashes on `.max()` of an empty array. Fixed in e19 (hist line) and e32 `retract` with
     `.max(initial=0.0)`; this does not change behaviour for non-empty arrays.
  2. λ grid 1e3, 1e2, 10, 1, 0.1, 1e−2, 1e−3, warm-started down. **λ = 0 runs separately** from the N8 endpoint.
     maxit 30 per λ (time budget, declared).
  3. Weight **t₂/c** (pairs with c₃/c).
  4. Accept on the combined objective. LM step via SVD with a relative cutoff 1e−6·σ₁. Per λ report c, s, the cone
     check and max|t₂| (tensor so_residuals on DIRS26). Points are "achieved", i.e. upper bounds on the front.
- **N17: OK with amendments.**
  1. Add a fit of r/k³ = c₃ + c₄k + c₅k²; its c₃ must match Cauchy c₃ to 10% (the slope bar alone only bounds
     c₃/c ≲ 5e−5).
  2. Report k* = |c₃/c₄|; the slope test is valid only for k* < k_min.
  3. c₁ and c₂ are the band's own Cauchy values (already so).
  4. Log the band-tracking gap. This checks one component, not full nulling.

## N17 result (`runs/E26_tnodes/n17.json`) — **bar met**
- Target band (cluster 1 / 111 / +, c₃/c = 1.8e−5):
  - eigenphase residual slope **4.03** (≥ 3.8);
  - r/k³ fit c₃ within **3.0%** of Cauchy (≤ 10%);
  - k* = |c₃/c₄| = 1.5e−4 < k_min = 1e−3;
  - min band-tracking gap 1.2e−4.
- Control band (cluster 1 / z, c₃/c = −0.149): slope **3.001** (2.8–3.2).
- **Reading.** An independent eigenphase check confirms the N11 zero of one cone component. This concerns **one
  component only**, not full third-order nulling. Not a significance claim, so no second reviewer.
- **N15 implementation error (recorded).** The first run completed step 1, then crashed on `json.dumps` of a numpy bool
  (the same class of bug as N8). The serialiser is fixed and the run restarted; step 1 is deterministic.

## N15 result (`runs/E26_tnodes/n15.json`)
- **Step 1: bar met.** The exact formula c₃ = (1/3)Re(⟨ψ″|D|ψ⟩ + ⟨ψ′|D|ψ′⟩) (parallel-transport gauge) matches Cauchy
  extraction on all 24 values at each of 5 points (T8, T16, N8end, N11end, N10b). Worst difference **9.27e−11** (bar
  ≤ 1e−8). Cauchy r = 0.01 vs 0.02 agree to ≤ 4.5e−10.
- **Step 2 (z components; pieces /c = [gauge, out, ⟨ψ′|D|ψ′⟩, total]; ratio = ‖family gradient‖/‖full gradient‖).**
  | pt | cl | pieces /c | ratios |
  |---|---|---|---|
  | N8end | 1 | −0.056, +0.208, −0.300, −0.149 | 0.026, 0.165, 0.121, **0.012** |
  | N8end | 2 | −0.070, −0.055, −0.003, −0.128 | 0.015, 0.239, 0.253, **0.022** |
  | N8end | 3 | −0.048, −0.418, +0.300, −0.166 | 0.031, 0.081, 0.118, **0.006** |
  | N8end | 4 | −0.060, +0.243, −0.349, −0.167 | 0.004, 0.159, 0.108, **0.007** |
  | T8 | 1 | −0.057, +0.113, −0.197, −0.141 | 0.024, 0.158, 0.104, **0.017** |
  | T8 | 2 | −0.068, −0.030, −0.027, −0.125 | 0.017, 0.319, 0.284, **0.025** |
  | T8 | 3 | −0.044, −0.316, +0.188, −0.171 | 0.042, 0.053, 0.104, **0.015** |
  | T8 | 4 | −0.060, +0.128, −0.241, −0.173 | 0.008, 0.168, 0.083, **0.016** |
- **Structural test.** In-cluster ψ′ share ‖P_cl ψ′‖/‖ψ′‖: family points **3e−14 to 7e−13**; generic coins (5 random p)
  **0.45–0.94**.
- **Reading (descriptive, not a significance claim).**
  - The out and ⟨ψ′|D|ψ′⟩ pieces each move along the family (ratios 0.05–0.32), but in opposite directions. Their sum
    moves 5–20× less. The gauge piece is already nearly fixed (≤ 0.04).
  - In-cluster ψ′ vanishes on the family but not for generic coins. Analytic route for the F67 proof: in-cluster ψ′ is
    fixed by second-order solvability, ψ′_j ∝ ⟨j|M₂|ψ⟩ within the cluster, so tensor c₂ = 0 plausibly forces it to
    zero. With it gone, c₃ on the family is a purely off-cluster expression. This is to be derived, not assumed.

## Round 8, batch after N15: N18 (analytic lemma for F67/F69), N19 and N20 (own ideas). Pre-registered before running; one reviewer for the batch.

### N18 (analytic): tensor c₂ = 0 forces in-cluster ψ′ = 0 on the vector (cone T) clusters
- **Claim A (algebraic identity, any coin).**
  - Take a cone band b of a T cluster, with first-order eigenvalue s of h = P D P, all three h eigenvalues distinct.
  - The in-cluster first-derivative component toward band b′ (h eigenvalue s′) is ψ′_{b′} = M_{b′b}/(s − s′)·(phase).
  - M is the Hermitian second-order operator `E19.mmat` (Σ_m ½cot(θ_m/2) P D|m⟩⟨m|D P).
  - Reason: in e38 the in-cluster source is ⟨b′|D²|b⟩ + Σ_m (−½cot − i/2)·2·⟨b′|D|m⟩⟨m|D|b⟩. The −i/2 part sums to
    −i(⟨b′|D²|b⟩ − Σ_{j∈cl}⟨b′|D|j⟩⟨j|D|b⟩), and the in-cluster sum vanishes for b′ ≠ b because h is diagonal. So the
    D² term cancels exactly and only the Hermitian cot part survives.
- **Claim B (representation counting).**
  - M(k̂) is quadratic in k̂ and O-covariant on a 3-dim irrep. Sym²(k) = A1 ⊕ E ⊕ T2; Herm(T) = A1 ⊕ T1 ⊕ E ⊕ T2. So
    M(k̂) = α k̂²·I + β_E Q_E(k̂) + β_T Q_T(k̂): three real invariants.
  - Requiring the cone-band diagonals ⟨±|M|±⟩ = 0 in all directions (the tensor c₂ = 0 rows) imposes two conditions
    (the isotropic and the Σk̂⁴ parts). This leaves M = β(k̂² − (k̂·S)²) in the spin-1 form (β_E = β_T), which commutes
    with h ∝ k̂·S. Hence M_{b′b} = 0 and, by A, in-cluster ψ′ = 0.
- **Numeric check (bar).** At the 5 N15 family points, all 4 matched T clusters × DIRS26:
  1. ‖[M, h]‖/(‖M‖‖h‖) ≤ 1e−9.
  2. At the 5 N15 generic coins, the e38 in-cluster ψ′ equals the A-formula to ≤ 1e−9 relative.
  3. Report the fit of M(k̂) to the 3-invariant form (relative residual), both at family points and at generic coins.
     Must be ≤ 1e−9 everywhere, or B's covariance premise fails.
- **What this does and does not show.** It explains the F69 structural zero. It does **not** prove F67: the axial lock
  is approximate (1–2%), so no exact identity can hold. With in-cluster ψ′ = 0, c₃ on the family is a purely off-cluster
  expression (recorded as the reduced formula).

### N19 (own idea, descriptive with a stated prediction): is the lock axial-specific?
- c₃/c = a + b·s, with s = Σk̂⁴ ∈ [1/3, 1] (F63; exact).
- At N8end and T8, for each cluster's + band:
  - a = (3y₁₁₁ − y_z)/2 and b = 3(y_z − y₁₁₁)/2;
  - full-space and family (kernel_nogap) gradients of a and b by central FD, h = 1e−5;
  - ratio(s) = ‖P_K∇(a + bs)‖/‖∇(a + bs)‖ on a grid s = 1/3 … 1 (21 points).
- **Prediction (falsifiable).** argmin_s ratio ≥ 0.9 for all 4 clusters at both points: the lock is axial, consistent
  with D³ = D along the axes. Otherwise the prediction fails, and the locked combination is reported.
- Control: y_z and y₁₁₁ at s = 1 and 1/3 must reproduce N14's ratios to 10%.

### N20 (own idea; bar): does the axial lock extend to fifth order?
- At N8end and T8, the z-direction + band of each cluster, y₅ = c₅/c from `band_coeffs` index 5.
  - Use r = 0.05, M = 32, cross-checked against r = 0.04, M = 32 (agreement ≤ 1e−6 required, else r is changed and
    recorded before gradients).
  - Full and family gradients as N14 (central FD, h = 1e−4).
- Also report y₅ against the sin-law baseline (arcsin(c·sin κ) series coefficient /c) and against y₃.
- **Bar.** Family/full ratio ≤ 0.05 for all 4 clusters at both points ⇒ "the axial lock extends to fifth order". The
  ratio for y₃ (z) is the control and must reproduce N14 to 10%.
- **N18 implementation note (smoke test before the review result; not counted toward the bar).**
  - The first claim-A metric normalised by ‖in-cluster ψ′‖, which is ~1e−14 in many directions, so it measured noise.
    It now uses **‖got − pred‖/‖ψ′‖**, and also logs the in-cluster share.
  - With that, on the 6 T clusters at generic coin 1 (rng 7): claim A holds to ≤ 9e−14 with the factor exactly +1
    (ψ′_{b′} = M_{b′b}/(s − s′)), and the 3-invariant fit residual is ≤ 1.1e−13.
  - At N8end cluster 1: commutator 1.8e−14 and γ/β = 3e−14. At the generic coin: γ/β = 0.36–4.6.
  - e38 now also returns the `in1` vector (an additive change).

### Review of N18–N20 (one fresh reviewer for the batch) and amendments (before any registered run)
- **Disclosure (result exposure).** To size the finite-difference noise, the reviewer computed the N20 gradients at
  N8end.
  - z / + band y₅ family/full ratios: 0.089, 0.056, 0.30, 0.29 (the bar would fail at N8end).
  - y₃ control: 0.012, 0.022, 0.006, 0.007 (matches N14).
  - The registered bar (prereg commit 98c2bfd) is **not** changed; N20 runs as registered. Its N8end outcome was known
    to the reviewer, and now to me, before the run.
- **N18: OK with amendments.**
  1. Claim A wording corrected. The e38 source is ⟨b′|D²|b⟩ + Σ_m(−1 − i·cot(θ_m/2))⟨b′|D|m⟩⟨m|D|b⟩. The **−1 part**
     cancels D² (not a −i/2 part). So t = 2i·M_{b′b} and ψ′_{b′} = +M_{b′b}/(s − s′), with no phase.
  2. The claim-A metric uses ‖got − pred‖ only (the sign is fixed at +); this was already the case after the smoke fix.
  3. Added: e38 c₃ vs Cauchy at the 5 generic coins. N15 validated the in-cluster block only where in1 ≈ 0; the
     reviewer found ~1e−10 with in1 = O(1).
  4. Added: the imaginary parts of the fit coefficients and max|t₂| at each family point.
  5. Claim B confirmed by the reviewer:
     - the matched clusters are T1, T2, T1, T2, all 'vec';
     - h has spectrum (+c, 0, −c);
     - the sectors decouple;
     - the cone diagonal is α + β_E(s − 1/3)/2 + β_T(1 − s)/2, so β_E = β_T and α = −β/3;
     - the fit span {I, h², Σd_i²H_i²} is gauge-independent.
- **N19: OK with amendments.**
  1. The reconstruction is valid; it predicts the 110 values from a and b to ≤ 1e−9.
  2. No helicity issue.
  3. Cauchy settings: r = 0.02, M = 16 (`cplus`).
  4. **Flatness rule:** if max_s ratio / min_s ratio < 2, the location is "unresolved" and excluded from pass or fail.
  5. Report dim K and the random null ratio √(dim K/49) ≈ 0.77.
- **N20: OK with amendments.**
  1. Feasibility confirmed: c₅ is stable for r = 0.03–0.2, and noise is ~1e−8.
  2. Gradients are stable to ~1% across r and h.
  3. The sin-law c₅/c = 1/120 − c²/12 + 3c⁴/40 is checked.
  4. The y₃ control is coded: against n14.json at N8end, and against the N15 step-2 T8 total ratios at T8.
  5. Report the null ratio.
- **Frozen before the run:** sha256 `e39_n18_20.py` = dba10608…f71ff440b and `e38_n15_c3exact.py` = 429913c4…6f3f04.

## N18 result (`runs/E26_tnodes/n18.json`): registered bar **not met** (implementation errors in the check). The lemma's family items pass.
- **Family points (5 × 4 clusters × DIRS26).**
  - ‖[M,h]‖/(‖M‖‖h‖) ≤ **2.9e−11** (bar 1e−9 ✓).
  - 3-invariant fit residual ≤ **1.6e−12** (✓).
  - γ/β (coefficient on Σd_i²H_i² relative to h²) ≤ 6e−11.
  - In-cluster ψ′ share ≤ 7.5e−13.
  - max|t₂| ≤ 7e−14 at each point; fit imaginary parts ≤ 1.8e−11.
- **Generic coins (5 × 6 T clusters).**
  - Commutator **0.018–1.32**; γ/β **0.04–81**; in-cluster share 0.03–1.0.
  - Fit residual about 1e−14, so the 3-invariant covariant form holds for any coin (claim B premise ✓).
- **Claim A as registered: max 0.163 (bar 1e−9 ✗).** Post-hoc diagnosis (implementation error in `lemma_cluster`,
  recorded):
  - The prediction used eigenvectors of `E19.h_of`, but e38 uses `qca.dispersion.H1`. The matrices agree to 1e−17,
    yet `eigh` returned eigenvectors differing by phase (max|W_H1 − W_hof| = 1.89 at 2 of the 30 clusters).
  - Recomputed with the H1 basis for both (diagnostic, not the registered run): claim A holds to **3.6e−13** on all 30
    generic clusters × DIRS26.
- **Amendment-3 check (generic e38 c₃ vs Cauchy r = 0.02): max diff 1.79 (✗).** Post-hoc diagnosis:
  - The single outlier is coin 1, cluster 11, 111 direction, where the H1 splitting is 0.046 and c₃ = ±2.42. There
    r = 0.02 lies outside the Cauchy convergence radius (4.207).
  - Cauchy at r = 0.005, M = 32 gives **2.41997**, equal to the exact formula. All other generic cases agree to ≤ 1e−6.
- **Reading.**
  - The lemma (tensor c₂ = 0 ⇒ M ∝ I − h²/c² ⇒ [M,h] = 0 ⇒ in-cluster ψ′ = 0) is supported analytically (reviewer
    confirmed claim B) and numerically on the family.
  - The registered generic claim-A bar failed because of my check code; the corrected diagnostic passes.
  - The lemma explains F69's structural zero. It does not prove F67.

## N19 result (`n19.json`): registered prediction **not met** (by one cluster). Descriptive: the lock is near-axial.
- argmin_s ratio:
  - N8end: 1.0, 1.0, 0.967, 1.0;
  - T8: 0.967, 1.0, **0.867**, 1.0.
  - None is flat-unresolved. dim K = 29; null ratio √(29/49) = 0.77.
- ratio at s = 1: 0.006–0.025. At s = 1/3 (111): 0.04–0.36. For T8 cl3 the minimum is 0.0137 at s = 0.867 vs 0.0149
  at s = 1.
- a and b separately are not locked (ratio_a 0.07–0.33, ratio_b 0.02–0.41). The locked combination is a + b·s with s
  at or near 1, i.e. essentially the axial one.
- Controls: the s = 1 and s = 1/3 ratios reproduce N14 (N8end z: 0.0122/0.0221/0.0062/0.0068).

## N20 result (`n20_N8end.json`, `n20_T8.json`): bar **not met**. The axial lock does not extend to fifth order.
- Cross-check r = 0.05 vs 0.04: 1.8e−8 and 9.9e−9 (≤ 1e−6 ✓). Control y₃ ratios reproduce N14/N15 to 10% (✓ both).
- y₅ family/full ratios:
  - N8end: 0.089, 0.056, 0.296, 0.295;
  - T8: 0.106, 0.049, 0.279, 0.282 (bar ≤ 0.05).
  - Below the null ratio 0.77 but far above the y₃ lock (0.006–0.025).
- y₅ values: N8end +0.0033, +0.0025, −0.0055, −0.0055; sin-law 0.0073. T8: +0.0018, +0.0024, −0.022, −0.022; sin-law
  0.0064. y₅ is not at the sin-law value.
- (The reviewer had already seen the N8end ratios; disclosed above.)

## N21 (own idea; bar): is the axial lock generic across the family, and does it scale with c?
- **Sample.** Bases: T-nodes 8, 10, 12, 16, 18 and N8end. From each base:
  - 2 random kernel_nogap directions at each t ∈ {0.1, 0.2, 0.4} (rng seed 2100 + node; N8end = 2199);
  - retraction `e32.retract`; accept as in N9 (U1 and tensor ≤ 1e−10, 4 matched T clusters, c ≥ 0.06, min gap
    ≥ 0.15);
  - rejects are counted; up to 20 tries per t.
  - This gives up to 36 probes plus the 6 bases.
- **Measure.** At each point and each cluster, the z + band y₃ = c₃/c (cplus, r = 0.02, M = 16):
  - family/full gradient ratio (central FD, h = 1e−5, family = kernel_nogap at that point);
  - c and min gap.
- **Bar (H21, "the lock is generic on the family").** Over all accepted points × 4 clusters:
  - median ratio ≤ 0.05, and
  - 90th percentile ≤ 0.10.
- **Descriptive.**
  - Spearman correlation of ratio with c, and the log-log slope α of ratio against c (pooled over clusters).
  - Null ratio √(dim K/49).
- Runs on 2 cores, with bases split {8, 10, 12} and {16, 18, N8end}.

### Review of N21 (one fresh reviewer) and amendments (before the registered run)
- **Verdict: OK with amendments.** The script matches the prereg.
- **Reviewer smoke results.**
  - At bases 8, 18, N8end and one t = 0.4 probe, c₃ agrees to ≤ 2e−10 across r = 0.01/0.02/0.03 and M = 32. FD noise
    on the ratio is ~4e−4.
  - Timing: yz 0.06 s, kernel_nogap 3.6 s, retraction 23 s.
  - scipy is not in the venv.
- **Amendments (all applied).**
  1. Spearman correlation via numpy ranks (ties averaged), with a permutation p-value (10⁴ permutations, seed 0).
  2. At each accepted probe:
     - (a) reject as 'cauchy' if r = 0.01 (M = 32) and r = 0.02 cplus differ by > 1e−8 (in c₃/c);
     - (b) reject as 'fd-clusters' if any matched cluster's ω at p ± h moves by > 1e−3 (cluster swap).
  3. Also report median and p90 per base and per cluster, the pooled stats without the t = 0 bases, and the number of
     bases passing alone. **The pooled bar (bases included) decides.** T8 and N8end are in-sample (F67).
  4. **Inconclusive** if fewer than 24 probes are accepted in total, or any base has fewer than 3.
  5. Guard against the base measure returning None.
  6. **Scope:** a pass establishes the lock only within t ≤ 0.4 kernel neighbourhoods (distance ≲ 0.3) of the 6 bases,
     not on the whole family. The effective sample size is ~6 bases × 4 clusters.
- **Frozen:** sha256 `e40_n21_lockmap.py` = c1cbb510…31ec7b.

## N22 (own idea; descriptive with a stated prediction): which cluster pairs carry the axial-lock cancellation?
- **Decomposition (exact, gauge-free).** For a cone + band b (z), 3·c₃ = Σ over unordered cluster pairs {M, N} of
  projector terms:
  - gauge −s‖P_Mψ′‖²;
  - ⟨ψ′|P_M D P_N|ψ′⟩;
  - the out pieces Re[conj(g_M·x)⟨·|P_M D b⟩], with g_M = 1/(λ_M − λ₀), for x = 2λ′ψ′, λ₀D P_N D b and
    2iλ_N D P_N ψ′.
  - Implementation smoke check (pre-review): the sum of the pair terms equals e38 c₃ to **2.2e−16** at T8 and N8end
    (4 clusters × 3 directions × 2 bands).
- **Measure.** At N8end and T8, for each of the 4 clusters (z, + band):
  - family (kernel_nogap) and full gradients of every pair term /c (central FD, h = 1e−5; clusters labelled by
    nearest base ω);
  - the cancellation factor Σ_pairs‖P_K∇T‖ / ‖P_K∇ΣT‖;
  - the top-8 pairs.
- **Prediction (H22, falsifiable).** For every cluster at both points:
  - the top 3 pairs by ‖P_K∇T‖ carry ≥ 80% of Σ_pairs‖P_K∇T‖, and
  - they self-cancel: ‖P_K∇(T₁ + T₂ + T₃)‖ ≤ 0.2·Σ‖P_K∇T_i‖.
- **Reading.** A pass means the lock is a few-cluster (localized) cancellation that a reduced model can target. A fail
  means the cancellation is diffuse.
- Script: `experiments/e41_n22_pairs.py`.

## N21 result (`runs/E26_tnodes/n21.json`, `n21_<base>.json`): **bar met** (within the declared scope)
- 36 probes + 6 bases accepted, **0 rejects** (no Cauchy or FD-cluster failures). Not inconclusive.
- **Pooled (bases included, deciding):** median ratio **0.018**, p90 **0.035**, max 0.049 (bar: median ≤ 0.05, p90 ≤
  0.10). Probes only: median 0.018, p90 0.035.
- **Per base:** all 6 pass. Medians 0.010 (N8end) to 0.038 (node 10); p90 ≤ 0.048.
- **Per cluster:** medians 0.015–0.025; p90 0.026–0.048.
- Null ratio √(29/49) = 0.77.
- **c dependence (descriptive).**
  - Spearman ρ(c, ratio) = **+0.76** (permutation p ≈ 1e−4); pooled log-log slope α = 2.06; c range 0.109–0.209.
  - Per-cluster slopes (post hoc, descriptive) differ: 1.2, 0.7, 3.2, 3.2. The pooled α ≈ 2 is a mixture, so not a
    single c² law.
  - Post hoc: the deviation |y₃ + 1/6| also differs by cluster. Cluster 2 stays at 0.039–0.046 at all c, so it does
    **not** go to the lattice value as c → 0. Clusters 3–4 range from 0.0000 to 0.035, with a steep c dependence.
- **Scope:** the lock (family/full ratio ≲ 0.05) holds within t ≤ 0.4 kernel neighbourhoods (distance ≲ 0.3) of all
  6 bases, not just at the descent endpoints. The lock weakens as c grows.

## N23 (own idea; bar): does the axial lock tighten at small c, as the F72 trend predicts?
- **Base:** N10b endpoint (`n8_g0.15_c0.06_end_14.json`, c = 0.060).
- **Probes:** e40's procedure with seed 2300.
  - t ∈ {0.1, 0.2, 0.4}, 3 accepted per t, up to 20 tries per t.
  - Accept: U1 and tensor ≤ 1e−10, 4 matched clusters, **c ≥ 0.04**, min gap ≥ 0.15, Cauchy r = 0.01 vs 0.02 ≤ 1e−8,
    no FD cluster swap.
  - Note: N10b was run at gap floor 0.15 and c floor 0.06.
- **Measure:** as N21 (z + band y₃ family/full ratio, h = 1e−5).
- **Prediction / bar (from F72's positive c trend).** Pooled median ratio (base + probes × 4 clusters) **≤ 0.018**,
  the N21 pooled median at c = 0.11–0.21.
  - Inconclusive if fewer than 6 probes are accepted.
  - Also report per-cluster medians, and compare with each cluster's N21 median.
- Implementation: e40 is extended with base 'n10b' and an environment override for the c floor and per-t count
  (`N21_CMIN`, `N21_PER`, `N21_SEED`). It writes `n23_n10b.json`.

### Review of N22 (one fresh reviewer) and amendments (before the registered run)
- **Verdict: OK with amendments.**
- **Reviewer checks.** The algebra is correct and gauge-free; skipping the own cluster in "out" is correct. Labels are
  safe: 18 clusters, min gap 0.25, also at p ± h. FD noise is ~5e−11; vec() takes 0.025 s.
- **Amendments (all applied).**
  1. Only 20 of 171 pairs are nonzero (among the six T1/T2 clusters). Report the count, and the uniform-null top-3
     share 3/(number of units).
  2. Exactly one opposite-sign tie per cluster is structural (e.g. (3,17) = −(17,17)).
     - (a) Report whether the family gradients are also exactly opposite.
     - (b) If they are, merge the two pairs into one unit before ranking (decisive test).
  3. If ranks 3 and 4 tie (relative difference < 1e−6), both choices must pass.
  4. H22 refers only to this frozen attribution convention: D²b split through P_N, sub-terms summed within a pair.
     Also report, descriptively, each top unit's family gradient split by sub-term type (gauge, ⟨ψ′|D|ψ′⟩, out_2λ′,
     out_D²b, out_2iDU₀ψ′).
  5. Write each label's ω, irrep and dim to the JSON.
  6. Record a None result under FD instead of crashing. T8 and N8end are in-sample (F67/F69).
- After the amendments, the decomposition check still gives 2.2e−16.
- **Frozen:** sha256 `e41_n22_pairs.py` = 8414c104e63c7d497fd307aa19cbafe591db4968be41a545fd2a584f8645eb0c.

## N22 result (`runs/E26_tnodes/n22_N8end.json`, `n22_T8.json`): prediction H22 **not met**. The cancellation is diffuse.
- 20 nonzero pairs, all among the six T clusters (labels 3 T1, 6 T2, 9 T1, 13 T2, 15 T1, 17 T2). Each cluster has one
  structural opposite pair with exactly opposite gradients (merged), so 19 units. The uniform-null top-3 share is
  0.16. No FD failures.
- **Top-3 share 0.28–0.54** (bar ≥ 0.8) and **self-cancellation 0.23–0.35** (bar ≤ 0.2), at all 8 cluster × point
  cases.
- **Cancellation factor** Σ_units‖P_K∇T‖/‖P_K∇ΣT‖ = **7–16**. The family gradients of individual pair terms are ~10×
  the total's.
- The leading units involve the cluster's own label and its T-partners, e.g. cl1: {6,15}, {17,17}, {3,9}. Within a
  top unit, the family gradient is spread over ⟨ψ′|D|ψ′⟩, out_D²b and out_2iDU₀ψ′.
- **Reading.** The axial lock is a cancellation spread across many T-cluster pair couplings and sub-terms. No
  few-pair reduced model explains it within this attribution convention. With F70 (no in-cluster terms), this leaves
  F67 a collective near-degeneracy of the family, not a local mechanism.

### Review of N23 (one fresh reviewer): **BLOCK**, then amendments (before any registered run)
- **Blocking bug.** e40 never set E17.GAP = 0.15, so `retract` enforced the 0.25 gap hinge. In the reviewer's smoke
  test (not seed 2300), the probes jumped to gap 0.25 and c ≈ 0.087, leaving the N10b sector. With GAP = 0.15 they
  stayed at c ≈ 0.057–0.060.
- **Amendments (all applied).**
  1. Env `N21_GAP=0.15` sets E17.GAP before `kernel_nogap` and `retract`.
  2. Probe accept threshold `N21_GAPACC=0.149999` (gap ≥ 0.15 − 1e−6), because retracted probes sit on the wall.
     N21's default (0.15) is unchanged.
  3. The base's accept tests are recorded (not gating): base c = 0.0600, min gap 0.15000017, Cauchy 2.0e−9.
  4. c ≥ 0.04 can never bind (c = 0.05 + p₄₈² ≥ 0.05); expected c ≈ 0.055–0.06.
  5. Coded and frozen analysis `analyse_n23`. **Decision:** pooled median ≤ 0.018 **and** ≥ 3 of 4 clusters with a
     median below their own N21 median (labels via ref_clusters). Inconclusive if fewer than 6 probes.
  6. The per-cluster rule is added because F72's per-cluster slopes (0.7–3.2) each predict at least a 2× drop at
     c = 0.06.
  7. **Confound:** the gap floor here is 0.15 vs 0.25 in N21, so a failure does not cleanly refute the c trend.
- Run: `N21_PER=3 N21_CMIN=0.04 N21_SEED=2300 N21_TAG=n23 N21_GAP=0.15 N21_GAPACC=0.149999 e40 n10b`, then
  `analyse_n23`.
- **Frozen:** sha256 `e40_n21_lockmap.py` = d55dd96c23f7a63eb513b473a1e5d8cb4f69260f8b0704576944abc1a385ec5a.

## N24 (own idea; bar): how far does the axial lock extend from the bases?
- From the 6 N21 bases (gap floor 0.25 default; N21 seeds 2100 + node, 2199 for N8end), probes at **t ∈ {0.8, 1.6}**,
  2 accepted per t, up to 20 tries.
  - The seeds are reused, so the random directions are the same ones N21 used at small t.
  - Accept rules as N21 (c ≥ 0.06, min gap ≥ 0.15, Cauchy and FD-swap checks). Tag `n24`.
  - Env: `N21_TS=0.8,1.6 N21_TAG=n24`. The base is re-measured (t = 0) but excluded from the analysis.
- **Bar (`analyse_n24`, frozen).** Pooled median ratio of the t = 1.6 probes (× 4 clusters) **≤ 0.05**. Inconclusive
  if fewer than 12 t = 1.6 probes are accepted.
- **Descriptive:** medians and p90 per t; distance range; Spearman(distance, ratio).
- **Reading.** A pass extends F72's scope to retraction distances ~1. A fail bounds the lock's neighbourhood.
- e40 gained an `N21_TS` env (default unchanged) and `analyse_n24`. N23 was already running from the previous frozen
  version.

### Review of N24 (one fresh reviewer) and amendments (before the registered run)
- **Verdict: OK with amendments.** Defaults are unchanged for N21; `analyse_n23` is untouched.
- **Seed reuse:** draws 1–2 continue N21's t = 0.1 rays and draws 3–4 its t = 0.2 rays, but only while there are no
  rejects. A reject shifts the stream.
- **Reviewer smoke at t = 1.6 (retraction only):**
  - 4 of 5 converged (≤ 6e−13) and passed the cluster, gap and Cauchy checks, in 11–62 s;
  - dist 1.49–1.75; c moved to 0.100–0.137;
  - 1 diverged (dist 42).
- **Amendments (all applied).**
  1. Inconclusive threshold lowered from 12 (= the maximum possible) to **9** t = 1.6 probes, so one stubborn base
     does not void the run.
  2. Each probe records its draw index and v.
  3. **Bar adds p90 ≤ 0.10** (as in H21). Decision: t = 1.6 pooled median ≤ 0.05 and p90 ≤ 0.10.
  4. Also recorded, descriptively: ‖P_K0(q − p0)‖ (kernel chart) and ‖C(q) − C(p0)‖ (coin). The Euclidean generator
     distance is not intrinsic.
  5. Spearman correlations use the per-probe median ratio. Spearman(c, ratio) is reported too, because c confounds
     distance (F72).
  6. **Frozen:** sha256 `e40_n21_lockmap.py` = cb42d5c417d49ab1885ee61ab9d0ae66fb657dced94882a4ef34766f3038f69e. N23's running process loaded the earlier frozen version, and its
     `analyse_n23` step will load this file. That function's code is unchanged.

## N23 result (`runs/E26_tnodes/n23.json`, `n23_n10b.json`): **bar met**
- 9 probes + base, 0 rejects. c = 0.057–0.062. Base accept checks passed (gap 0.15000017, Cauchy 2.0e−9).
- **Pooled median 0.0077** (bar ≤ 0.018); p90 0.039.
- **Per cluster (N23 vs N21 median):** cl1 0.0117 vs 0.0167; cl2 **0.0386 vs 0.0253** (higher); cl3 0.0035 vs
  0.0146; cl4 0.0037 vs 0.0162. 3 of 4 clusters are below (bar ≥ 3 ✓).
- **Reading.** At c ≈ 0.06 the lock tightens for clusters 1, 3 and 4 (cl3–4 by ~4×), as F72's trend predicts.
  Cluster 2 goes the other way (1.5× looser). It is also the cluster whose axial c₃/c stays 0.04 off −1/6 (F72).
- **Confound:** gap floor 0.15 here vs 0.25 in N21. N23 ran from the frozen e40 (sha c1cbb… + N23 amendments,
  recorded); `analyse_n23` was unchanged by the later N24 edit.

## N25 (own idea, motivated post hoc by N22/N23; bar): is each cone cluster's axial c₃ set by its nearest opposite-irrep T partner?
- **Post-hoc observation (exploratory, from n22 data).**
  - Clusters 3 and 4 (T1 at ω ≈ 1.51 and T2 at ω ≈ 2.29) are each other's nearest opposite-irrep T partner
    (Δω ≈ 0.8). The largest pair term of each is the partner's self-term (−0.075), and their y₃ sits at −1/6 + c²/6.
  - Cluster 2's nearest T partner is closer (Δω ≈ 0.5–0.6), and its y₃ is 0.04 off.
- **Test.** At the 6 N21 bases + N10b, for each cone cluster:
  - y₃_red = (1/3c)·Σ of e41 pair terms with both labels in {own, partner}. The partner is the nearest T cluster in ω
    of the opposite irrep (T1 ↔ T2).
  - Compare y₃_red with the full y₃ and with the lattice value −1/6 + c²/6.
- **Prediction (H25).** For clusters 3 and 4 at all 7 points, |y₃_red − (−1/6 + c²/6)| ≤ 0.01: the two-cluster
  subsystem alone gives the lattice value. Clusters 1–2 are descriptive.
- Script: `experiments/e42_n25_twocluster.py` (no FD; under a minute).

### Review of N25 (one fresh reviewer) and amendments (before the registered run)
- **Verdict: OK with amendments.**
- **Reviewer checks (smoke at unregistered points lm_tensor_14, lm_tensor_4 and n8_6).**
  - The script matches the registration.
  - y₃_red equals the exact c₃ of the compressed two-cluster model exp(−ik Q†DQ)·Λ on span(own + partner) to
    ≤ 1.3e−8, so the restriction is the natural reduced model.
  - Clusters 3 and 4 are mutual partners, and their y₃_red agree to ~1e−8.
- **Disclosure (prior information; makes a fail likely).** At those 3 unregistered points, y₃_red for cl3/cl4 is
  −0.073 to −0.081, vs the lattice value ≈ −0.163. The full y₃ is 0.002–0.0097 from the lattice value.
- **Amendments (all applied).**
  1. y₃_red is defined as the exact c₃ of the compressed two-cluster model. The script computes it independently by
     Cauchy on the 6×6 compressed walk and checks equivalence (≤ 1e−6).
  2. Record the partner's index, ω and irrep, the margin to the second-nearest candidate, and mutuality.
  3. **Decision on the 5 out-of-sample points** (10, 12, 16, 18, n10b). T8 (= base 8) and N8end are reported
     separately as in-sample. n22 JSON shows only the top-8 units there, not y₃_red.
  4. |full − lattice| is reported alongside. cl3 and cl4 count as one test per point (the max of the two).
  5. **Frozen comparison:** |y₃_red − (−1/6 + c²/6)| ≤ 0.01. No rescaled readings (e.g. "half the lattice value") and
     no change of partner rule afterwards.
- **Frozen:** sha256 `e42_n25_twocluster.py` = b93d1938c8675cd8509ce8ece2977cf61c1567decd34a15c849422dbc445d247.

## N25 result (`runs/E26_tnodes/n25.json`): prediction H25 **not met**
- The compressed-model equivalence check passes: max 2.2e−10 (≤ 1e−6).
- **cl3/cl4 (mutual partners):** y₃_red = −0.084 to −0.115 out-of-sample, vs the lattice value ≈ −0.16 to −0.17.
  |y₃_red − lattice| = 0.045–0.079 (bar ≤ 0.01) at all 5 out-of-sample points. In-sample (T8, N8end): 0.085 and
  0.084, also fail.
- The full y₃ for cl3/cl4 is 0.001–0.041 from the lattice value. So the two-cluster pair supplies only about half
  (0.48–0.56 ×) of the axial c₃. The rest comes from couplings to the other T clusters.
- cl1: y₃_red ≈ −0.001 to −0.008 (the partner contributes almost nothing). cl2: −0.040 to −0.051.
- **Reading.** No two-cluster reduced model reproduces the lattice value; this agrees with F73 (diffuse
  cancellation). The "half" ratio is reported as an observation only, not as a rescaled pass (frozen comparison).

## N26 (own idea; discriminating test with a stated prediction): does the axial lock also hold for the spinor (Weyl) cones?
- **Logic.**
  - The family imposes U1 (first order, all sectors) and tensor second order = 0. It does **not** impose spinor
    second order (`sectors=('tensor',)`).
  - F70 ties the in-cluster zero to tensor c₂ = 0.
  - If the 4 spinor Weyl cones (2-dim E1/2, E5/2; slope ±c along z) also show a locked axial c₃/c, the lock comes from
    U1 or the family's global structure, not from the tensor condition.
- **Measure.** At N8end, T8 and N10b:
  - for each Weyl cluster (labelled by nearest base ω), the + band's z c₃/c from `band_coeffs` (r = 0.02, M = 16;
    cross-check r = 0.01, M = 32);
  - full and family (kernel_nogap) gradients by central FD, h = 1e−5.
  - The G3/2 clusters (degenerate ±c pairs) are excluded.
- **Prediction (H26, "no lock").** At each point, ≥ 3 of 4 Weyl clusters have a family/full ratio ≥ 0.2. The
  alternative "lock present" (≥ 3 of 4 with ratio ≤ 0.05 at every point) is reported too. Mixed outcomes are
  described as such.
- **Descriptive:** Weyl y₃ vs the lattice value −1/6 + c²/6.
- Script: `experiments/e43_n26_weyl.py`.

### Review of N26 (one fresh reviewer) and amendments (before the registered run)
- **Verdict: OK with amendments.**
- **Reviewer checks.**
  - The family leaves spinor second order free: spinor residual max 0.29 / 0.19 / 0.46 at N8end / T8 / n10b, varying
    1.1–1.3 per unit along K, while tensor residuals vary 2e−9.
  - Weyl numerics are safe: the + band is nondegenerate; Cauchy r = 0.01 vs 0.02 agree to ≤ 4.5e−10; the nearest other
    cluster is ≥ 0.15 away.
  - The 0.05 and 0.2 thresholds are sensible.
- **Amendments (all applied).**
  1. **Logic text corrected.** For any coin, the 2-dim Weyl clusters already have in-cluster ψ′ = 0 (≤ 1e−13; reviewer
     measured at 3 points and 2 generic coins, along z and (1,2,3)), because O-covariance forces M ∝ I on a 2-dim
     spinor irrep. So the F70 zero holds here without the tensor condition. **Pre-stated interpretation:** "no lock"
     would show that the in-cluster zero is not sufficient for the lock. "Lock present" would point to U1 or global
     origin.
  2. A None result under FD is recorded, not a crash (a point with any None column is reported as failed).
  3. Report the null √(dim K/49) per point and, descriptively, the family/full ratio of the Weyl + band's c₂.
  4. Ratios in 0.05–0.2 are labelled "intermediate" per cluster.
- **Frozen:** sha256 `e43_n26_weyl.py` = 05d0559121383740c03e85de33325196dfbb114540088cabfea200390b1a6807.

## N26 result (`runs/E26_tnodes/n26.json`): prediction H26 ("no lock") **met**. The Weyl cones are not locked.
- **Family/full ratios of the Weyl + band axial c₃/c** (null 0.77):
  - N8end: 0.37, 0.78, 0.27, 0.46;
  - T8: 0.40, 0.81, 0.22, 0.61;
  - N10b: 0.50, 0.94, 0.28, 0.42.
  - All 12 are "unlocked" (≥ 0.2). No FD failures; Cauchy cross-check ≤ 3.7e−9.
- Weyl c₂ ratios are 0.23–0.88 (unconstrained, as expected).
- **Weyl axial c₃/c values:** −0.17 to −0.45 for three clusters and **−1.85 / −1.91 / −4.44** for the second (E-irrep)
  cluster. All are far from the lattice value −1/6 + c²/6 except one (−0.174 at N8end).
- **Reading (as pre-stated).**
  - The Weyl clusters have in-cluster ψ′ = 0 for any coin, but no lock. So the in-cluster zero (F70) is **not
    sufficient** for the lock.
  - The lock is specific to the tensor-constrained vector cones. It is tied to the tensor second-order conditions, not
    to U1 alone.
  - Side observation: the unconstrained spinor cones carry large third-order dispersion on the family (|c₃/c| up to 4.4).

## N27 (own idea; bar): can the spinor (Weyl) cones' third order be nulled on the family?
- **Motivation.** F76: the Weyl cones are not locked on the family, and carry |c₃/c| up to 4.4.
- **Method.** e32's N8 descent with the residual swapped for the Weyl vector:
  - 4 Weyl clusters (sorted by ω mod 2π from a fixed cut in the largest base Weyl gap) × (z, 110, 111) × + band;
    c₃/c by `band_coeffs`, r = 0.02, M = 16;
  - everything else as N8: TR-LM in kernel_nogap, tensor retraction, accept rules incl. gap 0.25, CMIN 0.10, cone
    check;
  - maxit 60; starts N8end and T8, on 2 cores.
- **Bar (achieved upper bound).** Final max|c₃,Weyl|/c ≤ 0.01 at ≥ 1 of the 2 starts.
- **Report** the vector cones' max|c₃|/c at the end; F67 says these stay ≈ 1/6. Report the start values and the
  reject causes.
- **Reading.**
  - A pass means the spinor third order is tunable within the family; only the vector sector is locked.
  - A fail would be a second obstruction.
- Script: `experiments/e44_n27_weyl_descent.py`. Output: `n8_n27weyl_<start>_<node>.json`.

### Review of N27 (one fresh reviewer) and amendments (before the registered run)
- **Verdict: OK with amendments.**
- **Reviewer checks.**
  - The patch of `N8.rt` reaches run, accept_ok, jac_dirs and the structural test. Output names do not overwrite N8
    files. Both starts retract (≤ 3e−12) and pass accept_ok, sitting at the gap wall 0.25.
  - The − band c₃ is exactly minus the + band (≤ 1.1e−9), and a + bΣk̂⁴ holds to ≤ 7e−10 over 8 directions.
  - Cauchy is safe along all three directions (≤ 7e−9), and CUT is ≥ 0.98 rad from any Weyl cluster.
  - The Jacobian on K has **rank 8** (next singular value ~1e−6). The minimum-norm linear nulling step |z| ≈ 2.0–2.1, vs
    N8's path of 4.0, so nulling is plausible.
  - About 20–50 s per iteration, i.e. 30–50 min per start.
- **Amendments.**
  1. (Applied) The residual has rank ≤ 8 by construction: the 111 row = −⅓·z + 4/3·110 exactly. All 12 rows are kept.
     Because Σk̂⁴ ∈ [1/3, 1], the max over z/110/111 equals the max over all directions.
  2. (Applied) e32's `structural_obstruction` (rank ≤ 6 rule) is tensor-specific. It is outside N27's reading and
     stored under a renamed key.
  3. (Applied) The vector cones' max|c₃|/c is computed at start and end (reviewer: start 0.1666 at N8end, 0.2284 at
     T8).
  4. (Applied) The bar is judged on the final point. The minimum over the history is also reported.
  5. **Not adopted: sequential on 1 core.** Two cores are free (nproc 4; N24 and N16 use two), so the starts run in
     parallel as registered. The docstring output name is fixed.
- **Frozen:** sha256 `e44_n27_weyl_descent.py` = a5c7e397bc1773bc6336a2b0d06479661599043f276c24c341c13119e1bec1d1.

## N27 result (`runs/E26_tnodes/n27_<start>.json`, `n8_n27weyl_*.json`): bar **not met**. c runs to its floor.
| start | Weyl max\|c₃\|/c start → final (min over history) | vector max\|c₃\|/c start → final | status | c final |
|---|---|---|---|---|
| N8end | 1.853 → **0.251** (0.249) | 0.1666 → 0.1671 | TR collapsed; last rejects `c<CMIN` | 0.100 |
| T8 | 1.907 → **0.257** (0.231) | 0.2284 → 0.2108 | TR collapsed | 0.100 |
- The Weyl third order is strongly tunable on the family (7×–8× reduction, consistent with F76's "unlocked"). The
  descent stops where c reaches the CMIN = 0.10 floor (as in N8 and N10).
- Final Weyl c₃/c (cluster × z, 110, 111), all negative:
  - N8end: (−0.081, −0.125, −0.140), (−0.192, −0.063, −0.020), (−0.085, −0.148, −0.170), (−0.251, −0.130, −0.090);
  - T8: similar, max −0.257 on z.
- Vector cones unchanged at ≈ 1/6 (F67 lock).
- **Reading.** The spinor sector is not locked, but nulling it within the family is limited by the c floor here. A
  CMIN 0.06 rerun (as N10b did for the vector sector) is the natural follow-up and needs its own prereg.

## N28 (own idea; follow-up of N27; bar): Weyl third-order descent with c floor 0.06
- **Starts:** the two N27 endpoints (`n8_n27weyl_n8end_14.json`, `n8_n27weyl_8_8.json`). The N27 descent continues
  unchanged except for **CMIN = 0.06** (gap floor stays 0.25).
- maxit 60. Env: `N27_START`, `N27_CMIN=0.06`, `N27_TAG=_c06`. e44 gained these env overrides; defaults are unchanged.
- **Bar.** Final Weyl max|c₃|/c ≤ 0.01 at ≥ 1 of 2 starts. Report the vector max|c₃|/c, final c and the reject
  causes.
- **Reading.**
  - If c again runs to the floor with Weyl max still > 0.01, the spinor-sector reduction is c-limited, mirroring N10b.
  - If the descent instead stalls with c above the floor, there is a genuine obstruction.

### Review of N28 (one fresh reviewer) and amendments (before the registered run)
- **Verdict: OK with amendments.**
- **Reviewer checks.**
  - The env overrides work as stated; N27 outputs are not overwritten.
  - The node argument also seeds the structural-probe RNG (harmless).
  - Preflight (a) moves are 8e−15.
  - The cone check cannot bind; c < CMIN binds first.
- **Confound noted.** In N27 the Weyl max sat flat at ≈ 0.25 while c fell from 0.15 to 0.10 (at T8 it rose from 0.231
  to 0.257). This is the N10b pattern.
- **Amendments (all adopted).**
  1. A run ending with c at the floor is **inconclusive**, not "c-limited". "c-limited" is claimed only if Weyl max
     falls steadily with c over the history. Report Weyl max and ‖r̃‖ against c.
  2. **Stall above floor** = TR collapsed, c ≥ 0.065, and no `c<CMIN` rejects in the last 5 iterations.
  3. **maxit 150.** If status = maxit, the run is inconclusive (still creeping).
  4. Commands:
     - `N27_START=n8_n27weyl_n8end_14.json N27_CMIN=0.06 N27_TAG=_c06 e44 n8end 150 > n28_n8end.log`
     - `N27_START=n8_n27weyl_8_8.json N27_CMIN=0.06 N27_TAG=_c06 e44 8 150 > n28_8.log`
- **Frozen:** sha256 `e44_n27_weyl_descent.py` = 598822dcf0099a437e82dfd465445dceb195008e89a2685a78ad2f284be03389.

## Infrastructure interruption (container restart, ~00:27Z on 2026-12-15): all running jobs killed
- Completed outputs in `runs/` survived. The following are lost or partial:
  - the N16 chain (λ = 10³, 10², 10, 1 done; λ = 0.1 was in progress);
  - N24 (bases 8, 10, 12 and 16 done; 18 and N8end not done);
  - N28 (just started; 8 iterations at N8end).
- **Restarts (no method change).**
  - N16: new `resume` mode in e37 continues the warm-started chain from `n16_1.json`'s endpoint with λ = 0.1, 1e−2,
    1e−3. This is identical to the chain's warm start.
  - N24: bases 18 and N8end rerun with the same seeds (deterministic).
  - N28: restarted from scratch with the same commands. The partial logs are overwritten; they are not results.

## N24 result (`runs/E26_tnodes/n24.json`, `n24_<base>.json`): **bar met**
- 23 probes: 12 at t = 0.8, **11 at t = 1.6** (≥ 9, not inconclusive). Rejects: 3 retraction failures at base 12,
  t = 1.6. Bases 18 and N8end were rerun after the container restart (same seeds).
- **t = 1.6:** median **0.0183**, p90 **0.0343** (bar: median ≤ 0.05, p90 ≤ 0.10). t = 0.8: median 0.0189, p90 0.0354.
- Distances:
  - generator chart 0.59–2.01;
  - kernel chart 0.59–2.00;
  - coin ‖ΔC‖ 0.50–1.74.
- Spearman(distance, per-probe median ratio) = **−0.05** (p = 0.82). Spearman(c, ratio) = **+0.94** (p ≈ 1e−4); c
  0.10–0.21.
- **Reading.** The lock holds at retraction distances up to ~2, about 7× N21's scope, with the same median (0.018).
  It does not weaken with distance; its tightness is set by c (F72/F74).

## N29 (own idea; robustness bar): is the axial lock an artefact of the Euclidean parameter metric?
- **Concern.** The ratio ‖P_K∇y‖/‖∇y‖ uses the Euclidean metric on p, which is chart-dependent.
- **Test.** At N8end, T8 and N10b, for the 4 cone clusters' z + band y₃:
  - compute the family/full ratio of the **dual norm** of ∇y in the coin metric
    G = J_Cᵀ J_C + (2p₄₈)² e₄₈e₄₈ᵀ, where J_C = ∂vec(C)/∂p (real and imaginary parts);
  - family part: covector Kᵀ∇y in the induced metric KᵀGK;
  - eigenvalues below 1e−10·max are dropped, with the ranks reported.
  - The Euclidean ratio is recomputed as a control (must match N14/N21/N23 to 10%). The null is the median over 200
    random covectors.
- **Prediction (H29).** ratio_coin ≤ 0.05 for all 12 cluster × point values: the lock is chart-robust.
- Script: `experiments/e45_n29_metric.py` (FD gradients h = 1e−5, as N21).

### Review of N29 (one fresh reviewer) and amendments (before the registered run)
- **Verdict: OK with amendments.**
- **Reviewer checks.**
  - The dual-norm ratio is basis-independent, ≤ 1, and equals the Euclidean ratio when G = I.
  - G has full rank 49 (condition 12.6–25); KᵀGK has rank 29.
- **Important caveat raised (affects F67/F72/F78).** The lock quantity y = c₃(C)/c uses c = 0.05 + p₄₈², a parameter
  the coin does not depend on.
  - On the family, c equals the cone slopes (≤ 1e−13). Off the family, moving p₄₈ changes y without changing the walk.
  - So ∂y/∂p₄₈ = −2p₄₈·y/c is an artefact of the full gradient. The reviewer estimates it at 0.40–0.74 of the
    Euclidean full-gradient norm (0.6–0.8), and it adds |y|/c to the coin-metric norm.
  - This inflates the denominators of the lock ratios and biases them low.
- **Amendments (all applied).**
  1. **Primary quantity: y_meas = c₃(C)/s**, with s the measured + band H1 slope along z, so ∂y_meas/∂p₄₈ = 0.
     - Checks: y_meas = y, and Kᵀ∇y_meas = Kᵀ∇y, both reported.
     - Report the Euclidean and coin ratios for both y_meas (primary) and the registered y.
  2. Coin-only metric G_C with K_C = K[:48]; the arbitrary (2p₄₈)² weight drops out.
  3. Null from G-isotropic covectors g = Lξ (L = Cholesky factor of G_C).
- **Decision.** H29 is judged on ratio_coin (y_meas) ≤ 0.05 for all 12 values. If the Euclidean y_meas ratios differ
  materially from N14/N21's, F67/F72/F78 must be corrected.
- **Frozen:** sha256 `e45_n29_metric.py` = bfd9569c46ec0ba96305da645787668a65a463256e32efa148d72348acc83977.

## N29 result (`runs/E26_tnodes/n29.json`): primary prediction **not met**. Registered version met. **Correction to F67/F72/F74/F78.**
- Checks: y_meas = y to ≤ 5e−14; Kᵀ∇y_meas = Kᵀ∇y to ≤ 2e−9 (the family gradient is unchanged; only the full gradient
  had the artefact). Null (G-isotropic) 0.78.
- Ratios per cluster (cl1, cl2, cl3, cl4):
  | pt | Euclid, registered y | Euclid, y_meas | coin metric, y_meas |
  |---|---|---|---|
  | N8end | 0.012, 0.022, 0.006, 0.007 | **0.094, 0.094, 0.019, 0.021** | **0.121, 0.105, 0.019, 0.020** |
  | T8 | 0.017, 0.025, 0.015, 0.016 | **0.120, 0.097, 0.040, 0.044** | **0.152, 0.107, 0.039, 0.041** |
  | N10b | 0.012, 0.039, 0.004, 0.004 | **0.085, 0.102, 0.008, 0.009** | **0.133, 0.120, 0.010, 0.010** |
- **H29 (coin metric, y_meas ≤ 0.05 for all 12):** not met. Clusters 1–2 are at 0.10–0.15; clusters 3–4 at 0.010–0.041
  pass. The registered-y version would pass (all ≤ 0.05), but it carries the p₄₈ artefact.
- **Reading.**
  - The p₄₈ artefact inflated the full-gradient denominators of every lock ratio since N14. Removing it raises the
    ratios 3–8×.
  - The lock is real but weaker than reported. Clusters 3–4 stay strongly locked (0.01–0.04, i.e. 20–80× below the
    null). Clusters 1–2 are only moderately constrained (0.09–0.15, about 5–8× below the null).
  - Coin-metric and Euclidean y_meas ratios agree within ~30%, so the chart is not the issue; the denominator was.
- **Implementation error (mine, recorded).** Since N14 the lock ratios used y = c₃/c(p₄₈), whose full gradient includes
  a direction (p₄₈ off the family) that does not change the walk. N21, N23 and N24 inherit this: their family-side
  numbers are valid, but their ratios are biased low. Their bars (median ≤ 0.05 etc.) were judged on biased ratios.

## N30 (correction rerun of N21 with y_meas; bar re-judged)
- **Same sample as N21:** 6 bases, seeds 2100 + node (N8end 2199), t ∈ {0.1, 0.2, 0.4}, 2 per t. The same accept rules
  give the same points, since retraction is deterministic.
- **Only change:** the ratio uses y_meas = c₃/(measured + band slope) (env `N21_YMEAS=1`, tag `n30`). This removes
  the p₄₈ artefact (F79).
- **Re-judged N21 bar.** Pooled median ≤ 0.05 and p90 ≤ 0.10 (bases included). Also report per base, per cluster
  and Spearman(c, ratio).
- **Expectation, stated in advance from N29.** Clusters 1–2 at ~0.1, so p90 > 0.10 and the N21 bar likely fails on
  corrected ratios. Clusters 3–4 are expected to pass on their own (reported per cluster; not a separate bar).
- Run on 1 core: `N21_YMEAS=1 N21_TAG=n30 e40 8 10 12 16 18 n8end`, then `N21_TAG=n30 e40 analyse`.
- e40 changes: `ymeas`, `_measure(p, yf)`, and the tagged analyse output (default behaviour unchanged).

### Review of N30 (one fresh reviewer) and amendments (before the run)
- **Verdict: OK with amendments.**
- **Reviewer checks.**
  - Defaults are unchanged.
  - No accept rule depends on measure(), so the same points are accepted. Base 8's first t = 0.1 probe reproduces c
    and y exactly.
  - y_meas = y on the family (≤ 5e−13), ∂y_meas/∂p₄₈ = 0, and the FD is stable from h = 1e−3 to 1e−5.
- **Amendments (all applied).**
  1. `N21_YMEAS=1` with the default tag is refused (it would overwrite the frozen n21 files). A `ymeas` flag is
     recorded in the JSONs.
  2. **Disclosure:** 2 of the 6 base points (8 = T8 and N8end) are already known from N29.
  3. Check that every N30 point's c equals N21's to 1e−10 (`same_points_as_n21`).
  4. Clusters 3–4 passing on their own will **not** be called "bar met".
- **Frozen:** sha256 `e40_n21_lockmap.py` = d41b0437c59e83bf969e0fbb2abf265d54c84a865929a2ecb3c81745836ba3e2.

## N28 result (`n27_c06_<start>.json`, `n8_n27weyl_c06_*.json`): **inconclusive** (c at floor), and **not c-limited**
- Both starts end with TR collapsed at c = 0.060 (`c<CMIN` rejects). Per the amended rule (c at floor), the result
  is inconclusive.
- Weyl max|c₃|/c along the history (c, value):
  - N8end: (0.100, 0.250) → (0.067, 0.254) → (0.060, **0.256**);
  - T8: (0.100, 0.257) → (0.062, 0.270) → (0.060, **0.268**).
  - It does **not** fall with c (it rises slightly), so the "c-limited" reading is ruled out by the pre-stated rule.
- Vector max|c₃|/c rose: 0.167 → 0.255 (N8end) and 0.211 → 0.261 (T8).
- **Reading.** The Weyl reduction (N27: 1.9 → 0.25) plateaus at ≈ 0.25 regardless of c. The descent moves c down
  without improving the Weyl residual. This is the N10b pattern; a second, softer floor (~0.25) for the spinor
  sector in this family is suggested but not established.

## N30 result (`runs/E26_tnodes/n30.json`): N21 bar **not met** on corrected ratios (as expected in advance)
- Same 42 points as N21 (`same_points_as_n21` True, c to 1e−10); `ymeas` True; 0 rejects.
- **Pooled (corrected):** median **0.086**, p90 **0.129** (bar: ≤ 0.05 and ≤ 0.10). N21's biased values were 0.018 and
  0.035. No base passes on its own (medians 0.056–0.115).
- **Per cluster:**
  | cluster | median | p90 |
  |---|---|---|
  | cl1 | 0.114 | 0.146 |
  | cl2 | 0.094 | 0.165 |
  | cl3 | 0.038 | 0.079 |
  | cl4 | 0.043 | 0.083 |
  - Clusters 3–4 would pass alone, but per the amendment this is not called "bar met".
- Spearman(c, ratio) = +0.34 (p ≈ 1e−4); log-log slope 1.5. The c dependence is weaker than N21's biased +0.76.
- Null 0.77.
- **Reading (corrected F72).** Across the sampled family the axial c₃/c gradient is suppressed about 9× (median) below
  the null for all clusters, and about 20× for clusters 3–4. That is a real but partial constraint, not a 1–2% lock.
  N23/N24's bars are not rerun; their family-side numbers stand, and their ratios are biased low (F79).

## N31 and N32 (correction reruns with y_meas; bars re-judged)
- **N31 = N24 rerun.** Same 6 bases, seeds and t ∈ {0.8, 1.6}; same points expected (checked by c to 1e−10 against
  n24 files). Only the ratio uses y_meas. Env `N21_YMEAS=1 N21_TAG=n31 N21_TS=0.8,1.6`.
  - Re-judged N24 bar: t = 1.6 median ≤ 0.05 and p90 ≤ 0.10.
  - Expectation from F80: fail (median ~0.09).
  - Also report Spearman(distance) and Spearman(c).
  - `analyse_n24` reads `n24_*`, so N31 is analysed with a tag-aware copy (`N21_TAG=n31`; see the amendment below if
    the reviewer requires code).
- **N32 = N19 rerun.** Same points (N8end, T8) and method. y = c₃/(measured + band slope along that direction)
  (env `N19_YMEAS=1`, writes `n32.json`). Re-judged N19 prediction: argmin_s ratio ≥ 0.9 for all non-flat clusters.
  Report the ratios at s = 1 and 1/3.

### Review of N31/N32 (one fresh reviewer) and amendments (before the runs)
- **Correction to the restart note and to N24 (my error).** N24 base 16 was **not** complete when the container
  restarted.
  - `n24.log` stops at 00:24:07 after one t = 1.6 probe (no "DONE 16"); `n24_16.json` has 3 draws and no rejects.
  - So N24's 11 t = 1.6 probes (not 12) came from the kill, not from a reject. Base 16 should have been rerun.
  - N24's bar (≥ 9 t = 1.6 probes, median and p90) was met on that partial set; the result stands as recorded with
    this correction.
- **N31 amendments (applied).**
  1. Per-base prefix check: N24's probes must be a prefix of N31's (same draw index, c within 1e−10). N31 completes
     base 16, adding probes.
     - **The full N31 run decides.**
     - The N24-matched subset (t = 1.6) is reported alongside.
  2. The `ymeas` flag is taken from the files (as in `analyse`).
- **N32 (no change needed).**
  - The reviewer verified the + band slope is direction-independent off the family too (FD gradients along z, 110 and
    111 agree to 2e−10), so per-direction or z-slope division gives the same a + bs.
  - **Control:** the s = 1 ratios must reproduce N29's Euclidean y_meas values to 10%.
  - **Disclosure:** the reviewer computed N32 at N8end in smoke: argmin 1.0 for all 4 clusters; s = 1 ratios 0.094,
    0.094, 0.019 and 0.021 (matching N29).
- **Frozen:** sha256 `e40_n21_lockmap.py` = 6e4205d717ed0a12528b896dc3c5cb8ed28d9fb67fc2d237c4a401ecb8bfbd12; `e39_n18_20.py` = c4ec39094c7923ed038cdf668b08568627cdd5889d4919891136041938b3d3cd.

## N32 result (`n32.json`): re-judged prediction **met**; control passes
- **Prediction (argmin_s ≥ 0.9): met.**
  - N8end: argmin s = 1.0, 1.0, 1.0, 1.0.
  - T8: argmin s = 1.0, 1.0, **0.933**, 1.0. N19's failing cluster (0.867) moves inside the bar with y_meas.
  - None is flat-unresolved.
- **Control (s = 1 ratios vs N29 Euclidean y_meas, 10%): passes.**
  - N8end: 0.0936, 0.0936, 0.0187, 0.0207 (N29: 0.0936, 0.0936, 0.0187, 0.0207).
  - T8: 0.1203, 0.0966, 0.0402, 0.0439 (N29: 0.1203, 0.0966, 0.0402, 0.0439).
- **Descriptive.**
  - Ratio at s = 0: 0.14–0.50. Clusters 1–2 fall steeply only for s > 0.8.
  - For T8 cl3 the minimum is 0.0396 at s = 0.933, vs 0.0402 at s = 1.
- **Disclosure.** The reviewer had seen the N8end values before the run. T8 was not seen.
- **Reading.**
  - With the p₄₈ artefact removed, the locked combination is the axial one (s ≈ 1), as in F71.
  - The lock strength is F79/F80's: ~0.1 for clusters 1–2 and ~0.02–0.04 for clusters 3–4.

## Round 8, batch after N32: N33 (analytic, F67), N34 and N35 (own ideas). Pre-registered before running; one reviewer for the batch.

### N33 (analytic, F67): exact axial closed form for the cone third order
- **Derivation (done before registration; checked only on a coin outside the test set, seed 99).**
  - Along an axis D³ = D, so e^{−ikD} = I − i sin k D + (cos k − 1) D².
  - Reduce U(k) = E(k)U₀ to a cone cluster P (Schur/Feshbach). For an h = PDP eigenband b with eigenvalue s = c:
    - c₃ = −s/6 + s³/6 + Re(−A/2 + iC) + c·R_in, where
    - A = ⟨b|DGD²|b⟩ + ⟨b|D²GD|b⟩ with G = U₀(l₀ − U₀)⁻¹ on Q = 1 − P;
    - C = i⟨b|DG(QDU₀ − l₀s)R₀D|b⟩ with R₀ = (l₀ − U₀)⁻¹ on Q;
    - R_in = −(1/c)Re Σ_{b′≠b} Y_{bb′}Y_{b′b}/(s − s′), where Y = −PD²P/2 − PDGDP is the in-cluster O(k²) mixing.
  - With G = −1/2 + iK, where K = ½cot((ω₀ − ω_m)/2) on Q, this reduces to
    - **c₃/c = −1/6 + c²/6 + (1 − m_b)/4 + ⟨Ku|(D − s)|Ku⟩/s + R_in**, where u = QDb and m_b = ⟨b|D²|b⟩;
    - and c₂ = ⟨u|K|u⟩.
  - The lattice "1/6" is the first-order sin k term. The geometric term T1 = (1 − m_b)/4 ≥ 0 is the weight of b on
    the D = 0 channels. All coin dependence beyond h is in T2 = ⟨Ku|(D − s)|Ku⟩/s.
  - **Symmetry lemma (prediction, not yet checked on the test set).** D along an axis commutes with C₄ about that
    axis, and C₄ splits a T cluster (eigenvalues 1, ±i) and a Weyl cluster (e^{±iπ/4}) into distinct sectors. So Y is
    diagonal in the h basis and **R_in ≡ 0 along the axes for every O-covariant coin**, on or off the family.
    - Consequence: F69/F70's in-cluster mechanism (ψ′ = 0 on the family) cannot be what keeps the *axial* c₃ near
      1/6, since axially it vanishes everywhere.
  - Seed-99 dev check (all T and Weyl rows): identity ≤ 4.5e−11; c₂ closed form ≤ 2e−15; R_in ≤ 1e−29.
- **Test set.**
  - Family points: lm_tensor_0..19 with matched 4 T clusters and max |t₂| ≤ 1e−6, plus N8end, N11end and N10b.
  - Rows: 4 matched clusters × 3 axes, + band.
  - Generic: the N18 coins (seed 7, 5 coins), all non-spinor T clusters with axial min h splitting > 0.03.
- **Predictions (registered).**
  - **P1:** |c₃ closed form − e38 c₃| ≤ 1e−9 and |c₂ closed − e38| ≤ 1e−9 on all rows.
  - **P2:** |R_in| ≤ 1e−8 on all family rows. I also report the generic max, where the symmetry lemma predicts ~0.
  - **P3 (risky; F67's "near 1/6"):** max |dev| = max |c₃/c + 1/6| ≤ 0.02 over family rows. In code, `P3` is
    |R_out| ≤ 0.02. **I register dev as the decisive quantity** and report both.
  - **P4:** median generic |dev| ≥ 5 × median family |dev|. The coded P4 (|R_in|/|R_out| ≥ 3) is **withdrawn before
    the run**: the symmetry lemma predicts R_in ≡ 0, which makes it meaningless.
  - Descriptive: T0 = c²/6, T1, T2 on the family vs generic; tightness of the crude bound.
- **Limits.** This is an exact identity, not an explanation of why T1 + T2 ≈ −c²/6 on the family. It gives no bound
  sharper than the crude triangle bound.

### N34 (own idea): which closed-form term carries the partial axial lock (F80)?
- At N8end, T8 and N10b, take FD gradients (h = 1e−5, all 49 coordinates) of T0, T1, T2 and dev for the 4 matched
  clusters (z axis, + band). Family/full ratio as in N29 (Euclidean, K = kernel_nogap).
- **Control:** the dev ratio equals N29's Euclidean y_meas ratio (same quantity) to 2% relative; sum_check ≤ 1e−9.
- **H34 (cancellation):** at every point, for ≥ 3 of 4 clusters, ratio(T1) > 2·ratio(dev) and ratio(T2) >
  2·ratio(dev).
  - If not met, the lock sits in one term. That term's identity is reported either way.

### N35 (own idea + correction): Weyl cones with y_meas and the closed form
- N26 rerun (`e47_n35_weyl_ymeas.py`, same points and FD) with y = c₃/s, s = measured axial slope (F79 correction).
  Adds the N33 closed form for the Weyl + bands.
- **H35a (as N26):** n_unlocked (ratio ≥ 0.2) ≥ 3 of 4 at every point.
- **H35b:** |T2| > |T0| + |T1| in ≥ 75% of the 12 Weyl rows (the spread of Weyl c₃/c, −0.17 to −4.4, is the
  coin term).
- Closed-form identity ≤ 1e−9 and R_in ≤ 1e−8 on Weyl rows (symmetry lemma).

### Review of N33–N35 (one fresh reviewer): OK with amendments; all adopted before the runs
- **Derivation.** The reviewer independently fitted eigenphase polynomials of U(kz) on the seed-99 coin only. The
  fit matches e38, c3_pred and the closed form to ~1e−5 for all T and Weyl clusters, including a near-degenerate pair
  (Q-gap 0.0135, c₃ ≈ ±33). The sign and wrapping of K were checked.
- **C₄ lemma: correct.** Y, h and G commute with the order-8 stabiliser of z, whose sectors are 1-dimensional.
  - Wording corrected: T2 has rotation eigenvalues −1, ±i; E5/2 has e^{±3iπ/4}. Still distinct.
  - **P2 therefore holds by construction.** It is a consistency check, not a risky prediction.
- **Amendments (applied).**
  1. P3 decides on max |dev| over family clusters (≤ 0.02); R_out is descriptive.
  2. P4 = median generic |dev| ≥ 5 × median family |dev|; the R_in/R_out ratio test is removed.
  3. Generic Q-gap filter: **gap ≥ 0.05 is decisive for P4.** P4 without the filter and the family gap minimum are
     reported.
  4. Medians and counts are per cluster (z row). The x and y rows are a consistency check (axis spread reported).
  5. **The t₂ ≤ 1e−6 filter applies to all family points, including N8end, N11end and N10b.** Skipped points are
     logged with t₂ and matched status.
  6. e47: the KeyError path is fixed (`res.get`).
  7. e47: lattice is per cluster (−1/6 + s²/6); a check of y3 (Cauchy) against c3_e38/s is added.
  8. H35b is relabelled descriptive: it is largely fixed in advance (T1 ≤ 0.25, T0 tiny, N26 spread known). **H35a
     decides N35.**
  - The e46 `__main__` dispatch is consolidated.
- **N34 control** is valid per the reviewer: same z direction, band index 2, Euclidean ‖Kᵀg‖/‖g‖ and matched
  ordering as N29. The only difference is Cauchy vs exact c₃; the 2% tolerance stands.
- **Disclosure.** The reviewer evaluated only the seed-99 coin. One attempted family-point script (t₂ and
  h-splittings only) was blocked before running. No test-set values were seen.
- **Frozen:** sha256 `e46_n33_axial.py` = e72b9b3aba7b45fce03c6a4cacdc463f718026ea70ac0ff136c4a2b48483e009; `e47_n35_weyl_ymeas.py` = 8c04d3488ccf1a17e89c64b74df098c0b4d924799492518594da2fed107ea022.

## N33 result (`n33.json`): P1 ✓, P2 ✓ (by construction), **P3 ✗**, P4 ✓
- Data: 13 family points (lm_tensor 0, 2, 4, …, 18, N8end, N11end and N10b), 52 family clusters, and 28 generic
  clusters (23 with gap ≥ 0.05). Axis spread 1.4e−15.
  - Skipped by the t₂ ≤ 1e−6 filter: the 10 odd lm_tensor points, with t₂ = 2e−5 to 7e−3. T7 is also unmatched.
- **P1 ✓.** Closed form vs e38: c₃ 5.0e−14, c₂ 4.4e−16.
- **P2 ✓.** R_in ≤ 5e−26 on the family and 1.5e−23 generic, so the C₄ lemma holds off the family too.
- **P3 ✗.** Family max |dev| = **0.046** (bar 0.02); median 0.018. The family minimum gap is 0.150.
- **P4 ✓.** Generic median |dev| is 0.297 (gap ≥ 0.05) and 0.326 unfiltered, against a family median of 0.018:
  **16×** (bar 5×).
- **Terms (medians).**
  - Family: T0 = c²/6 = 0.004, T1 = (1 − m_b)/4 = 0.141, T2 = −0.133.
  - Generic: 0.005, 0.162, −0.270.
- The crude triangle bound is useless (max 410; |R_out|/bound median 3e−4).
- **Reading.**
  - Axially, c₃/c = −1/6 + c²/6 + T1 + T2 exactly, with the in-cluster channel closed by C₄ for every coin.
  - "Near 1/6" means T2 ≈ −T1: the coin term nearly cancels the geometric D = 0 weight. On the family this holds to a
    median of 0.018 and at worst 0.046; at generic coins the residual is ~0.3.
  - F67's "frozen near 1/6" is therefore 1/6 ± 0.05 on the family, not ± 0.02. The cancellation is exact in form
    but not explained: no identity forces T1 + T2 = 0.

## N34 result (`n34.json`): H34 **not met**. The lock sits in the coin term T2; T1/T2 cancellation is secondary.
- **Control ✓.** The dev ratios equal N29's y_meas to < 1% (N8end 0.0938, 0.0936, 0.0186, 0.0206; T8 0.1204,
  0.0966, 0.0402, 0.0440). sum_check ≤ 5e−16.
- **H34 ✗.** Clusters meeting both conditions: N8end 1/4, T8 0/4, N10b 2/4.
- **Gradient norms.**
  - The full gradient of dev is almost entirely T2's (0.09–0.35). T1's and T0's full gradients are only 0.004–0.03.
  - On the family, T2's gradient drops to 0.009–0.023 (ratios 0.015–0.24).
  - T1 is not locked (ratios 0.30–0.71), but it is small in absolute terms.
  - For clusters 1 and 3, the family gradients of T1 and T2 partly cancel (e.g. N8end cl3: 0.016 and 0.018 → dev
    0.005).
- **Reading.** The tensor-null family mainly suppresses the variation of the coin term T2 = ⟨Ku|(D − s)|Ku⟩/s,
  where all generic variation lives. T1–T2 cancellation adds a further factor ≲ 3 for some clusters.

## N35 result (`n35.json`): H35a **met**. The Weyl cones stay unlocked with y_meas (corrected N26).
- Weyl family/full ratios (y = c₃/s), with N26's biased values for comparison:

  | Point | N35 ratios | N26 (biased) |
  |---|---|---|
  | N8end | 0.84, 0.99, 0.45, 0.92 | 0.37, 0.78, 0.27, 0.46 |
  | T8 | 0.94, 0.99, 0.44, 0.97 | — |
  | N10b | 0.70, 0.97, 0.33, 0.83 | — |

  - n_unlocked = 4/4 at every point; none locked.
- **Checks.** Cauchy y3 vs c3_e38/s ≤ 4.5e−10. Closed form ≤ 4.6e−16. R_in ≤ 5e−29.
- **Descriptive (H35b, labelled descriptive):** 12/12.
- **Unregistered observation.** On all 12 Weyl rows **T1 = (1 − m_b)/4 = 1/6 to 5e−16**, i.e. m_b = 1/3 exactly.
  - So for the Weyl cones the lattice −1/6 cancels exactly and c₃/c = c²/6 + T2.
  - For T clusters, T1 varies (0.13–0.21 generic).
  - Likely a spinor-sector symmetry, not checked analytically.

## Round 8, batch after N35: N36 and N37 (own ideas). Pre-registered before running; one reviewer for the batch.

### N37 (analytic lemma, cheap check): the axial geometric weight m_b is fixed by symmetry for Weyl cones
- **Lemma.**
  - Every N′ row is a unit face vector (checked: entries in {−1, 0, 1}, one nonzero per row). So
    Σ_axes D_axis² = I.
  - For an O-covariant coin, a cluster space V is invariant. A C₃ about the body diagonal conjugates D_z² into D_x²
    and D_y², so tr_V(P D_axis² P) = dim V / 3 for each axis.
  - C₈ (the stabiliser of z) commutes with P D_z² P, and its sectors in V are 1-dimensional, so P D_z² P is diagonal
    in the h basis.
  - C₂ about x maps z → −z. It leaves D_z² invariant, flips h, and swaps the ± bands, so m_+ = m_−.
  - Hence: **a 2-dim (Weyl) cluster has m_± = 1/3 exactly**, and a T cluster has m_+ = m_− = (1 − m₀)/2 with m_+
    free.
  - With N33: **axial Weyl c₃/c = c²/6 + T2 exactly** (T1 = 1/6 cancels the lattice −1/6), for every O-covariant
    coin. This explains N35's observation.
- **P37 (check on the seed-7 generic coins, all clusters, 3 axes):** Weyl |m − 1/3| ≤ 1e−12; T |m_+ − m_−| ≤
  1e−12 and |Σm − 1| ≤ 1e−12; Σ D² = I exactly.
  - Control (not a bar): the T m_+ spread across generic clusters is reported; the lemma predicts it is not fixed.
  - Other clusters (4-dim spinor, 1-, 2-dim vector): tr/dim = 1/3 is reported.

### N36 (own idea, discriminating): can the family move one cone's axial c₃/c away from −1/6?
- F83 says the family keeps |dev| ≤ 0.046 at 13 points, but the points came from descents with other objectives.
  This asks whether the family *confines* dev.
- **Method.** From N8end, run N8's constrained trust-region descent (e32.run, retraction onto U1 + tensor null, gap
  floor 0.25, CMIN 0.10, maxit 40) with rt patched to the single residual dev_j − (±0.2).
  - dev_j is the exact closed form (z axis, + band) for matched cluster j.
  - 8 runs: j = 0..3 × sign ±.
- **H36 (confinement):** in every run, max |dev| along the accepted path ≤ 0.10. Start |dev| ≤ 0.039.
  - If any run reaches |dev| ≥ 0.10 with all acceptance checks passed, the family does not freeze the axial value
    near 1/6. "Frozen" (F67) is then refuted for that cluster.
- **Reported:** final dev (recomputed), status, iterations, path length, final c, last rejects (walls, CMIN). A stall
  at the gap or CMIN floor is reported as floor-limited, not as confinement by the family.
- **Limits.** Local search from one start. Confinement here means within the floors and 40 iterations.

### Review of N36/N37 (one fresh reviewer): BLOCK on N36 until amendments 1–3; N37 OK. All amendments adopted.
- **N37 lemma: correct.** The reviewer checked numerically:
  - NPRIME rows are unit face vectors; frames and NPRIME are left-covariant (error 0); U₀ commutes with every L_q to
    1e−15.
  - The stabiliser sectors are distinct: E1/2 e^{±iπ/4}, E5/2 e^{±3iπ/4}, T1 {1, ±i}, T2 {−1, ±i}.
  - Seed 99: m = 1/3 exactly for E1/2 and E5/2; T m₊ = m₋ and tr/dim = 1/3 for every cluster.
  - **Wording adopted:** C₂ₓ conjugates C₄z to its inverse, so it swaps conjugate sectors. Hence m₊ = m₋
    independent of band ordering.
  - Caveat: for the vector E cluster, h = 0 is degenerate. Only tr/dim is reported there.
- **N36 amendments (applied in e48).**
  1. 1-row Jacobian: `gap_rank_trunc` is wrapped to return rk = 1. The original crashed in preflight (confirmed by
     the reviewer).
  2. The structural test is reported as N/A (rank-1 residual).
  3. Cluster tracking re-anchors REF on every accepted point (via run()'s `tcl` call) with tolerance 0.12.
     Tracking failures are counted separately.
  4. The signed dev at every accepted point is recorded (`dev_path`). Refutation is decided on max |dev| over the
     path and the final point, which is robust to overshoot.
  5. **Outcome classes (registered):**
     - **refuted:** |dev| ≥ 0.10 is reached;
     - **budget-limited:** maxit is reached;
     - **confined:** the trust region collapsed with only 'no decrease' rejects;
     - **floor-limited:** the trust region collapsed with gap, CMIN, cone, clusters or retraction rejects;
     - **other.**
     - **Confinement is claimed only for confined runs; floor- and budget-limited runs are inconclusive.**
     - Note: N8end starts at the gap floor (0.25) with c = 0.113 against CMIN 0.10.
  6. dev − dev0 and the start family-gradient norm ‖Kᵀ∇dev‖ are reported. "Exact" means e38 c₃; it agrees with the
     closed form to 5e−14.
- **Disclosure.** The reviewer saw only N8end values that were already public (c, gaps, ω, dev of j = 1) and seed-99
  m values (T1 m₊ = 0.398, T2 m₊ = 0.260). No seed-7 or N36 values were seen.
- **Frozen:** sha256 `e48_n36_37.py` = 7df0d03914ffdab361547bd33fbfd554798f5d0c79d828aaa36d4dbfe2501a38.

## N37 result (`n37.json`): P37 **met**
- Σ D² = I exactly. Weyl |m − 1/3| ≤ 2.1e−15. T |m₊ − m₋| ≤ 5.3e−15; |Σm − 1| ≤ 2.2e−15.
- All other clusters have tr/dim = 1/3 to 1.3e−15.
- Control: T m₊ ranges 0.158–0.468 at generic coins (spread 0.31), so it is not fixed, as the lemma predicts.
- **Reading.** For every O-covariant coin, the axial Weyl third order is c₃/c = c²/6 + ⟨Ku|(D − s)|Ku⟩/s exactly. The
  lattice 1/6 is cancelled by geometry, so the Weyl axial value is set entirely by the coin term. For vector cones,
  T1 = (1 − m₊)/4 ∈ [0.13, 0.21] is not fixed.

## N31 result (`n31.json`, corrected N24): bar **failed**, as expected after F79
- **Full run (decides):** 24 probes, 12 at t = 1.6.
  - t = 1.6: median **0.079**, p90 **0.129** (bar: median ≤ 0.05 and p90 ≤ 0.10).
  - t = 0.8: median 0.085, p90 0.130.
- Distance range 0.59–2.17. Spearman(distance) 0.002 (p = 1.0); Spearman(c) **+0.92** (p ≈ 1e−4).
- **N24-matched subset** (11 probes at t = 1.6, 44 ratios): median 0.080, p90 0.130.
- **Prefix check:** passes at all 6 bases.
- Rejects: base 12 had 3 retractions at t = 1.6; base 16 had 1.
- **Reading.** Corrected for the p₄₈ artefact, the partial lock (~0.08, null 0.77) persists out to family distance
  ~2, with no decay with distance, and strengthens at lower c. N24's "median 0.018" (F78) is superseded.

## N38 (own idea; N36 variant, registered after N36's first run): confinement descent with the lower floors B
- **Motivation (disclosed).** The first N36 run (j = 2, +) ended floor-limited: c reached CMIN 0.10 with dev moving
  only 0.001. With the floors at gap 0.25 / CMIN 0.10, N36 may be inconclusive.
- **Method.** As N36, with the same code, H36 bar (|dev| ≥ 0.10 refutes), outcome classes and runs (j = 0..3 × ±),
  but floor B: E17.GAP = 0.15 and CMIN = 0.06 (env `N36_FLOOR=B`). Start N8end; maxit 40.
  - Output: n36_<j><sgn>_B.json. The default floor A behaviour is unchanged (the running N36 processes loaded the
    earlier file).
- **H38:** as H36. Confinement is claimed only for 'confined' runs.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = 06f9214c3eab7701a7374ab0b20de77a63d5eb3e28a9e484cfabccc95cad84d1.

### Review of N38 (one fresh reviewer): BLOCK on a path bug; all amendments adopted
- **Bug (mine).** `OUT / f'…' + …` raised TypeError at the summary write. It would have hit every run started with
  the N38 version of e48, including the floor-A runs.
  - Fixed: `OUT / (… + '.json')`.
  - **No run loaded the buggy file.** The two running N36 processes started at 02:09 and 02:17, before the edit. The
    queued N36 runs will load the fixed file. Their floor-A behaviour is unchanged.
- **Floors (reviewer-checked).** accept_ok, trial pinning, walls and the retraction read E17.GAP and N8.CMIN at call
  time. Nothing is copied at import. The N8end start is feasible under B. Floor B is N11's pre-existing pair, not
  tuned.
- **Added.**
  - N38 is not independent of N36.
  - The other 7 floor-A N36 results were unseen when N38 was registered.
  - All 8 B runs will be reported; floor-A N36 is not superseded.
  - Tracking TOL 0.12 is below the B gap of 0.15.
  - B runs log to `n36_<j><sgn>_B.log`.
- **Reviewer disclosure.** It saw file names only, no values.
- **Frozen:** sha256 `e48_n36_37.py` = 1d0927881761c9b944c884b00b537bc240a147881f19f3f66306dbf4859c98b5.

## N16 result (`n16_<λ>.json`; descriptive Pareto front, achieved points = upper bounds)
- U1 is kept exactly. maxit 30 per λ; every λ ended at maxit. Warm-started chain from N8end. A container restart
  killed the chain; λ = 0.1 → 0.01 → 0.001 were resumed from n16_1.json and n16_0.1.json as recorded.

  | λ | max\|c₃\|/c | max\|t₂\| | c |
  |---|---|---|---|
  | 10³ | 0.1666 | 2e−6 | 0.113 |
  | 10² | 0.1666 | 1e−5 | 0.113 |
  | 10 | 0.1664 | 8e−5 | 0.113 |
  | 1 | 0.1650 | 5.9e−4 | 0.113 |
  | 0.1 | 0.1506 | 6.0e−3 | 0.117 |
  | 0.01 | 0.1078 | 0.045 | 0.188 |
  | 0.001 | 0.0771 | 0.080 | 0.174 |
  | 0 (separate, from N8end) | 0.0867 | 0.108 | 0.113 |

  - The λ = 0 run is dominated by the λ = 0.001 point: local optimiser, 30 iterations.
- **Reading (registered criterion).** max|c₃|/c ≤ 0.01 was not reached at any λ. Even giving up the tensor second
  order entirely (max|t₂| ~ 0.1) gets only to ~0.08.
  - Lowering max|c₃|/c by 0.016 costs max|t₂| 6e−3; by 0.09 it costs ~0.08.
  - The second- and third-order targets are in direct conflict near this family, and the third order is also hard
    with U1 alone.

## N39 (own idea, discriminating): with U1 alone, can the cone third order be driven toward zero?
- **Motivation.** F88's λ ≤ 0.001 points reached max|c₃|/c ≈ 0.08, but every λ ended at maxit (30 iterations).
  "Hard with U1 alone" is untested beyond 30 iterations.
- **Method.** e37 `resume 0.001 0` (env `N16_TAG=_n39`, `N16_MAXIT=120`): λ = 0, minimising ‖c₃/c‖ over the
  12 cone components with U1 exact.
  - Start: the λ = 0.001 endpoint (max|c₃|/c 0.077).
  - Same acceptance as N16: gap ≥ 0.25, c ≥ 0.10, cone check. Output `n16_0_n39.json`.
- **H39:** after ≤ 120 iterations, max|c₃|/c ≥ 0.04.
  - **Refuted** if it falls below 0.04.
  - If it reaches ≤ 0.01 with the cone checks passing, that is a significant claim ("third-order cone flatness is
    reachable with U1 alone"). It would get a second, adversarial reviewer before being reported as such.
- **Reported:** status (maxit, no decrease, or clusters in FD), max|t₂| (descriptive), c, min gap, the iteration
  history of max|c₃|/c.
- **Limits.** Local LM from one start; the objective is the norm, not the max.
- **Frozen (pending review):** sha256 `e37_n16_pareto.py` = 3fe0c4e15928cab5759300a4e2a83a20a3fffb5abdb10406270587c5ffac7095.

### Review of N39 (one fresh reviewer): BLOCK on a bug (mine); all amendments adopted
- **Bug.** My comment was placed inside the `write_text(...)` call, so the frozen version would have written no JSON.
  Fixed. A smoke test (`N16_MAXIT=1`, tag `_smoke`, one iteration) checks the write; its value is disclosed when
  it lands.
- **Checks (reviewer).**
  - Tagging and maxit are correct, and defaults are unchanged.
  - The λ = 0 zero rows are harmless.
  - **No p₄₈ bias:** U1 pins h² = c², so the measured slope equals cval to ~1e−10 after retraction.
- **Amendments.**
  1. Bug fixed, re-frozen, smoke test.
  2. The endpoint reports max|c₃|/min(cone slopes) and its difference from max|c₃|/c (expected ≤ 1e−6).
  3. **H39 is judged on the final p**, not on the history minimum. The history records obj (= norm²) and c per
     iteration.
  4. A final value in 0.01–0.04 refutes H39, but no significance is claimed.
  5. A final value ≤ 0.01 also requires an e38 exact-formula / eigenphase cross-check on all 12 components, plus the
     adversarial reviewer.
- **Reviewer disclosure.** No N39 outputs seen.
- **Frozen:** sha256 `e37_n16_pareto.py` = 5d9af207916a801919054d838fe03d93f2967a599a14b20431feffbaf0c80ec0.
- **Smoke test (disclosed).** The JSON is written. After 1 iteration from the λ = 0.001 endpoint: max|c₃|/c 0.0744;
  slope vs c difference 1.8e−15. The registered N39 run starts from the same λ = 0.001 endpoint, not from the smoke
  point.

## N36 result (floor A, 8 runs, `n36_<j><sgn>.json`): H36 **inconclusive**. No run refuted, none confined.

| run | class | dev start → final | max\|dev\| | c final | iterations | path |
|---|---|---|---|---|---|---|
| 0+ | budget-limited | 0.0177 → 0.0575 | 0.058 | 0.298 | 40 | 6.67 |
| 0− | floor-limited (CMIN) | 0.0177 → 0.0158 | 0.018 | 0.100 | 20 | 0.33 |
| 1+ | budget-limited | 0.0389 → 0.0614 | 0.061 | 0.308 | 40 | 6.69 |
| 1− | floor-limited (CMIN) | 0.0389 → 0.0323 | 0.039 | 0.100 | 28 | 0.75 |
| 2+ | floor-limited (CMIN) | 0.0008 → 0.0019 | 0.002 | 0.100 | 20 | 0.29 |
| 2− | budget-limited | 0.0008 → −0.0451 | 0.045 | 0.295 | 40 | 6.42 |
| 3+ | floor-limited (CMIN) | 0.0000 → 0.0012 | 0.001 | 0.100 | 20 | 0.29 |
| 3− | budget-limited | 0.0000 → −0.0493 | 0.049 | 0.302 | 40 | 6.67 |

- No tracking failures.
- **Reading.**
  - In every direction that does not hit CMIN, dev moves steadily: 0.02–0.05 over a family path of ~6.7. That is
    ~0.006 per unit, consistent with the small family gradients (0.005–0.014), while c rises to ~0.3.
  - In the other directions, c falls to the CMIN floor almost at once.
  - So the family does not visibly confine dev. It moves it slowly. Within 40 trust-region steps (max step 0.2),
    |dev| stays ≤ 0.061.

## N40 (own idea; follow-up registered after N36, before any continuation): extend the budget-limited runs
- **Method.** Continue the 4 floor-A budget-limited N36 runs (0+, 1+, 2−, 3−) from their endpoints
  (`n8_n36_<j><sgn>_14.json`).
  - Env: `N36_START`, `N36_SUFFIX=_c`, `N36_MAXIT=60`.
  - Same target ±0.2, floor A, classes and tracking. dev_start is the endpoint value.
- **H40 (non-confinement):** at least 2 of the 4 continuations reach |dev| ≥ 0.10, on the path or at the final
  point. Linear extrapolation of N36's rate (~0.006 per unit, ≤ 0.2 per step) gives +0.06–0.07 in 60 steps.
  - If fewer than 2 reach 0.10 and the runs are 'confined' (no-decrease collapse), that supports a soft confinement.
- The N38 (floor B) budget-limited runs may get the same continuation as N40b after N38 finishes. That will be
  registered separately.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = 42b2fa112ed280e35544be4bed878af2f9ab30a97348487cdd89bf8c18e1bfb0. The defaults are unchanged; the running N38 chain
  loads this file for its remaining runs.

### Review of N40 (one fresh reviewer): BLOCK on preflight; all amendments adopted
1. **Preflight blocker.** Re-retracting the endpoints moves 0+ by 1.41e−10 and 1+ by 1.08e−10, above run()'s
   1e−10 preflight (a). Both would have failed.
   - Fix: each endpoint is retracted once and saved as `n8_n36_<run>_14_r.json`. e32 is not loosened.
   - Moves: 1.4e−10, 1.1e−10, 2.9e−11, 1.9e−11; Δc ≤ 3e−13. Second-retraction moves 8.0e−11, 4.0e−11, 1.6e−11,
     8.9e−12, all under the preflight. U1 ≤ 1e−13, t₂ ≤ 1.1e−15.
2. **Restart cost.** delta restarts at 1e−3 and needs ~7 accepted steps to reach 0.2, i.e. ~1.2 path units (~6
   steps' worth).
3. **Expectation corrected.** N36's late rate (path 5.3 → 6.7) is 0.0026–0.0052 per unit. About 10.8 more units
   projects final |dev| ≈ 0.08–0.10, not the +0.06–0.07 from the average rate. H40 (≥ 2 of 4 reach 0.10) is
   therefore a close call. It is kept as registered.
4. **Outcome meanings.** Budget-limited again means inconclusive. Slowdown criterion: N40's late rate (per unit path,
   last third) is reported against N36's late rate. A late rate below half of N36's is read as soft saturation.
5. **Components.** The per-step path records dev, c, T0 = c²/6, T1, T2 and min gap. dev − c²/6 is reported; T0 grows
   with c and helps the + runs. **2− and 3− are the cleaner tests.**
6. **Trajectories.** c, n_pinned, walls and min gap along the path, and dev against path length (from the n8 files
   and path_terms). 'acc:clusters' rejects are reported separately from the gap and CMIN floors.
7. Logs go to `n36_<run>_c.log`.
- **Reviewer disclosure.** It saw the four retract moves and the N36 json/n8 trajectories (already recorded above).
  It ran nothing that changes state.
- **Frozen:** sha256 `e48_n36_37.py` = da3fbcd9a7821941dd798cce727177a5527d3b51692f68fa9d33fa4b44c644a6. Defaults are unchanged; the new path_terms field is additive.

## N38 result (floor B, 8 runs, `n36_<j><sgn>_B.json`): H38 **inconclusive**. No run refuted, none confined.

| run | class | dev start → final | max\|dev\| | c final | iterations | path |
|---|---|---|---|---|---|---|
| 0+ | budget-limited | 0.0177 → 0.0701 | 0.0701 | 0.266 | 40 | 6.67 |
| 0− | floor-limited (CMIN) | 0.0177 → 0.0073 | 0.0177 | 0.060 | 31 | 1.65 |
| 1+ | budget-limited | 0.0389 → 0.0638 | 0.0638 | 0.281 | 40 | 6.67 |
| 1− | budget-limited | 0.0389 → −0.0893 | 0.0893 | 0.069 | 40 | 6.63 |
| 2+ | floor-limited (CMIN) | 0.0008 → 0.0046 | 0.0046 | 0.060 | 20 | 1.33 |
| 2− | budget-limited | 0.0008 → −0.0894 | 0.0894 | 0.301 | 40 | 6.68 |
| 3+ | floor-limited (CMIN) | 0.0000 → 0.0040 | 0.0040 | 0.060 | 25 | 1.26 |
| 3− | budget-limited | 0.0000 → −0.0997 | **0.0997** | 0.296 | 40 | 6.68 |

- No tracking failures.
- **Reading.**
  - The lower floors let dev move further than floor A: up to 0.0997 in 3− (bar 0.10, not reached), and
    −0.089 in 1− and 2−.
  - The 1− run crossed zero and moved by 0.128 in total.
  - The family moves dev at ~0.013–0.015 per unit path in the − direction. This is a slow drift, not a freeze.

## N40b (registered after N38, before any continuation): continue the 5 budget-limited floor-B runs
- **Runs and settings.** Same protocol, amendments and H40-type bar as N40, at floor B (env `N36_FLOOR=B`).
  - Runs: 0+, 1+, 1−, 2−, 3−, from `n8_n36_<run>_B_14_r.json`, 60 iterations each.
- **Retraction of the start points (at floor B).**
  - Moves: 5.8e−11, 2.8e−12, 8.5e−14, 3.9e−12, and 1.6e−9 for 2−.
  - The 2− endpoint needed 4 retractions (linear convergence: 9.1e−10, 4.1e−10, 1.9e−10, 8.5e−11) before the next
    move fell below run()'s 1e−10 preflight. Its total move is 1.6e−9 and Δc 5e−12.
- **H40b:** at least 3 of the 5 reach |dev| ≥ 0.10, on the path or at the final point.
  - 3− (0.0997), 1− and 2− (0.089) are expected to cross 0.10 unless dev saturates.
  - Budget-limited again means inconclusive. The late-rate slowdown criterion is as in N40.
- **Limits.** Not independent of N36, N38 or N40. The reviewer for N40 covered the protocol. Only the floor and the
  starts differ.

### Review of N40b (one fresh reviewer): OK with amendments; adopted
- **Preflight at floor B (reviewer-checked).**
  - Re-retraction moves: 3.0e−12, 3.8e−13, 2.2e−11, 3.9e−11, 7.6e−13, all under 1e−10.
  - u1 ≤ 2e−14, t₂ ≤ 1.2e−15, min gap 0.1500, c ≥ 0.0688.
  - The 4× retraction changed 2−'s dev by 3.5e−12.
- **Amendment 1: stated expectation.**
  - Late rates per unit path (last 10 iterations): 3− −0.0070, 1− −0.025, 2− −0.009, 0+ +0.006, 1+ +0.0026.
  - Linear extrapolation predicts **4 of 5 crossings** (all but 1+). 3− starts 0.0003 short of the bar.
  - So H40b (≥ 3 of 5) is near-trivial **unless dev saturates**. The discriminating test is the late-rate slowdown
    criterion: a late rate below half of the N38 late rate means soft saturation.
- **Amendment 2:** 1− starts at c 0.069 against CMIN 0.06 and may end floor-limited.
- **Amendment 3:** frozen sha256 `e48_n36_37.py` is unchanged since N40 (da3fbcd9…).
- **Amendment 4:** the launch is guarded: N36_FLOOR=B is set explicitly, and a run is skipped if its output file
  exists.
- **Amendment 5:** escaped backticks fixed.

## N39 result (`n16_0_n39.json`): H39 **met**. With U1 alone, max|c₃|/c stays at 0.075.
- The run reached maxit (120 iterations, all accepted).
- **Final p:** max|c₃|/c = **0.0755** (bar ≥ 0.04). max|c₃|/(measured slope) agrees to 5e−13.
  - max|t₂| 0.101, c 0.109, min gap 0.250 (at the floor).
- **History.** 0.0744 (it 0) → 0.0757 (it 9) → 0.0755 from it 19 to it 119. The norm keeps falling slightly (it is
  the objective) while the max stays flat.
- **Reading.**
  - Near this start, U1-preserving coins cannot lower the cone third order much below ~0.075 without hitting the gap
    floor. The run ends at it with a pinned gap.
  - Third-order cone flatness is not reachable locally with U1 alone (local; one start; the gap floor is active).

## N41 (own idea, discriminating; follow-up of N39): is the U1-only floor 0.075 set by the gap floor?
- **Method.** e37 `resume 0_n39 0` from the N39 endpoint. λ = 0, U1 exact, 120 iterations.
  - Floors lowered to gap 0.15 and CMIN 0.06 (env `N16_GAP=0.15`, `N16_CMIN=0.06`; E17.GAP is set to the same
    value for the retraction hinge).
  - Tag `_n41`. Defaults are unchanged.
- **H41:** final max|c₃|/c ≥ 0.04.
  - Refuted if it falls below 0.04; then the 0.075 floor was gap-limited.
  - ≤ 0.01 would be a significance claim, handled as for N39: an e38 cross-check and an adversarial reviewer.
- **Reported:** final max|c₃|/c and its slope version, c, min gap, max|t₂|, history.
- **Frozen (pending review):** sha256 `e37_n16_pareto.py` = 933bae1807eb3d7a6fe93add38dea5e37c579e54abb54a229169d6ff0d159d5c.

### Review of N41 (one fresh reviewer): OK with amendments; adopted
- **Checks (reviewer).**
  - E17.GAP is set at module level and read at call time by smooth_residuals, which the retraction uses. No
    import-time copies exist. Defaults are unchanged.
  - Resume from n16_0_n39.json is correct; the output file is new.
  - Start check at GAP 0.15: retraction move 7e−12, U1 2e−15.
- **Amendment 1 (exact command):** `N16_GAP=0.15 N16_CMIN=0.06 N16_TAG=_n41 N16_MAXIT=120 e37 resume 0_n39 0`.
- **Amendment 2:** both floors are lowered, and c (0.109) was also near its floor. A refutation therefore reads
  "floor-limited (gap and/or c)", not "gap-limited". At the end I report the number of gaps within 1e−4 of 0.15,
  c − 0.06 and sl[−5].
- **Amendment 3:** 1-iteration smoke test (tag `_n41smoke`) for the new acceptance line. Its value is disclosed.
- **Amendment 4:** a final value in 0.01–0.04 triggers a recheck of c₃ at Cauchy r = 0.01.
- **Reviewer disclosure.** The N39 endpoint values (already recorded) and its slopes (~1e−14 ×2, 0.10934 ×4).
- **Smoke test (disclosed).** The JSON is written. After 1 iteration at floor B: max|c₃|/c 0.0695 and min gap 0.150,
  i.e. the gap immediately moves to the new floor. The registered N41 run starts from the N39 endpoint.

## N42 (verification, registered after 3 N40b runs crossed |dev| ≥ 0.10): independent check of the refuting endpoints
- **Disclosed before registration.** N40b runs 3−, 1− and 2− (floor B) reported final or path |dev| of 0.176, 0.107
  and 0.173 (e38 c₃). Before reading this as "the family does not freeze the axial c₃/c", check each endpoint
  independently.
- **Method** (`e49_n42_verify.py`, floor B). At `n8_n36_<run>_B_c_14.json` for runs 3−, 1− and 2− (j = 3, 1, 2):
  - U1 and tensor residuals: `N8.retract`;
  - min gap ≥ 0.15 and the cone slopes check;
  - the tracked cluster's + band axial c₃ from a **direct eigenphase polynomial fit** of U(kz), degree 6, |k| ≤
    0.01 and ≤ 0.005. This uses no perturbation theory.
- **P42 (per endpoint):**
  - checks pass (U1 ≤ 1e−10, t₂ ≤ 1e−10, gap ≥ 0.15 − 1e−9, cone);
  - |eigenphase c₃ − e38 c₃| ≤ 1e−4;
  - |dev_eig| ≥ 0.10.
  - Note: 1− ended at |dev| 0.107 (final), so its margin is small.
- If P42 holds for ≥ 2 endpoints, F67's "frozen" is refuted at floor B for those clusters.
- **Frozen (pending review):** sha256 `e49_n42_verify.py` = 07d36d45a829e0e70254574d5cb93fc33bbafd644329c6008df1dfda486fbcc1.

### Review of N42 (one fresh reviewer): OK with amendments; adopted
- **Reviewer test (non-test endpoint 0+_B, j = 0).** dev 0.0701. |eigenphase c₃ − e38| = 6.6e−9 (kmax 0.005) and
  2e−9 (0.01); a kmax scan gives ≤ 1.8e−7.
  - Band selection is safe; at 1− there is a ≥ 2× margin.
  - The 1e−4 tolerance corresponds to ~1.7e−3 in dev, inside 1−'s 0.0066 margin.
- **Amendments.**
  1. retract returns U1 and t₂ at the retracted point. I gate retract_move ≤ 1e−9 (a small relaxation of the
     reviewer's 1e−10: earlier endpoints showed 1e−10-level re-retraction noise). I also compute the tensor
     residual at p directly (so_residuals, ≤ 1e−9).
  2. Band identity: |c₁ − s| ≤ 1e−8 and |c₃(0.01) − c₃(0.005)| ≤ 1e−6. c₂(eig) is reported against c₂(e38).
  3. Tracked cluster: |dev_closed − N40b dev_final| ≤ 1e−10, and s equals the last path_terms c.
  4. T0, T1, T2 and dev − T0 are reported. 1− ended at c = CMIN (trust region collapsed on c<CMIN); this does not
     affect refutation.
  5. The bar reads "≥ 2 of 3". Docstring corrected.
- **Reviewer disclosure (from the n36 json).** dev_final −0.1760, −0.1066, −0.1731 (each the path maximum); c_final
  0.319, 0.060, 0.317; tracking failures 0; min gap 0.1500.
- **Frozen:** sha256 `e49_n42_verify.py` = ecbcb727374de88265fc53ff42fdfbd64aa6684b7c9fca0564cb9c8fa703ef98.

## N42 result (`n42.json`): P42 **holds at all 3 endpoints**. F67's "frozen near 1/6" is refuted at floor B.

| run (j) | dev, eigenphase fit | \|eig − e38\| c₃ | c | T0 | T1 | T2 |
|---|---|---|---|---|---|---|
| 3− (j = 3) | **−0.1760** | 4.0e−8 | 0.319 | 0.017 | 0.133 | −0.326 |
| 1− (j = 1) | **−0.1066** | 1.0e−10 | 0.060 | 0.0006 | 0.144 | −0.251 |
| 2− (j = 2) | **−0.1731** | 4.8e−10 | 0.317 | 0.017 | 0.170 | −0.360 |

- **All gates pass.**
  - Retract moves ≤ 5.8e−11; tensor residual at p ≤ 1.7e−13; min gap 0.1500 (floor B); cone check OK.
  - Band identity holds. c₂(eig) ≤ 5e−10 vs c₂(e38) ~ 1e−13.
  - Tracked cluster: dev equals N40b's dev_final.
- **Reading.**
  - Within the tensor-null family (U1 + tensor second order exact, gap ≥ 0.15, c ≥ 0.06), the axial c₃/c of three
    of the four vector cones can be moved to −0.27 to −0.34. That is |dev| up to 0.176, 4× F83's family maximum.
  - The move comes from the coin term T2 (−0.25 to −0.36), with T1 roughly unchanged.
  - The N36/N38/N40 runs show where the earlier "freeze" came from:
    - the family gradient of dev is tiny near the N8end start (0.005–0.014);
    - in the − direction the gradient grows along the path (0.04–0.09 at the N40b starts);
    - in the + directions the drift slowed (soft saturation, N40 floor A: 0+ and 1+).
  - So F67/F83's near-1/6 values describe the neighbourhood of the descent endpoints, not the family as a whole.
- **Limits.** Floor B only. At floor A, the continuations of 2− and 3− stalled (path ≤ 1.7). One start point.
  Significance: an adversarial reviewer is requested before this is quoted outside the audit.

### Adversarial review of F90 (second reviewer, significance): the claim stands, with corrections (adopted)
- **Could not break.**
  - At all 3 endpoints the U1 residuals (hinge 0 at 0.15, rest ≤ 5e−13) and the tensor so_residuals (≤ 1.7e−13,
    with both roles_full(p) and the N8end roles) hold.
  - Role counts are unchanged and irreps are preserved (j = 3 T2, j = 1 T2, j = 2 T1). The cone slopes are
    (−c, 0, +c) on z, and the 6 T slopes are 2×0 and 4×c.
  - Optimal-assignment tracking shows a maximum per-step ω jump of 0.046 (< gap), so there is no relabelling.
  - Independent recomputation (odd-part eigenphase fit in h², 3 axes): dev −0.175953, −0.173090, −0.106635,
    matching n42.json to ~1e−6.
- **Corrections adopted in F90.**
  1. Direction: only the − direction (away from flatness) passed 0.10. The + direction saturates near 0.07 (the 0+_B
     continuation is at dev ≈ 0.075 at path 3.65, rate ≈ 0.001 per unit). The nulling obstruction is untouched.
  2. "Refutes frozen" is replaced by "F83's bound and F67's 'nearly frozen' reading are local". The drift (0.176 over
     path ~14) matches F67's own 12–33-unit extrapolation.
  3. c is stated next to each value. The two largest values are at c ≈ 0.32, outside the earlier c range.
  4. "Only with the gap floor active at 0.15." At floor A, |dev| ≤ 0.07 so far.
  5. **Correction to my N42 Limits line.** The floor-A continuation of 2− did not stall at path ≤ 1.7. It reached
     dev −0.070 over path 5.6 and then slowed, with 10–11 gaps pinned. I wrote that line before the run finished.
     Only 3− (floor A) stalled at path 1.7.
  6. F90 counts clusters from 1; N42's j counts from 0.

## N43 (own idea, discriminating; follows F90): is the + saturation (toward third-order nulling) local too?
- **Motivation.** F90: the − direction moves dev freely once away from N8end, while the + direction saturated near
  0.06–0.075, starting from N8end-region points.
  - If the saturation is a local feature like the old "freeze", a + descent started from a refuting endpoint (where
    the family gradient is large) should move dev upward substantially.
- **Method.** e48 n36 with j = 3, sign +, floor B, 60 iterations.
  - Start: the N40b 3− endpoint (`n8_n36_3-_B_c_14_r.json`, retracted once: move 1.3e−12, next move 1.6e−14).
  - Start dev = −0.176. Target +0.2. Env N36_START, N36_SUFFIX=_x, N36_FLOOR=B, N36_MAXIT=60.
  - Output `n36_3+_B_x.json`. Same classes as before.
- **H43 (saturation is global):** the final dev stays ≤ −0.076, i.e. the upward change Δdev ≤ +0.10 from −0.176.
  - Refuted if Δdev > +0.10.
  - Reported: Δdev; the late rate; whether dev crosses 0 and +0.07 (the N40 + plateau); c trajectory; T0, T1, T2.
  - Note: moving back toward −1/6 retraces part of the path; Δdev > 0.10 alone does not mean nulling is reachable.
    **Reaching dev ≥ +0.10 would be the significant outcome** (|c₃/c| ≤ 0.067, below the N40 plateau).
- **Limits.** One start, one cluster, floor B.

## N40 result (floor A continuations, `n36_<run>_c.json`): H40 **not met** (0 of 4 reached |dev| ≥ 0.10)

| run | class | dev start → final | c final | path | late rate: N36 → N40 |
|---|---|---|---|---|---|
| 0+ | budget-limited | 0.0575 → 0.0614 | 0.333 | 3.96 | 0.0050 → **0.0001** |
| 1+ | budget-limited | 0.0614 → 0.0643 | 0.324 | 1.63 | 0.0029 → **0.0013** |
| 2− | budget-limited | −0.0451 → −0.0704 | 0.282 | 5.60 | −0.0067 → −0.0086 |
| 3− | budget-limited | −0.0493 → −0.0577 | 0.315 | 1.70 | −0.0049 → **−0.0006** |

- dev − T0 at the end: 0.043, 0.047, −0.084, −0.074. The min gap is at the 0.25 floor in all four.
- **Slowdown criterion** (late rate < ½ of N36's): met for 0+, 1+ and 3−; not for 2−, which is still moving at
  −0.0086 per unit.
- **Reading.** At floor A the drift saturates in 3 of 4 runs, with the gap pinned at 0.25. 2− still moves slowly.
  Combined with N40b (floor B, 3 of 5 runs pass 0.10): at the larger gap floor the axial value stays within ~0.07 of
  −1/6 over the explored region. The gap floor, not the family alone, sets the confinement.

### Review of N43 (one fresh reviewer): OK with amendments; adopted
1. e48's `class` would be trivially 'refuted' because |dev₀| = 0.176. `class` and `H36_*` are ignored for N43;
   classification is by hand from the signed dev_path, dev_final, status and last_rejects.
2. **Primary test replaced (H43 as written does not discriminate):** going back toward 0 retraces the 3− path.
   - Primary: **max signed dev_path ≥ +0.10 means non-local, i.e. the + saturation is not global.**
   - Secondary: crossing +0.076 (beyond the 0+_B plateau).
   - Δdev is reported only.
3. **Budget:** maxit 120. A budget-limited run that ends below +0.10 is inconclusive. Reported: the rate in the band
   0 to +0.07 vs N38/N40's + rate (~0.006 per unit), and dev − T0.
4. **Naming.** The empty `n36_3+_B_x.log` was created by my monitor's `touch`; no N43 process ran. The launch is
   guarded on the json.
- **Reviewer disclosure.** Start check: re-retraction 1.6e−14, u1 2.6e−15, t₂ 8.4e−16, dev −0.17595, c 0.3194,
  4 gaps pinned at 0.15.

## N44 (own idea; dose-response of the gap floor): intermediate floor gap 0.20
- **Question.** N40 vs N40b suggest that the gap floor sets the confinement. For cluster j = 3, − direction, from
  N8end: floor A (0.25) reached |dev| 0.058 in 100 iterations; floor B (0.15) reached 0.176.
- **Method.** e48 n36 j = 3, sign −, from N8end, floor C (gap 0.20, CMIN 0.06), maxit 100 (one run, same total
  budget as N36 + N40). Env N36_FLOOR=C, N36_MAXIT=100. Output `n36_3-_C.json`.
- **H44 (graded):** max |dev| ≥ 0.10.
  - Also reported: the final |dev| relative to A (0.058) and B (0.176); the gap at the floor; c; late rate; T0, T1,
    T2.
  - Classes as in N36; the start |dev| ≈ 0, so the class logic is valid here.
- **Code change.** Floor 'C' was added to e48; output names use `_<FL>`. B and A names are unchanged (`_B`, none),
  and default behaviour is unchanged. The running N40b chain loads this file for its last run (1+, floor B,
  identical behaviour).
- **Frozen (pending review):** sha256 `e48_n36_37.py` = 82dd2546eb60ae0404d5ed9e6c5df643a1dfdb359e5e9d5c10ee46d5c30f139f.

### Review of N44 (one fresh reviewer): OK with amendments; adopted
- **Checks (reviewer).** Naming is unchanged for A and B (the N40b 1+ run writes `n36_1+_B_c.json` as before).
  N8end is feasible at floor C. CMIN enters only the accept test, and the 3− runs never had c < 0.113, so CMIN 0.06
  is not a confound so far.
1. **Primary comparison at iteration 40** (deterministic and restart-free, so it repeats N36/N38's first 40
   iterations): dev@40 vs A −0.0493 and B −0.0997. Also dev@20 vs A −0.0199 and B −0.0423. The 100-iteration totals
   are confounded by A/B's restart; dev vs path length is reported.
2. Any accepted point with c < 0.10 makes the A vs C comparison CMIN-confounded. min c along the path is reported.
3. **Grading** (descriptive only, one start): f = (|dev_C| − |dev_A|)/(|dev_B| − |dev_A|) at iteration 40 and at
   the end. f < 0.25 reads A-like, f > 0.75 B-like, otherwise graded. Also reported: n_pinned, the pinned gap pairs
   at 0.20, and the late-rate criterion.
4. `assert FL in ('A','B','C')`; GAP and CMIN are written into the summary.
- **Frozen:** sha256 `e48_n36_37.py` = d035c6b22d8d257227e71ef26745147bae1f3fa1d74841429fd7d9b5fd28ea30.

## N44 result (`n36_3-_C.json`, gap floor 0.20, j = 3, −): H44 **met** (max |dev| 0.111); graded, intermediate
- **Primary (iteration 40, restart-free):** dev@40 = −0.0671 (A −0.0493, B −0.0997), f = **0.35**. dev@20 = −0.0278
  (A −0.0199, B −0.0423), f = 0.35.
- **Over 100 iterations:**
  - final dev −0.1107; path 14.5; budget-limited (maxit);
  - f vs the A/B totals (0.058 / 0.176) = 0.45 (confounded by A/B's restarts).
- **Other quantities.**
  - min c along the path 0.113, so there is no CMIN confound.
  - Final c 0.297; T0 0.015, T1 0.132, T2 −0.258.
  - min gap at the 0.20 floor, with 5 walls ((9,10)…(13,14)); n_pinned 10 at the end.
  - Rate per unit path: −0.0055 mid, −0.0050 late (no saturation within budget).
- **Reading (descriptive, one start).** The drift rate grows as the gap floor is lowered: f ≈ 0.35 at gap 0.20,
  between A (0.25) and B (0.15). The confinement of the axial value near −1/6 seen earlier is set largely by the
  gap floor, which pins an increasing number of cluster gaps as dev moves.

## N45 (replication of N44 on a second cluster): gap floor 0.20 for j = 2, −
- **Method.** Same frozen e48 (sha d035c6b2…), floor C, j = 2, sign −, from N8end, maxit 100. Output
  `n36_2-_C.json`.
- **Primary:** f@40 = (|dev_C@40| − 0.0451)/(0.0894 − 0.0451), with A and B dev@40 from N36 and N38. Also f@20
  (A −0.0156, B −0.0361).
- **H45 (graded replication):** 0.15 ≤ f@40 ≤ 0.85, i.e. strictly between the A-like and B-like regimes. Outside
  that range the N44 grading does not replicate.
- min c reported (CMIN confound if < 0.10). Descriptive only.

### Review of N45 (one fresh reviewer): OK with amendments; adopted
- **Checks (reviewer).**
  - The reference values are correct: dev_path[i] is iteration i, all of the first 40 iterations were accepted, and
    there were no tracking failures.
  - The frozen sha is current.
  - The starts match: dev₀ 0.00076, min c 0.113.
1. **H45 aligned to N44's cutoffs: 0.25 ≤ f@40 ≤ 0.75.** |f@40 − 0.35| is reported as the replication distance.
2. Also reported: f@20, dev vs path length (N44 at iteration 40: C 6.53, A 6.67, B 6.68 path units), n_pinned and
   the walls.
3. The commit message's "cluster 3" counts from 1 (F90 convention); N45 is j = 2.

## N41 result (`n16_0_n41.json`): H41 **met**. With U1 alone and lower floors, max|c₃|/c stalls at 0.064.
- maxit 120; all iterations accepted.
- max|c₃|/c: 0.0695 (it 0) → 0.0646 (it 19) → 0.0640 (it 59) → **0.0636** (final). Bar ≥ 0.04.
  max|c₃|/(measured slope) agrees to 2e−15.
- **At the end (amendment 2):**
  - 7 gaps within 1e−4 of the 0.15 floor;
  - c − 0.06 = 0.025 (c 0.085, not at the CMIN floor);
  - sl[−5] = 3e−15. max|t₂| 0.068.
- **Reading.**
  - Lowering the gap floor from 0.25 to 0.15 moves the U1-only plateau from 0.0755 to 0.0636, with gaps pinned at
    the new floor.
  - The third order stays far from zero (≥ 6× the 0.01 level). The plateau is floor-sensitive, but only weakly.

## N46 (own idea, discriminating): is the U1-only plateau an artefact of the ℓ₂ objective?
- N39/N41 minimise ‖c₃/c‖₂ over the 12 cone components. The max can stay flat while the norm falls (N39: the norm
  fell and the max held at 0.0755).
- **Method.**
  - Command: e37 `resume 0_n41 0` with `N16_P=8`, `N16_GAP=0.15`, `N16_CMIN=0.06`, `N16_TAG=_n46`,
    `N16_MAXIT=120`.
  - Minimises Σ|c₃/c|⁸, an ℓ₈ surrogate of the max, as least squares on sign(r)|r|⁴.
  - U1 exact. Floors as N41. Start: the N41 endpoint (max 0.0636).
  - Code: `N16_P` env (default 2, unchanged). final/hist report the true max|c₃|/c.
- **H46:** final max|c₃|/c ≥ 0.05.
  - Refuted if < 0.05; the plateau then reflects the objective, not the coin space.
  - ≤ 0.01 would be a significance claim (e38 cross-check plus an adversarial reviewer).
- **Reported:** the history of the max, the gaps at the floor, c, max|t₂|, and the number of components within 5% of
  the max (equalisation).
- **Frozen (pending review):** sha256 `e37_n16_pareto.py` = 56a949c7652ebde36d0929e294ac471cac0ccfd48c023854b644f175a8e9dc91.

### Review of N46 (one fresh reviewer): OK with amendments; adopted
- **Checks (reviewer).**
  - Defaults are identical to N39/N41.
  - The FD Jacobian of the surrogate agrees with the chain rule 4|r|³J to 5.7e−8.
  - At the N41 endpoint, the 1e−6 SVD cutoff drops 2 of 24 directions, both noise. No conditioning issue.
1. c3_res returns **24 entries in equal pairs** (12 distinct), so max ≤ ℓ₈ ≤ 24^{1/8}·max ≈ 1.49·max. At the start,
   ℓ₈/max = 0.0773/0.0636 = 1.215.
2. The equalisation count (out of 24) and the gaps at the floor are computed post hoc from the final p. Baseline at
   the N41 endpoint: 4 entries within 5% of the max; 7 gaps at 0.15.
3. Comparator: N41's own ℓ₂ trend over its last 60 iterations was 0.0640 → 0.0636. H46 needs a 21% drop, which is
   non-trivial.
4. A 1-iteration smoke test runs first. The reviewer's own smoke attempt timed out (115 s) without producing a value
   or a file; no process remains.
- **N46 smoke (disclosed).** The JSON is written. After 1 ℓ₈ iteration from the N41 endpoint: max|c₃|/c 0.0630 (from
  0.0636). The registered run starts from the N41 endpoint.

## N45 result (`n36_2-_C.json`, gap floor 0.20, j = 2, −): H45 **met** (f@40 = 0.32); N44's grading replicates
- **Primary (iteration 40, restart-free):** dev@40 = −0.0594 (A −0.0451, B −0.0894), f@40 = **0.32**, inside
  [0.25, 0.75]. Replication distance |f@40 − 0.35| = 0.03. dev@20 = −0.0251 (A −0.0156, B −0.0361), f@20 = 0.46.
- **Over 100 iterations:**
  - final dev −0.1071 (class refuted, |dev| ≥ 0.10 first reached near iteration 65); path 14.06; budget-limited
    (maxit), no tracking failures, no rejects at the end;
  - path length at iteration 40: 6.87 (N44: 6.53).
- **Other quantities.**
  - min c along the path 0.113 (the start), so there is no CMIN confound. Final c 0.293.
  - Terms start → end: T0 0.002 → 0.014, T1 0.164 → 0.176, T2 −0.165 → −0.297. The drift is carried by T2.
  - min gap exactly at the 0.20 floor; at the end n_pinned 10, 2 walls ((11,12), (13,14)).
  - Rate per unit path: −0.0071 (iterations 40–70), −0.0050 (70–99); N44 −0.0055 / −0.0050. No saturation
    within budget.
- **Reading (descriptive, two starts).** Both − clusters at gap 0.20 sit about a third of the way from A-like to
  B-like at iteration 40 (f 0.35 and 0.32). The dose-response of the − drift on the gap floor replicates.
- **Correction (N45 result above):** |dev| ≥ 0.10 is first reached at iteration 71, not "near iteration 65".

## N47 (own idea, discriminating): is the + saturation set by the gap floor too?
- **Motivation.** The − drift follows the gap floor (N44, N45). The + direction for j = 0 saturates at 0.0614
  (floor A, 100 iterations) and 0.0749 (floor B), +0.0135 for a 0.10 drop in the gap floor. c₃ = 0 on the axis
  needs dev = +1/6. If the + level is gap-set in the same way, a lower floor should move it well past the trend.
- **Method.**
  - Same e48 with a new floor 'D' = (gap 0.10, CMIN 0.06); A, B and C are unchanged.
  - Command: `N36_FLOOR=D N36_MAXIT=100 e48 n36 0 +` from N8end. Output `n36_0+_D.json`.
- **Prediction from the A → B trend (linear in the gap):** about 0.082 at gap 0.10.
- **H47 (+ saturation weakly floor-sensitive):** max dev < 0.085 over 100 iterations.
  - Refuted if max dev ≥ 0.10: the + side then responds like the − side.
  - Between 0.085 and 0.10: graded, reported as such.
- **Reported:** dev@20/@40 vs A (0.0367 / 0.0575) and B (0.0458 / 0.0701); late rate per unit path; T0/T1/T2
  start → end; walls and n_pinned; min gap; min c; tracking failures.
- **Caveat.** One cluster and one start; gap 0.10 may stress cluster tracking (TOL 0.12), which is reported.

## N48 (own idea, zero compute): which term carries the drift?
- From the stored path_terms of every run that has them (C runs and continuations), report Δdev and ΔT0, ΔT1,
  ΔT2 start → end.
- **H48:** in every − run with |dev_final| ≥ 0.10, ΔT2 is more than 100% of Δdev (T1 and T0 move against it).
  Refuted by any such run where |ΔT2| < |Δdev|. For + runs, the carrying term is reported, descriptive only.
- **Disclosure.** N45 already shows ΔT2 −0.132 vs Δdev −0.108 (seen before this registration).
- **Code change.** e48 floor 'D' added (4 lines). The running N40b 1+ and N43 loaded the earlier file and are not
  affected.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = 48face8cdef03c312db7a75d216c8f86703463095b833eda72d60fb9798d4844.

### Review of N47/N48 (one fresh reviewer): OK with amendments; adopted
- **Checks (reviewer).** sha matches 48face8c…. The diff only adds floor D, so A/B/C behaviour and names are
  unchanged. A_c 0.0614, B_c 0.0749 and the 0.082 trend are correct.
1. **Index convention.** dev_path[0] is the state after iteration 1, so "@k" = dev_path[k−1], as in N44 and the A/B
   references. N47 references corrected: A dev@20 0.0354, @40 0.0575; B dev@20 0.0443, @40 0.0701.
2. **N45 erratum (verified).** The N45 result used dev_path[20]/[40] for C against [19]/[39] for A and B. Corrected:
   dev@40 = −0.0584, **f@40 = 0.30** (not 0.32); dev@20 = −0.0227, f@20 = 0.35 (not 0.46). H45 is still met.
   Replication distance 0.05.
3. **H47 primary made restart-free:** dev@40 (dev_path[39]).
   - Linear A → B trend at gap 0.10: 0.0764.
   - A "−-like" response (the − side moved about 3.5× more from A to B at iteration 40): about 0.095.
   - **H47 met (weakly floor-sensitive) if dev@40 < 0.086** (the midpoint); a −-like response otherwise.
   - Secondary: max dev over 100 iterations against 0.10, plus dev vs path length (100 restart-free iterations are
     not comparable to A/B's 40 + 60 with a restart).
4. **Gap 0.10 is below TOL 0.12,** so a swap between adjacent same-irrep clusters could pass tracking. The frozen code
   does not log the per-step Δω. Adopted as: post hoc, any |Δdev| step > 0.05 is flagged as a possible swap, and the
   closest same-irrep distance at the endpoint is computed. gap_rank_trunc and walls read E17.GAP dynamically.
5. **N48 is now descriptive only** (amendment 6: the N42 and N44 term tables were already published, so H48 is
   close to post hoc). Δ is over the stored segment, path_terms[0] → [−1]; path_terms[0] is after iteration 1.
   - Runs: the C runs (3−, 2−) and the continuations 0+_c, 1+_c, 2−_c, 3−_c, 0+_B_c, 1−_B_c, 2−_B_c, 3−_B_c.
   - Added when finished: 1+_B_c, 3+_B_x (N43), 0+_D (N47).
   - The "> 100%" criterion constrains only ΔT0 + ΔT1, not each term separately.

## N48 result (descriptive; Δ over the stored segment path_terms[0] → [−1]): T2 carries the − drift; the + side has no T2 lever
| run | Δdev | ΔT0 | ΔT1 | ΔT2 | ΔT2/Δdev |
|---|---|---|---|---|---|
| 3−_C | −0.1107 | +0.0125 | −0.0016 | −0.1216 | 1.10 |
| 2−_C | −0.1079 | +0.0121 | +0.0120 | −0.1320 | 1.22 |
| 2−_c | −0.0252 | −0.0012 | +0.0023 | −0.0263 | 1.04 |
| 3−_c | −0.0083 | +0.0013 | −0.0025 | −0.0072 | 0.86 |
| 1−_B_c | −0.0173 | −0.0002 | +0.0053 | −0.0223 | 1.29 |
| 2−_B_c | −0.0836 | +0.0017 | −0.0033 | −0.0821 | 0.98 |
| 3−_B_c | −0.0762 | +0.0024 | +0.0013 | −0.0799 | 1.05 |
| 0+_c | +0.0039 | +0.0037 | −0.0011 | +0.0013 | 0.34 |
| 1+_c | +0.0029 | +0.0017 | −0.0003 | +0.0015 | 0.50 |
| 0+_B_c | +0.0048 | +0.0052 | +0.0067 | −0.0070 | −1.46 |
- **− runs.** ΔT2 carries 86–129% of Δdev; it exceeds 100% in 5 of 7 runs (the not-registered H48 form would be
  refuted by 3−_c and 2−_B_c). T1 moves by ≤ 0.012.
- **+ runs.** The small late + gains come mostly from T0 = c²/6 (c rising toward 0.33), not from T2. In 0+_B_c, T2
  moves against the + direction. The + saturation is therefore a ceiling on raising T2 (making the coin term less
  negative), with only the c²/6 term left to move.
- 1+_B_c, N43 and N47 are added when they finish.

## N40b result (all 5 floor-B continuations): H40b **met** (3 of 5 reach |dev| ≥ 0.10); the + side soft-saturates
| run | class | max \|dev\| | late rate / unit path (last third) | N38 late rate | ratio | path |
|---|---|---|---|---|---|---|
| 0+ | budget-limited | 0.0749 | +0.0003 | +0.006 | 0.05 | 4.60 |
| 1+ | budget-limited | 0.0707 | +0.0002 | +0.0026 | 0.08 | 5.03 |
| 1− | refuted (then CMIN, 21 it) | 0.1066 | −0.041 | −0.025 | 1.66 | 0.75 |
| 2− | refuted | 0.1731 | −0.0019 | −0.009 | 0.21 | 7.29 |
| 3− | refuted | 0.1760 | −0.0073 | −0.0070 | 1.05 | 7.40 |
- **Slowdown criterion (late rate < half of N38's = soft saturation):** met by 0+, 1+ and 2−; not met by 3− and 1−.
- **Reading.**
  - Both + runs soft-saturate at 0.07–0.075 with c rising to 0.32–0.33. For 1+, ΔT0 +0.0053, ΔT1 −0.0021,
    ΔT2 +0.0037 over the segment; as in N48, the + gain is mostly c²/6.
  - The − side crosses 0.10 on 3 clusters. 2− slows only after −0.17, about 0.34 of the way from −1/6 to 0 for
    c₃/c, i.e. well past F67's "frozen near −1/6" range.
  - Budget-limited + runs stay formally inconclusive; the soft saturation is the registered descriptive reading.
- **N48 table addition:** 1+_B_c Δdev +0.0070, ΔT0 +0.0053, ΔT1 −0.0021, ΔT2 +0.0037 (ΔT2/Δdev 0.53).
- **Correction (N40b reading above).** dev −0.17 means c₃/c ≈ −1/6 − 0.17 ≈ −0.34, i.e. the axial third order is
  about twice its frozen value. The − direction moves c₃ away from zero, not toward it. Nulling (c₃ = 0) needs
  dev = +1/6, which is the + side that soft-saturates near 0.07.

## N49 (own idea): shape of the − dose-response at a fourth gap floor
- **Data so far (j = 3, −, dev@40 = dev_path[39], restart-free from N8end):** gap 0.25 → −0.0493, 0.20 → −0.0671,
  0.15 → −0.0997. The successive increments grow (0.0178, then 0.0326).
- **Method.** Frozen e48 (sha 48face8c…), floor D (gap 0.10, CMIN 0.06), j = 3, −, from N8end, maxit 60. Output
  `n36_3-_D.json`.
- **Predictions for |dev@40| at gap 0.10:** a quadratic in the gap gives 0.147; a line in 1/g gives about 0.16.
- **H49 (accelerating response):** 0.12 ≤ |dev@40| ≤ 0.20.
  - < 0.12: the response saturates below gap 0.15.
  - > 0.20: it runs away faster than either fit.
- **Reported:** dev@20, the per-step |Δdev| > 0.05 flag and the endpoint closest same-irrep distance (as N47
  amendment 4), min c, walls, terms, and tracking failures.
- **Limits.** One cluster, one start, deterministic. The comparison is at a fixed iteration count, not a fixed
  path length; path at iteration 40 is reported.

### Review of N49 (one fresh reviewer; blind to N47's output): OK with amendments; adopted
- **Checks (reviewer).** The references and the sha (48face8c…) match. Fits: quadratic 0.1471, 1/g line 0.1627,
  power law 0.174, exponential 0.140. At j = 3 the nearest dim-3 cluster is ≥ 0.83 rad away; the nearest cluster is
  dim-1, at 0.27 rad (start) and 0.18 (B endpoint). B's run had max step 0.0054, min c 0.113, no tracking failures.
1. **Lower bar raised to 0.132.** A constant increment (the line through B and C) gives 0.1323. H49 (accelerating)
   is met iff |dev@40| ≥ 0.132; 0.12–0.132 would be a decelerating response.
2. **Upper edge non-informative.** TARGET = 0.2, and 40 steps at B's largest step give at most about 0.216. Values
   above 0.20 are reported, not used as a test.
3. **Fit choice descriptive:** report which prediction is closer (midpoint 0.155). For j = 2 the same fits give 0.138
   and 0.145, so the spread between clusters is about the size of the gap between models.
4. **Path confound:** path@40 was 6.67 / 6.68 / 6.53 (A/B/C). Report dev at path 6.67 (interpolated) and flag if
   path@40 differs by more than 3%.
5. **n_pinned trajectory reported.** If the 0.10 floor never binds, dev@40 measures the unconstrained rate, not a
   dose point.

## N49 result (`n36_3-_D.json`, gap floor 0.10, j = 3, −): H49 **met** (|dev@40| 0.156 ≥ 0.132); the response accelerates
- **Primary:** dev@40 = **−0.1555**. dev@20 = −0.0564. Path@40 6.674 (A/B/C 6.67/6.68/6.53, within 3%, no flag).
  dev at path 6.67 = −0.1555.
- **Dose-response at iteration 40 (j = 3):** gap 0.25 → 0.049, 0.20 → 0.067, 0.15 → 0.100, 0.10 → **0.156**.
  Increments 0.018, 0.033, 0.056. The value sits at the midpoint of the two fits (quadratic 0.147, 1/g line 0.163);
  neither fit is preferred.
- **The run.** It reached the solver target (dev = −0.20) at iteration 54, status "bar met", path 9.03, with no
  tracking failures. Largest |Δdev| step 0.031 (< 0.05; no swap flag).
  - At the endpoint, the tracked cluster (ω 2.186) is 0.32 rad from the nearest T cluster (0.83 at the start).
- **Floor binding (amendment 5).** n_pinned (active linearised gap constraints) is 0 until about iteration 15, then
  3–8 to the end. The retracted min gap stays at 0.1012–0.102, with no walls at the endpoint. The floor binds in the
  step, so dev@40 is a dose point, not an unconstrained rate.
- **Other quantities.** Min c 0.113 (the start; no CMIN confound). Terms start → end: T0 0.002 → 0.017,
  T1 0.134 → 0.134, T2 −0.136 → −0.351. T2 carries all of the drift (consistent with N48).
- **Reading (one cluster, one start).** At gap 0.10, c₃/c on the axis reaches −0.37, more than twice the "frozen"
  −1/6. The − side's departure from −1/6 grows faster than linearly as the gap floor falls. On the − side, F67's
  freeze is a gap-floor effect.

## N50 (own idea; registered before N47's output was read): + side at gap 0.10 on a second cluster (j = 1)
- **Method.** Frozen e48 (48face8c…), floor D, j = 1, +, from N8end, maxit 100. Output `n36_1+_D.json`.
- **References (dev@40 = dev_path[39]):** A 0.0614, B 0.0638. The A → B step at iteration 40 is small (0.0024),
  so dev@40 does not discriminate here. Over A/B plus continuations the + level saturated at 0.064 (A) and 0.071 (B).
- **H50 (+ ceiling persists at gap 0.10):** max dev over the 100 iterations < 0.085. Refuted if ≥ 0.10; graded in
  between.
- **Reported:** dev@20/@40, late rate, terms (which term carries the gain), n_pinned, min gap, min c, and the
  tracking checks of N47 amendment 4.

### Review of N50 (one fresh reviewer; blind to N47's output): OK with amendments; adopted
- **Checks (reviewer).** References confirmed (A 0.0614, B 0.0638 at dev_path[39]; ceilings 0.0643 and 0.0707).
  sha matches. The nearest other T2 cluster is ≥ 2.5 rad away; the largest + step is 0.0005; CMIN cannot bind
  because c rises.
1. **Smooth predictions stated.** At gap 0.10 the + ceiling is expected at 0.074 (linear in the gap), 0.079 (linear
   in 1/g) or 0.078 (accelerating like N49). All are below 0.085, so "H50 met" does not mean no floor effect.
   - Descriptive ratio reported: (max_D − 0.0707)/0.0064, where 0.0064 is the A → B rise of the ceiling.
2. **Matched path.** The A/B ceilings came from 100 iterations with a restart (path: A 8.31, B 11.70). Also reported:
   dev at path 11.70, dev@100, and dev@40 vs 0.0638.
3. **Possible c ceiling.** In 1+_B_c, c goes 0.3316 → 0.3328 → 0.3332, apparently approaching 1/3. Max c and the
   walls/reject keys are reported. If c ≥ 0.333 and dev < 0.085, the ceiling is attributed to c, not to the gap.

## N46 result (`n16_0_n46.json`, ℓ₈ surrogate, U1 only, floor B): H46 **met** (final max|c₃|/c 0.0613 ≥ 0.05)
- maxit 120, all iterations accepted. max|c₃|/c: 0.0636 (N41 endpoint) → 0.0630 (it 0) → **0.0613** from about
  iteration 10 to the end. The drop is 3.6%, against the 21% needed to refute.
- max|c₃|/(measured slope) agrees to 3e−12.
- **At the end (computed post hoc from the final p):** 4 of 24 entries within 5% of the max (baseline 4, so no
  equalisation); 8 gaps at the 0.15 floor (baseline 7); c 0.0899; max|t₂| 0.061.
- **Reading.** Targeting the max directly does not lower the U1-only plateau, which sits at the gap floor (one more
  gap pinned). The plateau reflects the coin space under the floors, not the ℓ₂ objective (one start, local).

## N51 (own idea): dose-response of the U1-only cone plateau at gap 0.10
- **Data so far:** max|c₃|/c plateau 0.0755 at gap 0.25 (N39), 0.0636 → 0.0613 at gap 0.15 (N41, N46).
- **Method.** e37 `resume 0_n46 0` with `N16_P=8`, `N16_GAP=0.10`, `N16_CMIN=0.06`, `N16_TAG=_n51`,
  `N16_MAXIT=120`. U1 exact; start from the N46 endpoint. Output `n16_0_n51.json`. e37 is unchanged (sha 56a949c7…).
- **Predictions at gap 0.10:** linear in the gap 0.054; linear in 1/g 0.044. A linear-in-gap extrapolation to gap 0
  gives about 0.040, so cone flatness is not expected even at zero gap unless the response accelerates.
- **H51 (no faster than linear in the gap):** final max|c₃|/c ≥ 0.050. Below 0.050 means faster than linear in the
  gap. ≤ 0.01 would be a significance claim (e38 cross-check plus an adversarial reviewer).
- **Reported:** max history, gaps at the 0.10 floor, the equalisation count, c, max|t₂|.

### Review of N51 (one fresh reviewer): OK with amendments; adopted
- **Checks (reviewer).** The e37 sha matches. The env gives GFL 0.10, CFL 0.06, PN 8 and E17.GAP 0.10 (the
  retraction hinge). `resume 0_n46 0` writes the new file `n16_0_n51.json`; nothing is overwritten. At the start
  the hinge is inactive at 0.10; retraction move 7e−11, U1 7e−15, c 0.0899.
1. **Grey band.** 0.050–0.054 is reported as "grey: faster than linear in the gap, slower than 1/g". H51 is met
   (linear or slower) only if the final value is ≥ 0.054. < 0.050 reads as at least 1/g-fast.
2. **Both prediction variants** are reported. Using N41's ℓ₂ 0.0636 instead of 0.0613: 0.058 (linear in gap),
   0.049 (1/g), 0.046 at gap 0.
3. **CMIN.** If the final c is within 1e−3 of 0.06, the result is read as c-limited. c − 0.06 is reported.
4. **A "clusters" or FD-failure ending** is read as inconclusive (structural stop); the last accepted value is
   reported.
- **Bar change disclosed:** the H51 bar moves from ≥ 0.050 to ≥ 0.054 before any run.

## N50 result (`n36_1+_D.json`, gap 0.10, j = 1, +): H50 formally **met** (max 0.0778 < 0.085), but ended at the CMIN floor still rising
- **Primary:** max dev 0.0778 (start 0.0389). dev@20 0.0579, dev@40 0.0682 (B 0.0638). Ratio
  (max − 0.0707)/0.0064 = 1.11, within the smooth predictions (0.074–0.079).
- **End.** Trust region collapsed at iteration 79 with rejects {c < CMIN: 2}, class floor-limited. Path 8.71, so the
  comparison at path 11.70 is not available. No tracking failures; largest |Δdev| step 0.0025.
- **c went down, not up.** c rose 0.113 → 0.171, then fell to the 0.06 floor from about iteration 50. The 1/3
  c-ceiling of amendment 3 does not apply here. The late rate (iterations 52–78) is +0.0072 per unit path, so dev
  was still rising when CMIN stopped it.
- **Terms.** Segment Δ: T0 −0.0015, T1 +0.030, T2 +0.011. Unlike the A/B + continuations (N48), the gain comes from
  T1 and T2, not c²/6. n_pinned 3–7 from iteration 16; min gap at the 0.10 floor.
- **Reading.** At gap 0.10 the j = 1 + run found a different route (falling c), and the CMIN floor, not a dev
  ceiling, ended it. So N50 does not show that the + ceiling persists; it shows CMIN now binds first. H50's "met" is
  formal only, and the + side at gap 0.10 is inconclusive for j = 1.

## N52 (own idea): replicate N49's accelerating − dose-response on cluster j = 2
- **Data (j = 2, −, dev@40 = dev_path[39]):** gap 0.25 → −0.0451, 0.20 → −0.0584, 0.15 → −0.0894.
- **Method.** Frozen e48 (48face8c…), floor D, j = 2, −, from N8end, maxit 60. Output `n36_2-_D.json`.
- **Predictions for |dev@40| at gap 0.10:** quadratic 0.138, 1/g line 0.145. A constant increment (the line
  through C and B) gives 0.120.
- **H52 (accelerating, as N49):** |dev@40| ≥ 0.120. Below that, the acceleration does not replicate.
- **Reported (as in N49):** dev@20, path@40 (flag if > 3% from 6.67), dev at path 6.67, n_pinned trajectory, the
  largest step (swap flag at 0.05), the endpoint cluster separation, min c, and terms.

## N47 result (`n36_0+_D.json`, gap 0.10, j = 0, +): H47 **met** (dev@40 0.073 < 0.086); the + side is weakly floor-sensitive
- **Primary (restart-free):** dev@40 = **0.0729** (A 0.0575, B 0.0701; linear-trend prediction 0.0764, −-like
  0.095). dev@20 0.0467 (A 0.0354, B 0.0443). Path@40 6.66.
- **Secondary:** max dev over 100 iterations **0.0790** (< 0.10). Budget-limited (maxit), path 14.10, no tracking
  failures, largest step 0.0024 (no swap flag). At the end: 1 wall ((11,12)) at the 0.10 floor; n_pinned 5–7 late.
- **Saturation.** Rate per unit path: +0.0017 (iterations 33–66), +0.0006 (66–99). dev by tens: 0.018, 0.026,
  0.049, 0.064, 0.073, 0.076, 0.077, 0.078, 0.078, 0.079.
- **c ceiling.** c rises 0.113 → **0.3332** and flattens just below 1/3, as in the A/B + continuations (0.333,
  0.319). Final terms: T0 0.019, T1 0.152, T2 −0.092.
- **N48 addition (from N8end):** Δdev +0.061 = ΔT0 +0.016, ΔT1 +0.007, ΔT2 +0.038.
- **Reading (one cluster, one start).** Lowering the gap floor from 0.15 to 0.10 raises the j = 0 + level only
  from 0.075 to 0.079, against 0.100 → 0.156 on the − side. The + side stalls where c approaches 1/3, with dev near
  0.08, about half of the +1/6 needed for c₃ = 0 on the axis. The obstruction to axial nulling is therefore not the
  gap floor. Whether c ≤ 1/3 is a structural bound of the family is open (candidate for an analytic check).

## N53 (own idea; analytic lemma plus numeric check): the family's cone speed obeys c ≤ 1/3
- **Claim.** In every family member, the universal cone sets each Weyl cluster's axial speed to c (e17
  `smooth_residuals`, kind 'weyl': tr(h₀²)/2 = c²). For a Weyl cluster state b on a cube axis, s = ⟨b|D|b⟩ and
  m = ⟨b|D²|b⟩ = 1/3 exactly (N37). Because D³ = D, D's eigenvalues lie in {−1, 0, 1}, so |D| = D² and
  |s| ≤ ⟨b|D²|b⟩ = 1/3. Hence **c ≤ 1/3**, with equality only if b has no weight on D = −1 (sign as chosen).
- **Consequence.** T0 = c²/6 ≤ 1/54 ≈ 0.0185. The + gains of the A/B continuations (N48) came mostly from T0, and
  N47 ended at c 0.3332 with T0 0.0185. If the lemma holds, the + stall near c = 1/3 is this bound, not the gap floor.
- **Numeric check (pass/fail).**
  - (a) Over every stored endpoint `n8*_14.json` in runs/E26_tnodes: c ≤ 1/3 + 1e−9.
  - (b) At N8end and the N47 endpoint: for each Weyl cluster on the z axis, |s − c| ≤ 1e−8 and |m − 1/3| ≤ 1e−10.
  - (c) At the N47 endpoint: the weight of b on D = −1 is ≤ (1/3 − c)/2 + 1e−8. This follows from
    1/3 − s = 2⟨b|P₋|b⟩, with P₋ the projector on D = −1.
- Any failure of (a)–(c) refutes the lemma as stated.

### Review of N52 (one fresh reviewer): OK with amendments; adopted
- **Checks (reviewer).** sha matches; references per the N45 erratum (−0.0584). Predictions recompute (0.1382,
  0.1447, 0.1205). Swap risk is low: the nearest other dim-3 cluster is ≥ 0.52 rad away.
1. **Early target.** If the target is reached before iteration 40, H52 counts as met, and this is stated.
2. **Exponential fit** gives 0.122, so 0.120–0.13 is reported as weak acceleration. The increment ratio is reported
   against j = 3's 1.72 (which predicts 0.143 for j = 2).
3. **dev@20 references:** A −0.0156, C −0.0227, B −0.0361.
4. **Nearest neighbour.** j = 2's nearest neighbour is the spinor doublet (0.313 rad at the start, 0.200 at the C
   endpoint, the wall). The frozen code stores no intermediate p, so this is adopted as: the separation at the
   endpoint, plus the min_gap trajectory from path_terms at iterations 20 and 40. The run is flagged wall-limited if
   the separation sits at 0.10.

## N54 (own idea; supports N51's dose comparison): an ℓ₈ point at gap 0.25
- **Why.** The N51 review noted that the dose points mix objectives (gap 0.25 ℓ₂ in N39; gap 0.15 ℓ₈ in N46). This
  gives an ℓ₈ point at gap 0.25.
- **Method.** e37 `resume 0_n39 0` with `N16_P=8`, `N16_TAG=_n54`, `N16_MAXIT=60`, and default floors (gap 0.25,
  CMIN 0.10, as in N39). Output `n16_0_n54.json`. e37 unchanged (56a949c7…).
- **H54 (the objective matters little, as in N46's −3.6%):** final max|c₃|/c within 6% of N39's 0.0755
  (≥ 0.0710). A drop below 0.0710 means ℓ₈ matters at gap 0.25, and N51's dose points must then be compared ℓ₈
  to ℓ₈ only.
- **Reported:** max history, gaps at 0.25, equalisation count, c − 0.10.

### Review of N54 (one fresh reviewer): OK with amendments; adopted
- **Checks (reviewer).** sha matches. Defaults GFL 0.25, CFL 0.10, E17.GAP 0.25, PN 8. Loads n16_0_n39.json
  (max 0.07547) and writes the new n16_0_n54.json. Retraction move 6e−12; 4 of 24 within 5% of the max.
1. N51's dose comparison uses this ℓ₈ value at gap 0.25 whatever H54's outcome (ℓ₈ against ℓ₈ only).
2. **H54 is a robustness check, not a discriminating test.** The start has 11 gaps at the 0.25 floor (N46 had 7), so
   a smaller drop is expected.
3. **c − 0.10 is 0.0093.** If the final c is within 1e−3 of 0.10, the result is read as c-limited.
4. The max's trend over the last 10 iterations is reported.

### Review of N53 (one fresh reviewer): OK with amendments; adopted
- **Checks (reviewer, on the N47 endpoint only).**
  - hmats(B)[i] equals H1(B, e_i), and |s − c| ≈ 1e−14 on every axis.
  - m = 1/3 holds per state (C₄z sectors), to 5e−16, for both bands of all 4 Weyl clusters, all labelled 'weyl'.
  - The identity 1/3 − s = 2⟨b|P₋|b⟩ holds to 1e−16.
1. The cone condition acts on the x axis (h₀); s on z follows from C₃, and h is traceless (C₂ₓ), so its eigenvalues
   are ±s.
2. **(c) becomes an identity check:** |w₋ − (1/3 − s)/2| ≤ 1e−12. It is algebraic, not an independent test.
3. **(a) checks both s and cval.** The file list is frozen: all 52 `n8*_14*.json` present now (including `_r` files),
   saved in `runs/E26_tnodes/n53_files.txt`. Files of runs still in progress are excluded.
4. **(b) covers all 4 Weyl clusters, both bands, and all 3 axes.** cval and s agree only up to the U1 tolerance
   (about 1e−10), so the bar in (b) is |s − c| ≤ 1e−8.
5. **Broadened claim:** c ≤ 1/3 holds for every cone solution of any O-covariant coin (only the cone condition, m = 1/3
   and D³ = D are used), not just this family.
- **Script:** `experiments/e50_n53_cbound.py`, frozen sha256 d5d42c0f7883cf7a89fe1ab9ef0df6ae00d7f1d5f9df02efe4296f08f2d27352.
  It runs as a short analysis (minutes) alongside the 4 jobs.

## N53 result (`n53.json`, 52 frozen endpoints): lemma **holds**; c ≤ 1/3
- (a) max(c − 1/3) = −2.8e−5 (1+_B_c, c 0.333306); next 0+_D (−1.2e−4) and 0+_c (−1.4e−4). Weyl s ≤ 1/3 everywhere.
- (b) max |s − c| = 1.3e−12 (positive band, all 4 Weyl clusters × 3 axes); max |m − 1/3| = 2.7e−15.
- (c) identity |w₋ − (1/3 − s)/2| ≤ 1.3e−15. At the + endpoints, w₋ ≈ 1e−5 to 7e−5: the Weyl states have almost no
  weight on D = −1, so the bound is nearly saturated.
- **Reading.** The + direction's late c²/6 lever is capped at 1/54 by an exact bound valid for any O-covariant
  cone solution. The three + runs that stall (0+_c, 0+_D, 1+_B_c) sit within 1.4e−4 of it.

## N52 result (`n36_2-_D.json`, gap 0.10, j = 2, −): H52 **met** (|dev@40| 0.144 ≥ 0.120); the acceleration replicates
- **Primary:** dev@40 = **−0.1436**. dev@20 −0.0500 (A −0.0156, C −0.0227, B −0.0361). Path@40 6.672 (no flag);
  dev at path 6.67 −0.1436.
- **Dose-response (j = 2):** 0.045, 0.058, 0.089, 0.144. Increments 0.013, 0.031, 0.054; the last ratio is **1.75**,
  against j = 3's 1.72, which predicted 0.143. Fits: quadratic 0.138, 1/g 0.145, exponential 0.122. The value is
  above the exponential, so this is not weak acceleration.
- **The run.** Target −0.20 reached at iteration 54 (status "bar met"), path 9.02, no tracking failures, largest step
  0.027. n_pinned 6–8 from about iteration 18; min gap at the 0.10 floor at iterations 20 and 40. Endpoint wall
  (4,5).
- **Nearest neighbour (amendment 4).** The spinor doublet E1/2 is 0.313 rad away at the start and 0.118 at the
  endpoint, above the floor, so the run is not wall-limited on that pair.
- **Terms start → end:** T0 0.002 → 0.017, T1 0.164 → 0.169, T2 −0.165 → −0.386. T2 carries the drift. Min c 0.113.

## N55 (own idea; physics-facing): is the − drift axial only, i.e. does the cone's third order become anisotropic?
- **Question.** F93's drift is measured on the cube axis. If [110] stays near its start value while z moves, the
  third-order dispersion becomes strongly anisotropic. That is a different physical statement from a uniform shift.
- **Method.** `experiments/e51_n55_aniso.py`, exact e38 c123, top band of each matched T cluster j = 0..3, along z and
  [110]/√2. dev_d = c₃/s + 1/6, with s the H1 eigenvalue. Points: N8end, 3−_B_c, 3−_D, 2−_B_c, 2−_D, 0+_D.
  Analysis only, minutes.
- **H55 (the drift is not axis-specific):** for the tracked cluster at the four − endpoints, |Δdev_[110]| ≥
  0.5 |Δdev_z| (Δ from N8end). Refuted if the ratio is < 0.5 at 3 or more of the 4 endpoints: the drift is then
  mainly axial, and the anisotropy grows.
- **Sanity reported:** s along [110] vs c (top band on the cone), the minimum in-cluster splitting (c123 needs a
  non-degenerate band), and the other clusters' values (descriptive).
- **Frozen (pending review):** sha256 `e51_n55_aniso.py` = 2ff768896713459207350ea940c82dac88f6962359315cfb0c70980db1762e87.

## N56 (own idea; tests F94 on a second cluster): j = 1, + at gap 0.10 with CMIN 0.10
- **Why.** N50 (j = 1, +, gap 0.10, CMIN 0.06) took a falling-c route and ended at CMIN. With CMIN raised to floor A's
  0.10, the falling route is closed. F94 then predicts a stall with c near 1/3 and dev well below +1/6.
- **Code.** e48 floor 'E' = (gap 0.10, CMIN 0.10), 3 lines; A–D unchanged. Command: `N36_FLOOR=E N36_MAXIT=100 e48
  n36 1 +` from N8end. Output `n36_1+_E.json`.
- **H56 (F94 replicates):** the run ends with max dev < 0.10 and either (i) c within 2e−3 of 1/3 with a late rate
  below half its mid rate, or (ii) budget-limited with c ≥ 0.32.
  - Refuted if max dev ≥ 0.10, or if it ends at CMIN 0.10 (the falling route is still preferred; inconclusive for F94).
- **Reported:** dev@20/@40/max, c trajectory, terms (which carries the gain), n_pinned, tracking checks as N47.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = 59a092b49ea97c565c45b574f110d83331044252700bec4ea47b8375010eb16c.

### Review of N56 (one fresh reviewer): code OK; the prereg is amended (start point changed before any run)
- **Checks (reviewer).** sha matches; only floor E is added. CMIN is read only in the accept rule. In N50 the accepted
  c stays ≥ 0.1048 to iteration 44 (dev 0.0713) and first drops below 0.10 at iteration 45. So from N8end, floor E
  would replay D to iteration 44 and then stall at c ≈ 0.10: CMIN shortens the falling route rather than closing it.
- **Adopted amendments.**
  1. A CMIN ending is **inconclusive**, not refuted (wording fixed; the code already labels it floor-limited).
  2. **Start changed** (reviewer option 6, to avoid the predictable CMIN ending): `N36_START=n8_n36_1+_B_14_r.json`
     (the B endpoint, c 0.28, dev 0.0638, already on the rising-c route), `N36_SUFFIX=_x`. Output
     `n36_1+_E_x.json`. Comparator: the floor-B continuation from the same start (1+_B_c) ended at 0.0707 with c
     0.3333.
  3. **Windows:** the run's middle and last thirds, as rates per unit path.
  4. **H56 met** iff max dev < 0.10, the final c ≥ 0.33, and the late rate < half the mid rate. Graded if max dev is
     in 0.085–0.10. Refuted if max dev ≥ 0.10.
  5. Any other ending (CMIN, c stalling < 0.33, tracking failure) is inconclusive.

### Review of N55 (one fresh reviewer): OK with amendments; adopted (analysis changed before any registered point was run)
- **Checks (reviewer).** c123 uses D and D² explicitly and needs only U = e^{−ikD}U₀, so it is valid off-axis. At
  N8end along [110], all 4 clusters agree with a contour fit and a finite-difference fit to 4e−6. Along z, [110] and
  [111], H1 has spectrum {−c, 0, c}, so the top band is on the cone and non-degenerate.
1. **Baseline.** The lattice baseline is c₃/c = −Σk̂⁴/6 (−1/12 along [110]), so the "dev" field off-axis is not a
   deviation. It is not interpreted.
2. **Restated test (the 0.5 ratio was a knife edge).** [111] is added, and c₃/s = a + b·Σk̂⁴ is fitted over
   z, [110], [111] (Σk̂⁴ = 1, 1/2, 1/3), with the residual reported.
   - **H55 (the drift is not mainly cubic anisotropy):** |Δa| ≥ |Δb| for the tracked cluster at ≥ 3 of the 4 −
     endpoints (Δ from N8end).
   - Refuted otherwise: the drift then mainly changes the cubic anisotropy b.
3. **Tracked cluster fixed:** 3−_* → j = 3, 2−_* → j = 2, 0+_D → j = 0 (descriptive).
- **Frozen:** sha256 `e51_n55_aniso.py` = a543cd5795717b883f8830d6da54bb4309a1168bfb805841821d52f9e7d6c38f.

## N55 result (`n55.json`): H55 **refuted**. The − drift is mainly cubic anisotropy (|Δb| > |Δa| at 4 of 4)
- **The fit is exact.** c₃/s = a + b·Σk̂⁴ over z, [110] and [111] has residual ≤ 1e−15 at every point and for every
  cluster (two cubic harmonics up to degree 4). Along [110], s = c to ≤ 8e−13 everywhere.
- **Tracked cluster (Δ from N8end):**

| point | j | c | a | b | Δa | Δb |
|---|---|---|---|---|---|---|
| N8end | 3 | 0.113 | −0.026 | −0.140 | | |
| 3−_B_c | 3 | 0.319 | −0.045 | −0.298 | −0.019 | −0.158 |
| 3−_D | 3 | 0.318 | +0.025 | −0.391 | +0.051 | −0.251 |
| N8end | 2 | 0.113 | −0.075 | −0.091 | | |
| 2−_B_c | 2 | 0.317 | +0.051 | −0.391 | +0.126 | −0.300 |
| 2−_D | 2 | 0.319 | +0.134 | −0.501 | +0.209 | −0.410 |
| N8end | 0 | 0.113 | +0.086 | −0.235 | | |
| 0+_D | 0 | 0.333 | −0.260 | +0.172 | −0.345 | +0.407 |

- **Reading.**
  - The lattice baseline is a = 0, b = −1/6. The − drift drives b to 2–3× the lattice anisotropy. In 3 of 4 cases
    the isotropic part a moves the other way, partly offsetting it on the axis.
  - The + run (j = 0) flips the sign of b and drives a to −0.26. Axial c₃ → 0 (a + b = 0) is therefore not
    approached through isotropy. An isotropic (Lorentz-like) third order needs a = b = 0. At 0+_D, c₃/c is −0.088
    on z and −0.174 on [110].
  - F67's "axial value frozen near −1/6" concerns a + b only. Direction-resolved, the descents mainly trade a
    against b. This is one start per cluster, at fixed endpoints only.

## N54 result (`n16_0_n54.json`, ℓ₈ at gap 0.25): H54 **not met**. The objective matters at gap 0.25 (−10%)
- max|c₃|/c: 0.0755 (N39, ℓ₂) → 0.0728 (it 0) → 0.0671 (it 5) → **0.0677**, flat over the last 10 iterations. The
  run stopped at iteration 27 ("no decrease"; 26 of 27 accepted).
- **At the end:** 4 of 24 entries within 5% of the max; 9 gaps at the 0.25 floor (start 11); c − 0.10 = 0.019, so it
  is not c-limited. max|t₂| 0.085.
- **Consequence for N51 (amendment 1: ℓ₈ against ℓ₈).** The ℓ₈ dose points are 0.0677 (gap 0.25) and 0.0613 (0.15).
  The ℓ₈-only predictions at gap 0.10 are 0.058 (linear in gap) and 0.053 (1/g). N51's registered bar (0.054) and
  readings stand as registered; the ℓ₈-only comparison will be reported beside them.
- **Reading.** Plateau values depend on the objective by up to 10%. The ℓ₈ plateau still falls only weakly with the
  gap floor (0.068 → 0.061 for 0.25 → 0.15).

## N57 (own idea, from F95): can the family remove the cubic anisotropy of the third order (b → 0)?
- **Why.** F95: c₃/c = a + b·Σk̂⁴ exactly, and an isotropic third order needs b = 0 (lattice b = −1/6). The descents
  so far targeted a + b (axial) and mostly moved b. This targets b directly.
- **Code.** e48 env `N36_OBJ=b` (default 'dev', unchanged): the single residual becomes b_j + 1/6 − SGN·0.2, where
  b = 2(y_z − y_[110]), y = c₃/s, exact c123 (N55 showed the two-harmonic fit is exact). PATH then records b + 1/6,
  and PATHX adds a and b. Check: at N8end the code reproduces N55's (a, b) for all 4 clusters exactly.
- **Run.** j = 2 (b = −0.091 at N8end, the closest to 0), sign + (target b = +0.033, past isotropy), floor B, from
  N8end, maxit 100. `N36_OBJ=b N36_FLOOR=B N36_SUFFIX=_b N36_MAXIT=100 e48 n36 2 +` → `n36_2+_B_b.json`.
  - e48's automatic class (|dev| ≥ 0.10) is meaningless for b and is ignored; the classification is by hand.
- **H57 (b can be removed):** b reaches ≥ 0 at some accepted point. Refuted if the run ends with max b < 0. If the
  ending is a floor or the budget with b < −0.03, it is reported as such (inconclusive vs refuted is decided by the
  late rate: < half the mid rate counts as refuted-by-stall).
- **Reported:** b and a along the path, a at the b = 0 crossing (isotropic c₃/c = a there), c, n_pinned, walls,
  tracking failures.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = a42f2ef307f29024d26708c7b16d8c1f32a0dd0b1df7fa1c5c316c1f1532d0ab.
  The running N56 loaded the earlier file.

### Review of N57 (one fresh reviewer): code correct; OK with amendments; adopted
- **Checks (reviewer).** b = 2(y_z − y_[110]) matches N55 to 1e−16, with the [111] residual ≤ 1.4e−15. Both axes use
  the top (+c) band, and y = c₃/s is invariant under a band flip. An objective evaluation takes 0.018 s (vs 0.016 s
  for dev), about +1 s per iteration against 5 s for kernel_nogap. Tracking is unchanged.
1. **Ending order.** max b ≥ 0 → met. Otherwise, a floor or budget ending with b < −0.03 → the stall rule (middle vs
   last third, Δb per unit path; late < half of mid → refuted-by-stall, else inconclusive). Every other ending
   (no-decrease, or b in [−0.03, 0)) → refuted.
2. **Informative outcome:** H57 is close to predictable (N55's 0+_D already reached b = +0.17 for j = 0, at floor D;
   floor B here is more conservative). Pre-registered secondary: **|a| ≤ 0.03 at the b = 0 crossing reads
   "isotropic-like"** (c₃ nearly zero in all directions); otherwise a at the crossing is reported as the isotropic
   third order.
3. PATHX records s₁₁₀ − c (code change, 2 lines), and c is already recorded.
4. The JSON fields `class` and `H36_refuted` fire on |b + 1/6| ≥ 0.10 and are meaningless here.
- **Frozen:** sha256 `e48_n36_37.py` = 7e12257931fbccc07599f839d4317da9097d1390738a50ad7fd0bfd55d1ea1ad

## N57 result (`n36_2+_B_b.json`, target b, j = 2, floor B): H57 **refuted by the registered ending rule**; b reached −0.0009, then CMIN
- **Path.** b: −0.091 → −0.061 (it 9) → −0.026 (it 12) → −0.0017 (it 15) → **−0.0009** (it 21 to the end). a:
  −0.075 → **−0.162**. c fell 0.113 → 0.060 (the CMIN floor). The trust region collapsed at iteration 26 with
  rejects {c < CMIN: 3}; path 1.54; no tracking failures; |s₁₁₀ − c| ≤ 4e−16 throughout; min gap 0.161.
- **Rule (amendment 1).** max b < 0, and the ending is a floor with b in [−0.03, 0), so it is refuted. The anisotropy
  was 99% removed (|b| 0.091 → 0.0009) when CMIN stopped the run.
- **Secondary.** At the near-crossing, a = −0.162, so it is not isotropic-like (|a| ≤ 0.03 fails). Cluster j = 2's
  third order becomes nearly isotropic at c₃/c ≈ −0.162 ≈ −1/6 in every direction. The axial value stayed near −1/6
  throughout (axial dev 0.0008 → 0.0037), and the run moved weight from b into a.
- **Control (post hoc, descriptive).** b_j is not fixed at low c. At other c = 0.06 endpoints, j = 2 has b from −0.059
  to +0.058 (1−_B_c: b +0.058, a −0.257), and j = 3 sits at a ≈ 0, b ≈ −1/6 (lattice-like) everywhere. At the N57
  endpoint the other clusters are far from isotropic (j = 1: b −0.547, j = 0: b −0.361).
- **Reading.** One cluster's cubic anisotropy can be removed (here only by trading it into the isotropic part), while
  its axial value stays near −1/6. Isotropy for all four clusters together, and a = b = 0, remain untested and
  unapproached. Not a significance claim.

## N58 (own idea, from F95/N57): can all four T clusters lose their cubic anisotropy together?
- **Why.** N57 removed one cluster's b while the others moved away. Rotational isotropy of the third order needs
  b_j = 0 for every cluster.
- **Code.** e48 `N36_OBJ=ball`: the residual is the vector (b_0, b_1, b_2, b_3), with target 0 and the sign
  ignored. PATH records max_j |b_j|, and PATHX adds (a_j, b_j) for all four. 'dev' and 'b' are unchanged. Check: at
  N8end the vector equals N55's b values exactly ([−0.235, −0.209, −0.091, −0.140]); one evaluation takes 0.13 s.
- **Run.** `N36_OBJ=ball N36_FLOOR=B N36_SUFFIX=_ball N36_MAXIT=100 e48 n36 0 +` from N8end (J = 0 only sets the
  tracked cluster). Output `n36_0+_B_ball.json`. e48's class fields are meaningless here.
- **H58 (joint isotropy is reachable):** max_j |b_j| ≤ 0.03 at some accepted point (18% of the lattice 1/6).
  - Refuted if the run ends with min over the path of max_j |b_j| ≥ 0.06.
  - In between: graded.
  - CMIN or another floor ending with the value still falling: inconclusive (stall rule as N57).
- **Reported:** the max_j |b_j| trajectory, all (a_j, b_j) at the best point, c, n_pinned, walls, tracking failures.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = 0c4b016522eeb8c125a52b5a1f26a3e1e0ba821d35614daf57fee943394fba9f.
  The running N56 loaded an earlier file.

### Review of N58 (one fresh reviewer): not ready as frozen; amendments adopted before any run
1. **Required fix.** For 4 rows, grt fell through to gap_rank_trunc, which keeps at most 3 singular values (at N8end
   [0.290, 0.140, 0.034, 0.017] → rank 2, predicted residual 0.172 vs 2e−16 at full rank). That would have produced an
   optimiser-made refutation. Fixed: grt returns the full Jacobian for 'ball' (tr_step already drops values below
   1e−8·s0). One-line change, exactly as the reviewer specified.
2. **Ending order:** ≤ 0.03 → met. Then a floor or budget ending while still falling → inconclusive. Then ≥ 0.06 →
   refuted. Otherwise graded. A stall does not override the 0.03–0.06 band.
3. **Ordering of matched clusters.** Only J is tracked. The frozen code stores no ω per cluster, so this is adopted
   as: any step-to-step jump |Δb_j| > 0.05 in PATHX is flagged as a possible order swap.
4. The run minimises the ℓ₂ norm while H58 is judged on the max; stated. The spread of a_j at the best point is
   reported.
- **Checks (reviewer).** 'dev' and 'b' are unchanged; rt36 gives the 4 values; no crash path. Cost about 15–20 s per
  iteration (about 30 min for 100 iterations). A CMIN ending (c ≥ 0.06) is likely, as in N57.
- **Frozen:** sha256 `e48_n36_37.py` = c97194f0f3219769f42c44a6a937a06a1e796cca1e81608e7afa64e9ccef5e38.

## N58 result (`n36_0+_B_ball.json`, all four b_j, floor B): H58 **inconclusive** (max|b| 0.235 → 0.102, then the CMIN floor)
- **Path.** max_j |b_j|: 0.235 → 0.143 (it 10) → 0.119 (it 20) → 0.104 (it 30) → **0.102** (it 38). The trust region
  collapsed at iteration 40 with {c < CMIN: 2}; c went 0.113 → 0.145 (it 15) → 0.060. Path 4.81, no tracking
  failures. The largest step |Δb_j| is 0.031, so there is no swap flag.
- **Rule (amendment 2).** Not ≤ 0.03. It is a floor ending, and the late rate (−0.0117 per unit path) is not below
  half the mid rate (−0.0129), so it counts as still falling: inconclusive.
- **Best point (a_j, b_j):** (−0.117, −0.039), (−0.132, +0.003), (−0.062, −0.102), (−0.139, −0.026). The a_j spread is
  0.077. Three clusters are nearly isotropic (|b| ≤ 0.04); j = 2 holds out at −0.102.
- **Pattern (with N57).** The sum a_j + b_j (the axial value) stays near −1/6 (−0.156, −0.129, −0.164, −0.165) while
  b_j falls. Removing the anisotropy moves the third order toward an isotropic c₃/c ≈ −1/8 to −1/6, not toward zero.
  In both runs the descent drives c down to the CMIN floor.
- **Reading.** Joint isotropy is not reached under floor B. The family seems to trade cubic anisotropy for an
  isotropic negative third order, with the axial lock (F67) acting as an approximate constraint. Not a significance
  claim.

## N59 (own idea; control for F96): does removing the anisotropy need small c?
- **Why.** N57 and N58 both drove c to the CMIN floor (0.06) while |b| fell. If isotropy is tied to small c, a CMIN
  of 0.10 should stop N58's descent near the max|b| it had when c passed 0.10 (≈ 0.115 at iterations 20–25).
- **Code.** e48 floor 'F' = (gap 0.15, CMIN 0.10), floor B's gap with floor A's CMIN; A–E unchanged.
- **Run.** `N36_OBJ=ball N36_FLOOR=F N36_SUFFIX=_ball N36_MAXIT=100 e48 n36 0 +` from N8end → `n36_0+_F_ball.json`.
- **H59 (isotropy is tied to small c):** min over the path of max_j |b_j| ≥ 0.11.
  - Refuted (another route at c ≥ 0.10 does better) if ≤ 0.09.
  - Graded in between.
  - A budget ending while still falling is inconclusive (stall rule as N58).
- **Reported:** the trajectory, c, best (a_j, b_j), a_j + b_j, the ending, and the swap flag (|Δb_j| > 0.05).
- **Frozen (pending review):** sha256 `e48_n36_37.py` = 9ddd8339b607d482b6118bbc8048b95b470e86cbbddd19acd36cfe613b4eeeab.

### Review of N59 (one fresh reviewer): not ready; N59 redesigned before any run
- **Reviewer finding.** Under floor F the run would replay N58 exactly until c drops below 0.10 (iteration 23; c rose
  0.113 → 0.152 first) and stop near 0.115. H59 would be nearly guaranteed, not a test. Also, max|b| fell
  0.235 → 0.142 while c was rising, which already contradicts "isotropy needs small c". F96's wording is corrected.
- **N59 as now registered (replaces the floor-F design; floor F stays in the code, unused).**
  - **Code.** `N36_OBJ=ballc`: the 'ball' residual plus a fifth row 10·(c − c₀), with c₀ = the start c. The c pin is
    soft (least squares, weight 10). Full-rank Jacobian as for 'ball'. Check at N8end: row 5 = 0, and a +0.01 change
    in p[48] gives 0.051.
  - **Run.** `N36_OBJ=ballc N36_FLOOR=B N36_SUFFIX=_ballc N36_MAXIT=100 e48 n36 0 +` from N8end → `n36_0+_B_ballc.json`.
  - **H59 (isotropy does not need c to move):** min max_j |b_j| ≤ 0.12 with |c − 0.113| ≤ 0.01 at that point.
    - Supports a c-link if ≥ 0.15 (worse than N58's level at iteration 13, 0.142).
    - Graded in between.
    - Any floor or budget ending while still falling: inconclusive.
    - A CMIN ending cannot occur while c is pinned near 0.113; if it does, the pin failed and the run is reported as
      invalid.
  - **Reported:** max|c − c₀| along the path, the trajectory, the best (a_j, b_j), a_j + b_j, and the swap flag.
- **Frozen (pending a second, fresh review of the redesign):** sha256 `e48_n36_37.py` =
  e6fee37dd077fc4fe61b746201c783d6aa7350db013f69e079c7ec4370371f5b.

### Second review of N59 (redesign; fresh reviewer): code correct; amendments adopted
- **Checks (reviewer).** C0 = 0.11304; 5×29 Jacobian singular values [0.55, 0.24, 0.11, 0.032, 0.016]. 'bar met'
  cannot trigger here, so runs end by budget or trust-region collapse. Linearised at N8end, ∇c is strongly aligned
  with the b row space (cos 0.79). With WC = 10, early steps are identical with and without the pin, and the only
  hard bound, from monotone acceptance, is |c − c₀| ≤ ‖r₀‖/WC = 0.036.
1. **WC = 40.** Monotone acceptance then guarantees |c − c₀| ≤ 0.356/40 = 0.0089 < 0.01. No null-space step is needed.
2. If max|b| ≤ 0.12 occurs with drift > 0.01 (excluded by amendment 1), the run is reported as invalid.
3. Stalls are judged on the max|b| trajectory, not on the 5-row norm.
4. Reported: the best max|b| among points with |c − c₀| ≤ 0.01, beside the overall best.
- **Frozen:** sha256 `e48_n36_37.py` = f3bd901f587f8386a61b3f548f57f26b093df0a832be691a19ddb1f5c6f137b0 (only WC changed from the reviewed version).

## N59 result (`n36_0+_B_ballc.json`, all four b_j with c pinned): H59 **met**. Isotropy improves without moving c (best 0.079)
- **Pin.** max |c − c₀| = 5.4e−4 over the whole path (bound 0.0089). The best max|b| among pinned points equals the
  overall best.
- **Path.** max_j |b_j|: 0.235 → 0.167 (it 10) → 0.118 (it 20) → 0.110 (it 30) → 0.081 (it 40) → **0.079** (it 52);
  flat 0.0795–0.0800 to iteration 100 (maxit). Mid rate −0.0050, late +0.0055 per unit path: stalled. min gap at the
  0.15 floor from about iteration 20. No tracking failures; largest |Δb_j| step 0.045 (< 0.05, no swap flag).
- **Best point (a_j, b_j, a_j + b_j):** (−0.115, −0.039, −0.154), (−0.148, −0.001, −0.149), (−0.097, −0.079,
  −0.176), (−0.191, +0.008, −0.183). Two clusters are isotropic within 0.01; j = 2 holds out again (b −0.08).
- **Reading.**
  - Removing the anisotropy does not need small c. At fixed c = 0.113 the run does better than N58 (0.079 vs 0.102),
    so N58's CMIN ending was incidental. The stall coincides with the gap floor, not c.
  - The pattern of F96 holds: a_j + b_j stays near −1/6 (−0.15 to −0.18), so the third order tends toward an isotropic
    −1/6. Joint isotropy (≤ 0.03) is not reached at floor B.

## N60 (own idea; follows N59): is the isotropy stall set by the gap floor?
- **Why.** N59 stalls at max|b| ≈ 0.080 with the min gap at the 0.15 floor from about iteration 20. The − drift was
  gap-set (F93). Is isotropy also gap-limited?
- **Run.** Same frozen e48 (f3bd901f…), `N36_OBJ=ballc N36_FLOOR=D N36_START=n8_n36_0+_B_ballc_14.json
  N36_SUFFIX=_ballc_x N36_MAXIT=60 e48 n36 0 +` → `n36_0+_D_ballc_x.json`. c₀ is the start c (0.1130), so the pin
  continues. The gap hinge at 0.10 is inactive at the start (gaps ≥ 0.15).
- **H60 (the stall is gap-set):** min max_j |b_j| ≤ 0.050.
  - Refuted (not gap-set) if ≥ 0.075 (a drop under about 6% from 0.0799).
  - Graded in between.
  - Budget ending while still falling: inconclusive (stall rule on the max|b| trajectory).
- **Reported:** trajectory, min gap and walls (does the 0.10 floor bind?), max|c − c₀|, best (a_j, b_j, a_j + b_j),
  swap flag.

### Review of N60 (one fresh reviewer): ready with amendments; adopted
- **Checks (reviewer).** sha matches; no name clash. Re-retracting the start at floor D moves it 6.2e−12 (then
  2.0e−13; Δc 9e−14), so no `_r` file is needed. Start min gap 0.1501; c₀ 0.113030; new drift bound 0.0871/40 = 0.0022.
  The bars are not rigged: from gap 0.15 to 0.10 the − drift grew 56% and the + side 5%, and the 37% "met" drop sits
  between them.
1. **Restart confound.** A restart (fresh δ 1e−3 and Jacobian; N59 ended with δ ≈ 1e−5) could lower max|b| even at
   floor B. Adopted both ways:
   - a floor-B control from the same start, `N36_FLOOR=B`, same suffix `_ballc_x`, run as N60c (`n36_0+_B_ballc_x.json`);
   - "gap-set" (H60 met) also requires that at the best point the min gap be < 0.15 with the 0.10 floor binding, and
     that the D run beat the B control by ≥ 0.02.
2. **Inconclusive:** any floor or budget ending while still falling.
3. **Reported:** wall pairs (is j = 2 the held cluster?), and the restart cost (about 1.2 path units).

## Infrastructure interruption (not an implementation error), disclosed
- The cloud container was reclaimed at about 12:00Z on 2026-12-15 during the weekly usage-limit stop; all processes
  died. Logs and finished outputs on disk survived. Three runs were cut off without a summary JSON or an endpoint:
  - N56: all 100 iterations done; it died in the final post-processing;
  - N43: at iteration 84 of 120;
  - N60: at iteration 55 of 60.
- The e48 log line per iteration holds norm_rt = |dev − SGN·0.2| for the single-residual objectives, plus c,
  n_pinned and path. So for N56 and N43, dev = 0.2 − norm_rt along the accepted path is recoverable exactly. For N60
  (5-row residual) only the ℓ₂ norm is in the log, not max|b|. Results below marked "(from log)" use only these
  fields; no endpoint p exists for them.

## N56 result (from log; `n36_1+_E_x.log`, j = 1, +, gap 0.10, CMIN 0.10, from the 1+_B endpoint): H56 **met**
- max dev **0.0726** (start 0.0638) < 0.10. Final c = **0.33333331** (≥ 0.33), within 2e−8 of the c ≤ 1/3 bound.
- Rate per unit path: mid (iterations 33–66) +5.0e−4, late (66–99) +8.6e−5, below half: stalled. n_pinned 4–5. All
  100 iterations ran (path 5.57).
- dev by tens: 0.064, 0.067, 0.071, 0.072, 0.0725, then 0.0725–0.0726. The floor-B comparator from the same start
  reached 0.0707 at c 0.3333.
- **Reading.** F94 replicates on a second cluster. With the falling-c route closed, the + side runs c onto the exact
  bound 1/3 and stops at dev 0.073, less than half of the +1/6 needed. Lowering the gap from 0.15 to 0.10 adds only
  0.002. (No endpoint to verify independently, because the run died in post-processing.)

## N43 result (partial, from log; `n36_3+_B_x.log`, + descent from the 3−_B endpoint, floor B): interrupted at iteration 84 of 120
- dev: −0.176 → −0.096 (it 10) → −0.024 (it 20) → 0.000 (it 30) → +0.013 (it 40) → +0.015 (it 50) → +0.017
  (it 60–83). Final accepted +0.0172, with c 0.322.
- Primary (max signed dev ≥ +0.10): **not reached** by iteration 84. Secondary (crossing +0.076): not reached.
- Rate per unit path: mid +0.0057, late +0.0020 (path 8.29). It is slowing well below the bar's needs: 0.083 more
  would need about 40 path units at the late rate.
- **Reading (partial).** Starting far down the − side, the + direction climbs back by 0.19 and then stalls near
  +0.017. The + ceiling here is even lower than near N8end (0.07). The + saturation is not local to the N8end region.
  Formally incomplete (36 iterations short).

## N51 result (`n16_0_n51.json`, ℓ₈, U1 only, gap 0.10): H51 **met** (final 0.0573 ≥ 0.054)
- max|c₃|/c: 0.0613 (N46 endpoint) → 0.0595 (it 0) → 0.0576 (it 20) → 0.0572 (from it 50) → **0.0573** (final;
  120 iterations, all accepted).
- **At the end:** 7 gaps at the 0.10 floor; 4 of 24 within 5% of the max; c − 0.06 = 0.026 (not c-limited); max|t₂|
  0.041.
- **ℓ₈-only dose (N54 amendment 1):** 0.0677 (gap 0.25), 0.0613 (0.15), 0.0573 (0.10). That matches linear in the
  gap (prediction 0.058), not 1/g (0.053). Linear extrapolation to gap 0 gives about 0.050.
- **Reading.** The U1-only cone plateau falls only linearly with the gap floor and would stay near 0.05 even at zero
  gap. Third-order flatness (≤ 0.01) is not available in the U1-only coin space near this path.
- **N43 classification against its registered H43 (added).** H43 ("saturation is global": final dev ≤ −0.076) is
  **refuted**, since Δdev = +0.193 > 0.10 by iteration 84. The significant outcome named in the prereg (dev ≥ +0.10)
  was not reached; dev stalls near +0.017. N43 is rerun deterministically under its registered settings (log
  `n36_3+_B_x_run2.log`) to complete iterations 85–120 and obtain an endpoint.

## N61 (own idea): is isotropy easier at large c? (c pinned at 0.319)
- **Run.** Frozen e48 (f3bd901f…), `N36_OBJ=ballc N36_FLOOR=B N36_START=n8_n36_3-_B_c_14_r.json N36_SUFFIX=_ballc_L
  N36_MAXIT=60 e48 n36 0 +` → `n36_0+_B_ballc_L.json`. c₀ = start c (0.319). J = 0 only sets tracking.
- **H61 (isotropy is not easier at large c):** min max_j |b_j| ≥ 0.06.
  - Refuted (easier at large c) if ≤ 0.04.
  - Graded in between.
  - Floor or budget ending while still falling: inconclusive. Comparator: N59's 0.079 at c 0.113.
- **Reported:** start (a_j, b_j) and max|b|, trajectory, max|c − c₀|, best (a_j, b_j, a_j + b_j), min gap, swap flag.

### Review of N61 (one fresh reviewer): ready with amendments; adopted
- **Checks (reviewer).** sha matches, and no output exists. The start has c₀ 0.3194 and (a, b, a+b) per cluster of
  (0.103, −0.275, −0.172), (−0.188, +0.030, −0.157), (0.071, −0.408, −0.336), (−0.045, −0.298, −0.343). Start max|b|
  is 0.408 (N59: 0.235). The start sits at the gap floor (min gap 0.1500, 10 gaps below 0.16). Preflight move
  1.6e−14.
1. **MAXIT 100**, as in N59. The required fall of about 0.35 is larger than N59's 0.156 in 52 iterations.
2. **Bar raised:** "not easier" iff min max|b| ≥ 0.075 (near N59's 0.079). ≤ 0.04: easier (H61 refuted). Graded in
   between. Inconclusive if still falling at a floor or budget ending.
3. The fractional drop and the per-path rate are reported next to N59's.
4. **Pin bound** ‖r₀‖/40 = 0.0144 (> 0.01); the upward drift is also capped by c ≤ 1/3 (N53).
5. **Confound stated:** large c here comes with this start's deep − history (a + b ≈ −0.34 for two clusters) and a
   gap-bound start.
6. Tracking failures are reported. The swap flag is judged against this run's step sizes; max|b| and the residual
   do not depend on cluster order.

## N60c result (floor-B control for N60; `n36_0+_B_ballc_x.json`): a restart gives nothing at floor B
- From the N59 endpoint at floor B: min max|b| 0.07998 (start 0.07999); path 0.0007; trust region collapsed at
  iteration 46 with {no decrease: 2}. The restart confound (N60 amendment 1) is therefore absent: any N60 gain at
  floor D below 0.080 is attributable to the lower gap floor, subject to N60's min-gap condition.

## N56r (reproduction, no new hypothesis): rerun N56 to recover its endpoint
- The same registered settings (`N36_FLOOR=E N36_MAXIT=100 N36_START=n8_n36_1+_B_14_r.json N36_SUFFIX=_x`) on the
  current e48 (f3bd901f…). Its 'dev' path is unchanged by the later OBJ additions. Log `n36_1+_E_x_run2.log`.
- **Check:** the accepted dev and c sequences must match the N56 log to ≤ 1e−9 (deterministic). Then the endpoint
  gets the e49-style independent eigenphase check of c and of the + band slope at c ≈ 1/3.

## N60 result (`n36_0+_D_ballc_x.json`, rerun after the interruption; c pinned, gap 0.10): H60 **graded**, at the refuted edge (min max|b| 0.0748)
- max_j |b_j|: 0.0799 → **0.0748** (it 8) → 0.0755–0.0771 after that (final 0.0757; maxit 60; path 2.39). The ℓ₂
  objective fell 0.0871 → 0.0816 while the max rose slightly after iteration 8 (ℓ₂ vs max, N58 amendment 4).
- The drop is 6.4% (met needed ≤ 0.050; refuted ≥ 0.075, missed by 0.0002), so it is graded.
- The pin held: max|c − c₀| 7e−5. No tracking failures; largest |Δb_j| step 0.005.
- **Gap floor.** The 0.10 floor binds (min gap 0.1001; endpoint wall (12,13); at the best point min gap 0.1015).
  The floor-B control (N60c) gained nothing, so the small gain is the floor's.
- **Best point (a_j, b_j, a_j + b_j):** (−0.118, −0.034, −0.152), (−0.151, −0.003, −0.154), (−0.103, −0.075, −0.178),
  (−0.197, +0.010, −0.186). j = 2 holds out again.
- **Reading.** Lowering the gap floor from 0.15 to 0.10 improves joint isotropy by only about 6%, against 56% for
  the − drift (F93). The isotropy stall is not mainly gap-set. The j = 2 hold-out (b ≈ −0.075) persists, with
  a_j + b_j in −0.15 to −0.19.

## N62 (own idea): is the j = 2 hold-out a trade-off with c? (b₂ alone with c pinned)
- **Why.** N57 removed b₂ (−0.091 → −0.0009), but only while c fell to the CMIN floor. In the joint runs (N58–N60),
  j = 2 holds out at b ≈ −0.075 to −0.10, while the others go isotropic.
- **Code.** e48 `N36_OBJ=bc`: residual (b_J, 40·(c − c₀)). PATHX records all (a_j, b_j). Full-rank Jacobian. Other
  objectives unchanged. Check at the N60 endpoint: residual (−0.0757, 0), matching N60's (a_j, b_j).
- **Run.** `N36_OBJ=bc N36_FLOOR=D N36_START=n8_n36_0+_D_ballc_x_14.json N36_SUFFIX=_bc N36_MAXIT=60 e48 n36 2 +`
  → `n36_2+_D_bc.json` (j = 2; start b₂ −0.0757, c₀ 0.1130).
- **H62 (the hold-out is a c trade-off):** with c pinned, min |b₂| ≥ 0.05.
  - Refuted if |b₂| ≤ 0.02: then b₂ can be removed at fixed c, and the joint hold-out is a conflict with the other
    clusters, not with c.
  - Graded in between. Still falling at a floor or budget ending: inconclusive.
- **Reported:** b₂ path, the other clusters' b_j at the best point (the cost to them), max|c − c₀|, min gap, walls.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = 40faafdcb28554a74d0c8b847e6ed87643cc1cd9c14bb4011fce599ed724c161.
  Running jobs loaded earlier versions (their objectives are unchanged).

### Review of N62 (one fresh reviewer): ready with amendments; adopted
- **Checks (reviewer).** sha matches; the diff touches only 'bc'. d − 1/6 − b₂ = 0; the residual equals N60's last
  ab_all. J = 2 tracking: other clusters ≥ 0.65 rad away. Preflight move 1.3e−12; pin bound 0.0019. Start min gap
  0.1001, wall (12,13). Jacobian singular values [1.93, 0.087]; the linear step at δ = 1 reaches b₂ −0.038. In N57,
  b₂ and c fell together (b₂ −0.026 at c 0.071), so the outcome is not settled in advance.
1. **Control N62c** (next free core): same start, `N36_OBJ=b`, floor D, c free, `N36_SUFFIX=_bfree`, maxit 60. The
   "c trade-off" reading needs N62 at ≥ 0.05 and N62c at ≤ 0.02 while c falls. Otherwise ≥ 0.05 means only "not
   removable at fixed c from this gap-bound start".
2. **Refuted reading.** "Conflict with the other clusters" is claimed only if their max|b| rises; that value is
   reported.
3. **Ending order:** ≤ 0.02 (a sign crossing counts) → refuted. Then still falling (stall rule on |b₂|, middle vs last
   third) → inconclusive. Then ≥ 0.05 → met. Otherwise graded.
4. `class`/`maxdev` are meaningless (b₂ + 1/6 ≥ 0.10 fires "refuted").
5. a₂ and a₂ + b₂ at the best point are reported.

## N62 result (`n36_2+_D_bc.json`, b₂ with c pinned): H62 **refuted**. b₂ is removable at fixed c; the hold-out is a conflict with j = 1
- b₂: −0.0757 → **0.0000** (solver target met, "bar met", iteration 16, path 1.45). max|c − c₀| 5.6e−5. No tracking
  failures. min gap at the 0.10 floor (wall (12,13)).
- **Cost to the others:** their max|b| rose from 0.030 to **0.311**, mostly j = 1 (b +0.001 → +0.311, a −0.163 →
  −0.477). Final (a_j, b_j): (−0.018, −0.134), (−0.477, +0.311), (−0.178, 0.000), (−0.219, +0.032).
- At the best point, a₂ = −0.178 and a₂ + b₂ = −0.178: isotropic again, near −1/6.
- **Amendment 2:** the others' max|b| rises, so the reading "conflict with the other clusters" holds. The control
  N62c is needed only for the "c trade-off" reading (amendment 1), which is refuted, so N62c is withdrawn (disclosed).
- **Observation (descriptive, post hoc).** Over N58/N59/N60/N62, Σ_j (a_j + b_j) stays within −0.61 to −0.68 (four
  axial values near −1/6 each) while the individual b_j move by up to 0.4. This is consistent with F67's axial lock
  holding cluster by cluster. It is not exact (F63 found no linear sum rule).

## N63 (own idea): is the isotropy conflict caused by the tensor-null constraint? (U1-only coin space)
- **Why.** In the tensor-null family the four b_j cannot all vanish: they conflict (N59, N60, N62). e37 works in the
  larger U1-only space (no tensor second-order constraint).
- **Code.** e37 env `N16_OBJ=b` (default 'c3', unchanged): the third-order part of the objective becomes the vector
  (b_0..b_3) via e48.ab (exact, no division by c). Also `N16_MAXIT` now applies to a plain run (default 30,
  unchanged). In hist/final, 'max_c3_over_c' then means max_j |b_j|; max_c3_over_slope still reports the true cone c₃.
  Check: bvec at N8end equals N55's b values.
- **Run.** `N16_OBJ=b N16_GAP=0.15 N16_CMIN=0.06 N16_TAG=_n63 N16_MAXIT=60 e37 0` (λ = 0, U1 only, floor B) from
  N8end → `n16_0_n63.json`. c is free (comparator N58, tensor-null, c free, floor B: 0.102; N59, c pinned: 0.079).
- **H63 (the conflict is tensor-null-specific):** min max_j |b_j| ≤ 0.03 in U1-only space.
  - Refuted if ≥ 0.07 (the conflict persists without the tensor constraint).
  - Graded in between.
  - Floor endings (CMIN, gap) are reported; a CMIN ending while still falling is inconclusive.
- **Reported:** max|b| history, final (a_j, b_j) if computed, c, gaps at the floor, max|t₂| (how far from tensor-null).
- **Frozen (pending review):** sha256 `e37_n16_pareto.py` = d49adb554ac225b47a5e39368b612cdb9cb29689ac3c9b4bed7e9bc4a49532e2.

### Review of N63 (one fresh reviewer): not ready. N63 is **withdrawn** before any run
- **Critical finding (reviewer).** The two-harmonic form c₃/s = a + b·Σk̂⁴ is exact only on tensor-null points. At
  the U1-only N46 endpoint, the [111] residual of the z/[110] fit is 0.028–0.046 for all four clusters. An
  8-direction fit leaves about 9e−4, and adding Σk̂⁶ does not make it exact. So b is not an isotropy measure off the
  family, and the optimiser could exploit unseen directions.
- In U1-only space the second-order anisotropy t₂ is also nonzero, a lower-order isotropy violation. The question
  needs a different design (a multi-direction measure plus a t₂ bar). The e37 `N16_OBJ=b` code stays committed,
  unused (defaults unchanged).
- **Scope note for F95:** the exact a + b·Σk̂⁴ form is a property of tensor-null points (as F63 also measured on the
  family), not of general O-covariant coins.

## N65 (own idea): is the isotropy conflict pairwise (j = 1 vs j = 2)?
- **Why.** N59/N60: b₁ ≈ 0 while b₂ ≈ −0.08. N62: b₂ = 0 forces b₁ = +0.31.
- **Code.** e48 env `N36_JSET` (default '0,1,2,3', unchanged) restricts 'ball'/'ballc' to a subset of clusters. Check
  at the N60 endpoint with JSET = 1,2: residual (b₁, b₂, pin) = (0.0002, −0.0757, 0).
- **Run.** `N36_OBJ=ballc N36_JSET=1,2 N36_FLOOR=D N36_START=n8_n36_0+_D_ballc_x_14.json N36_SUFFIX=_pair12
  N36_MAXIT=60 e48 n36 1 +` → `n36_1+_D_pair12.json` (c pinned at 0.1130, gap 0.10).
- **H65 (strict pair conflict):** min max(|b₁|, |b₂|) ≥ 0.05.
  - Refuted if ≤ 0.02: the pair can be isotropic together, so the joint hold-out needs j = 0 or j = 3.
  - Graded in between. Still falling at a floor or budget ending: inconclusive.
- **Reported:** the (b₁, b₂) path, b₀ and b₃ at the best point, max|c − c₀|, min gap, walls.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = 64acb08f9f32fdfc6a0e101e4a3b9833f043b1f3b1c9d99deb21f08eac50d71d.

### Review of N65 (one fresh reviewer): code ready; amendments adopted
- **Checks (reviewer).** sha matches; the default JSET gives the same residual as before. JSET follows matched()
  order (as J). Start: c₀ 0.11301, pin bound 0.0019, min gap 0.1001 (wall (12,13)), retraction move 1.3e−12.
  Jacobian singular values [1.95, 1.04, 0.078], cos(∇b₁, ∇b₂) = 0.46: no first-order pair conflict at the start; the
  min-norm step to zero is 0.96.
1. **"Met" needs an engaged run:** a "no decrease" ending after a path ≥ 1 (N62 needed 1.45). A floor, retraction or
   trust-region ending with max ≥ 0.05 is inconclusive.
2. **"Met" also needs |b₁| ≥ 0.5·|b₂| at the stall** (the trade-off actually engaged). Otherwise it is reported as
   "stuck, not a conflict".
3. **Ending order:** refuted (≤ 0.02) → still falling → floor → met → graded.
4. **Reported:** the ℓ₂ norm, cluster ω (post hoc at the endpoint) and the swap flag; only j = 1 is tracked. `class`
   is ignored.

## N61 result (`n36_0+_B_ballc_L.json`, c pinned at 0.319): H61 **met**. Isotropy is not easier at large c (best 0.185)
- max_j |b_j|: 0.408 → 0.289 (it 10) → 0.209 (it 20) → **0.185** (it 32), then 0.195 to the end (maxit 100, path 7.20).
  Rate per unit path: mid +0.0059, late +0.0007, so it stalled (slightly rising after the best point). Fractional
  drop 55% (N59: 66%). max|c − c₀| 0.0012; min gap at the 0.15 floor. No tracking failures; largest |Δb_j| step 0.029.
- **Best point (a_j, b_j, a_j + b_j):** (−0.050, −0.082, −0.132), (−0.146, +0.014, −0.133), (+0.011, −0.185, −0.174),
  (−0.055, −0.121, −0.176). j = 2 holds out again, now with j = 3.
- **Reading (confounded, amendment 5).** At c 0.319, from a deep − start (two clusters with a + b ≈ −0.34) that is
  already gap-bound, the joint anisotropy stalls at 0.185, more than twice N59's 0.079 at c 0.113. The axial values
  a_j + b_j return toward −1/6 (−0.13 to −0.18) along the way.

## N66 (own idea): joint isotropy versus c (a third c point, without the N61 start confound)
- **Why.** Best joint max|b|: 0.079 at c 0.113 (N59, from N8end) and 0.185 at c 0.319 (N61, confounded by a deep −,
  gap-bound start). This takes a mid-c point from the same start as N59.
- **Code.** e48 env `N36_C0` (default: the start c, unchanged) sets the pin target.
- **Run.** `N36_OBJ=ballc N36_C0=0.20 N36_FLOOR=B N36_SUFFIX=_ballc_c20 N36_MAXIT=100 e48 n36 0 +` from N8end →
  `n36_0+_B_ballc_c20.json`. The pin (weight 40) first pulls c from 0.113 toward 0.20 while b is minimised.
- **H66 (isotropy degrades with c):** the best max|b| among points with |c − 0.20| ≤ 0.01 lies in [0.09, 0.17].
  - Below 0.09: c is not the driver (N61's value was then the start's doing).
  - Above 0.17: steeper than linear.
  - If no point reaches |c − 0.20| ≤ 0.01, inconclusive.
- **Reported:** the c path, max|b| vs c, best (a_j, b_j, a_j + b_j), min gap, and a stall check.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = f60476592d097f3258934f3aba5053f336bec0be805ff5c78fe7a41378828fab.
- **Review (fresh reviewer, before the run).** Code correct; one-line diff; default unchanged.
  - At N8end: r0 = (b; −3.478), so ‖r0‖ = 3.50 against ‖b‖ = 0.356. The pin dominates and b is not optimised in transit.
  - ∇c has cos 0.79 with the b row space; steepest descent raises c.
  - Linear N59–N61 interpolation gives 0.124 at c = 0.20.
- **Amendments adopted (before the run).**
  1. **Two stages.**
     - Stage 1: the command above with `N36_CSTOP=0.005` and `N36_SUFFIX=_c20s1`. The new hook writes `stop_c20s1.json` (p, c, ab_all) at the first accepted point with |c − 0.20| ≤ 0.005, then exits.
     - Stage 2: `N36_OBJ=ballc N36_FLOOR=B N36_START=stop_c20s1.json N36_SUFFIX=_ballc_c20 N36_MAXIT=100 e48 n36 0 +`, with the default C0 (its own c). This is the N59/N61 protocol.
     - If stage 1 never reaches the window (floor, collapse or maxit), N66 is inconclusive.
  2. **Bars (replacing the H66 bars above).** Use the best stage-2 max|b| among points with |c − 0.20| ≤ 0.01.
     - Below 0.09 at any point: H66 refuted (no c effect detectable).
     - Otherwise, if still falling at a budget or floor ending: inconclusive.
     - Otherwise, above 0.09: H66 met (isotropy degrades with c). Graded against linear 0.124 ± 0.03, with "sub" or "super" outside that band.
  3. **Confounds stated.**
     - A different transit or basin cannot be separated from a c effect.
     - A result below 0.09 would not show that N61's 0.185 came from its start.
     - Tracking failures will be reported.
- **Frozen.** sha256 `e48_n36_37.py` = c8c19a3affa6220977dca6ea8f253b2667dd72dbe95a4b21b0f7f7d58bfd9f43 (adds N36_CSTOP; default unset, so earlier runs are unchanged).
- **N66 stage 1 (log; not a result).** CSTOP at c = 0.19951 after 16 rows.
  - Stage-1 max|b| at the stop is 0.158: b = (−0.129, −0.057, −0.132, −0.158), from 0.356 at the start. So the transit also reduced b.
  - Stage 2 was launched automatically at 04:06Z: `n36_0+_B_ballc_c20.log`.

## N65 result (`n36_1+_D_pair12.json`): **inconclusive** (budget ending, still creeping down). The (1, 2) pair is "stuck, not a conflict"
- max(|b₁|, |b₂|): 0.0756 → 0.058 (it 10) → 0.036 (it 20) → 0.0328 (30) → 0.0324 (40) → **0.0322** (it 59, best = last).
- Ending: maxit 60, path 4.48, one final 'no decrease' reject. That is not the 'no decrease' ending that amendment 1
  requires for "met".
- Rate per unit path: mid −0.0048, late −0.0036, last 10 −0.0005. Still falling slowly, so ending rule 2 gives
  inconclusive. The value lies in the graded zone (0.02–0.05).
- **Amendment 2 check:** at the stall b₁ = −0.0017 and b₂ = −0.0322, so |b₁| < 0.5·|b₂| and the run is "stuck, not a
  conflict". The j = 1/2 trade-off never engaged; b₁ stayed near 0 throughout.
- **Best point (a_j, b_j):** (+0.010, −0.166), (−0.147, −0.002), (−0.137, −0.032), (−0.460, +0.286). b₀ went from
  −0.030 to −0.166, and b₃ from +0.007 to +0.286.
  - Axial values a_j + b_j: −0.156, −0.149, −0.170, −0.174. Σ_j(a_j + b_j) = −0.648, again within the −0.61 to −0.68
    band of N58–N62.
- **Bookkeeping:** ℓ₂ 0.0322; max|c − c₀| 1.0e−4; min gap 0.1000 (floor D); no tracking failures (swap flag 0).
  Endpoint T ω = (1.082, 2.469, −3.111, −0.911, −0.711, −0.255).
- **Reading.**
  - Relaxing j = 0 and j = 3 lets b₂ fall from 0.076 to 0.032 with b₁ held near 0, so the j = 1/2 conflict is not
    strictly pairwise (H65 not supported, but not refuted by the bar).
  - The anisotropy is displaced into the unconstrained clusters (b₃ +0.29, b₀ −0.17), as in N62. Each cluster's
    axial value stays near −1/6.

## N67 (own idea): can one cluster's third-order cone be nulled isotropically at fixed c?
- **Why.**
  - F96, N62 and N65 show that b can be moved and shuffled between clusters while each axial value a_j + b_j
    returns near −1/6.
  - At N8end, cluster j = 1 has (a, b) = (+0.081, −0.209), so a is not locked at −1/6 there. The open question is
    whether (a_J, b_J) can reach (0, 0) together: a cone with vanishing third order in every direction, at fixed c.
- **Code.** e48 `N36_OBJ=abc` gives the residual (a_J, b_J, 40·(c − c₀)), with no rank cut. objval =
  max(|a_J|, |b_J|). Defaults are unchanged.
  - Check at the N60 endpoint (J = 1): residual (−0.1625, 0.0002, 0).
- **Run.** `N36_OBJ=abc N36_FLOOR=B N36_SUFFIX=_abc N36_MAXIT=80 e48 n36 1 +` from N8end → `n36_1+_B_abc.json`.
  This pins c at 0.1130 with a gap floor of 0.15. Start max(|a₁|, |b₁|) = 0.209.
- **H67 (the cone third order is locked away from zero):** best max(|a₁|, |b₁|) ≥ 0.10.
  - Refuted if ≤ 0.03. This would be significant (a near-null cone), so it needs a second adversarial review and an
    independent recompute of c₃ along z, [110] and [111] at the endpoint.
  - Graded in between.
  - Ending order: refuted → still falling at a budget, floor or trust-region ending (late rate ≥ ½ mid rate) →
    inconclusive → met → graded.
- **Reported:** the (a₁, b₁) path, the other clusters' (a_j, b_j) at the best point, max|c − c₀|, min gap, walls and
  tracking failures.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = 735fadbb208dfdcd0e8ba93a50cc7b4ce68117f8dbdf8c84bc5622e9d5e15289.
- **Review of N67 (fresh reviewer): not ready as written.** The code is correct and only extends the objective
  list; [111] residual of a + b/3 ≤ 1.4e−15; retraction move 1.6e−12.
  - **Start Jacobian (3×29):** singular values [2.087, 0.342, 0.0092], with **cos(∇a, ∇b) = −0.999**. At fixed c,
    |∇(a + b)| = 0.0135 and the min-norm step to (0, 0) is 9.7. A trust-region step of 1 only balances a against b.
  - Since max(|a|, |b|) ≥ |a + b|/2 and a + b is the axial lock, the original bar (≤ 0.03) was out of reach while
    "graded" was reachable at first order.
  - **Observation (logged, not a test):** at fixed c the axial value a + b is nearly stationary to first order on the
    family, while a and b separately move freely in opposition. This is the "frozen near −1/6" behaviour of F67.
- **Amendment adopted (before the run): N67 is restated as axial nulling at fixed c.**
  - **Objective.** `N36_OBJ=devc` (new) gives the residual (dev − 1/6, 40·(c − c₀)). dev = c₃/c + 1/6, so dev = 1/6
    is c₃ = 0 along z. Check at N8end, J = 1: residual (−0.1278, 0). The 'abc' objective is kept in the code but unused.
  - **Run.** `N36_OBJ=devc N36_FLOOR=B N36_SUFFIX=_devc N36_MAXIT=80 e48 n36 1 +` from N8end → `n36_1+_B_devc.json`.
    Start dev 0.039.
  - **H67′ (axial lock at fixed c):** best dev ≤ 0.10 means met.
  - **Refuted if dev ≥ 0.15.** That would be a near axial null at c 0.113. It is significant, so it needs an
    adversarial review, an independent c₃ recompute and the [111] check.
  - **Graded in between.** Same ending order as above.
  - **Reported per row:** a + b, a, b, ℓ₂ and dev. Also a post-hoc ω swap/continuity check on all four clusters, and
    [111] at the best point.
- **Frozen.** sha256 `e48_n36_37.py` = a39b0ea9d7455270524824987294b47c2dec35e77032cadaf69f51a58b910f69 (adds 'devc').

## N67 result (`n36_1+_B_devc.json`): H67′ **met**. At fixed c the axial value rises only 0.039 → 0.057, then stalls at the gap floor
- **dev path:** 0.0389 → 0.0478 (it 10) → 0.0550 (20) → 0.0565 (30) → **0.0566** (it 79; best = last).
  - From iteration 30 on, the gap sits at the 0.15 floor (0.1501) and δ collapses from 0.05 to 6e−6, with dev unchanged
    to 1e−4.
  - Status maxit 80; path 3.47. Path-quartile rates: mid 0.0027, late 0.0012 (ratio 0.46 < ½), so the run is not
    "still falling".
  - c held at 0.11304 (max |c − c₀| 4e−5). No tracking failures; largest per-step |Δω| over the T clusters 0.041.
- **Terms (start → end):** T1 0.1263 → 0.1254, T2 −0.0895 → −0.0709. The gain is entirely T2.
  - a + b: −0.128 → −0.110. a: +0.081 → −0.001. b: −0.209 → −0.109.
  - The descent moved the isotropic part a to about 0 and halved b, while a + b moved only 0.018.
- **[111] check at the endpoint** (all four clusters): y₁₁₁ = a + b/3 to ≤3e−15.
  - Cluster 1's band of c₃/s over directions is [a + b, a + b/3] = [−0.110, −0.037].
  - Other clusters (a, b): (−0.209, +0.057), (−0.050, −0.125), (−0.020, −0.157).
- **Reading.** H67′ is met: the axial value is nearly locked at fixed c (gain 0.018 against 0.128 needed for a null).
  The stall coincides with the 0.15 gap floor, so whether the lock is gap-set at fixed c is open (N68).

## N68 (own idea): is the fixed-c axial lock gap-set? (dose step of N67)
- **Run.** `N36_OBJ=devc N36_FLOOR=D N36_START=n8_n36_1+_B_devc_14.json N36_SUFFIX=_devc N36_MAXIT=80 e48 n36 1 +`
  → `n36_1+_D_devc.json`. This keeps c pinned at its start value (0.11304) and lowers the gap floor from 0.15 to 0.10.
  Start dev 0.0566.
- **H68 (not gap-set):** best dev ≤ 0.087, i.e. a gain ≤ 0.03 for a gap floor 0.05 lower.
  - Refuted if best dev ≥ 0.12.
  - Graded in between.
  - Same ending order as N67, with "still falling" meaning late rate ≥ ½ mid rate.
  - A refutation is not significant (it would mean only that the lock is floor-set), so a single review suffices.
- **Reported:** as for N67, plus the gap at the end and a [111] check.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = a39b0ea9d7455270524824987294b47c2dec35e77032cadaf69f51a58b910f69
  (unchanged from N67).

## N66 result (stage 2, `n36_0+_B_ballc_c20.json`): H66 **met**, within the linear band (best 0.099 at c 0.200)
- **max_j |b_j|:** 0.1585 (stage-2 start) → 0.156 (it 10) → 0.148 (20) → 0.123 (30) → **0.0992** (it 36).
  - It then drifts to 0.103, ending at 0.1025 (it 99). Steps are accepted on ℓ₂, not max.
  - Path-rate: mid −0.0090, late −0.0007, last 10 −0.0001. Stalled, not still falling.
  - Status maxit 100, path 10.2, no rejects in the tail. Min gap 0.151–0.16 (near the 0.15 floor).
- **Window and bookkeeping:** all 100 rows have |c − 0.20| ≤ 0.01 (max |c − c₀| 1.4e−4). No tracking failures; largest
  per-step |Δω| 0.075.
- **Best point (a_j, b_j, a_j + b_j):** (−0.077, −0.061, −0.139), (−0.147, −0.003, −0.151), (−0.083, −0.099, −0.183),
  (−0.196, +0.002, −0.194). Σ(a_j + b_j) = −0.666. j = 2 holds out again.
- **Classification:** never below 0.09, and not still falling, so H66 is **met** (isotropy degrades with c). 0.099 lies
  inside the 0.124 ± 0.03 band ("linear", at its low edge).
- **Three-point series** (floor B, c pinned): c 0.113 → 0.079 (N59); 0.200 → 0.099 (N66); 0.319 → 0.185 (N61,
  start-confounded).
  - The N66 point lies below the chord, so either the c effect is convex or part of N61's excess comes from its start.
    This cannot be separated with these runs (amendment 3).

## N69 (own idea): replicate F98 / N67 on a second cluster (j = 3)
- **Run.** `N36_OBJ=devc N36_FLOOR=B N36_SUFFIX=_devc N36_MAXIT=80 e48 n36 3 +` from N8end → `n36_3+_B_devc.json`.
  Cluster 3 starts at (a, b) = (−0.026, −0.140), so dev ≈ 0.000. c is pinned at 0.113, with gap floor 0.15.
- **H69 (axial freeze replicates):** dev gain ≤ 0.06.
  - Refuted if best dev ≥ 0.15. That would be a near axial null, which is significant and needs an adversarial
    review plus independent c₃ and [111] checks.
  - Graded in between. Same ending order as N67.
- **Also reported:** the start Jacobian of (a, b) along the family at fixed c (cos(∇a, ∇b) and |∇(a + b)|), the (a, b)
  path, the terms T1/T2, gaps, ω continuity and [111] at the endpoint.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = a39b0ea9d7455270524824987294b47c2dec35e77032cadaf69f51a58b910f69.
- **Review of N68 (fresh reviewer): ready with amendments.**
  - The sha matches. Seven gaps sit at 0.1501 (3, 4, 5, 7, 8, 14, 16); no other gap is below 0.19.
  - The 2×29 Jacobian has singular values (2.05, 0.0073). The fixed-c dev gradient is 0.0073 free and 1e−7 with the
    active gaps pinned, so the wall blocks the descent.
  - First-order estimate: gap 7 closes at 0.24 per unit step, so a 0.05 release allows a step of about 0.2, worth a
    gain of about 0.0015 (under 0.005).
- **Amendments adopted (before the run).**
  1. H68 is renamed "gap-released gain small". Prediction: first-order gain < 0.005.
  2. "Met" is tightened to best dev ≤ 0.075, a gain at most N67's whole gain. Refuted stays ≥ 0.12, graded between.
  3. Report the number of gaps below GAP + 2e−4, at the start and at the end.
  4. If max|c − c₀| > 1e−3, the run is void (or dev is reported corrected for c).
- **Review of N69 (fresh reviewer): ready with amendments.**
  - The sha matches. At the J = 3 start: (a, b) = (−0.026, −0.140), dev 3.7e−5.
  - With c projected out: |∇a| 0.021, |∇b| 0.020, |∇(a + b)| 0.0056, and cos(∇a, ∇b) = −0.965. The ratio
    |∇(a + b)|/|∇a| is 0.26, against 0.05 at J = 1.
  - Not a symmetry copy: the T ω are −2.438, −0.437, 1.457 and 2.291, and all four (a, b) differ. Nearest T cluster is
    0.83 away, against TOL 0.12.
- **Amendments adopted (before the run).**
  1. Prediction logged: a first-order gain of about 0.02. A "met" therefore shows little by itself.
  2. F98's trade claim (a and b moving opposite while a + b barely moves) replicates only if the path shows
     |Δa| and |Δb| ≫ |Δ(a + b)|. Its first-order version is already weaker at J = 3.
  3. Classify from dev_path by H69's bars, ignoring the code's `class` field. "Still falling" reads "still rising".

## N68 result (`n36_1+_D_devc.json`): H68 **met**. Lowering the gap floor 0.15 → 0.10 buys dev only +0.003 (prediction < 0.005)
- **dev path:** 0.0566 → 0.0592 (it 10) → 0.0597 (it 20) → **0.05971** (best at it 75), flat from about iteration 20.
- **Ending:** trust region collapsed at iteration 78 (path 0.84). The min gap is at the new floor (0.1001).
- **Gaps at the wall** (below GAP + 2e−4): 7 at the start (floor 0.15), 4 at the end (floor 0.10).
- **Bookkeeping:** max|c − c₀| 2.0e−4 (< 1e−3, so the run is valid). No tracking failures. [111] residual 1e−15.
- **Terms:** T2 −0.0709 → −0.0679 (the whole gain); T1 0.1254 → 0.1255. (a, b): (−0.001, −0.109) → (+0.008, −0.115).
- **Reading.** At fixed c the gap wall is what stops the descent at first order, but releasing 0.05 of it moves the
  axial value only 0.003, against 0.11 needed for a null. Together with F94 (c ≤ 1/3) and N67, the axial
  third-order lock at fixed c is neither c-set nor materially gap-set over gap 0.10–0.15. One cluster, one start.

## N70 (own idea): a fourth c point for joint isotropy (c = 0.26), to separate convexity from N61's start
- **Run.** Same two-stage protocol as N66, with C0 = 0.26.
  - Stage 1: `N36_OBJ=ballc N36_FLOOR=B N36_C0=0.26 N36_CSTOP=0.005 N36_SUFFIX=_c26s1 N36_MAXIT=100 e48 n36 0 +` from N8end.
  - Stage 2: `N36_OBJ=ballc N36_FLOOR=B N36_START=stop_c26s1.json N36_SUFFIX=_ballc_c26 N36_MAXIT=100 e48 n36 0 +`.
- **Predictions.**
  - The chord from N66 (0.099 at c 0.200) to N61 (0.185 at c 0.319) gives 0.143 at c 0.26.
  - The chord from N59 (0.079 at 0.113) to N66 gives 0.113 at c 0.26 (the "N61 is start-inflated" line).
- **H70 (N61 is start-inflated):** best stage-2 max|b| (rows with |c − 0.26| ≤ 0.01) ≤ 0.125.
  - Refuted (convex c effect) if ≥ 0.135. Graded between.
  - Same stall rules as N66 (still falling at a budget or floor ending → inconclusive). Inconclusive if stage 1
    misses the window.
- **Reported:** as N66.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = a39b0ea9d7455270524824987294b47c2dec35e77032cadaf69f51a58b910f69.
- **Review of N70 (fresh reviewer): OK with amendments.** The sha matches and both chords check out (0.1424 and
  0.1128). N66 stage 1 raised c by about 0.009 per iteration; the only known obstacle is the gap floor. Noise is about
  0.005, so the test only just separates the two chords.
- **Amendments adopted (before the run).**
  1. Bars are made symmetric about the chord midpoint 0.128: ≤ 0.122 met, ≥ 0.134 refuted, graded between.
  2. H70 is renamed "the N59–N66 line holds to c 0.26". Neither outcome establishes or excludes start inflation of
     N61, because convexity could set in above 0.26.
  3. Report the stage-1 stop max|b|, the stage-2 end value and the min gap.
  4. If the gap floor stalls stage 1 below c 0.255, the result is inconclusive; report the highest c reached.

## N69 result (`n36_3+_B_devc.json`): **inconclusive** (budget ending, still rising slowly). The trade claim does not replicate
- **dev path:** 0.0000 → 0.0018 (it 10) → 0.0059 (30) → 0.0095 (50) → 0.0122 (70) → **0.0136** (it 79; best = last).
  - Path-rate 0.00085 (mid) and 0.00077 (late), a ratio of 0.9 ≥ ½, so "still rising" at the maxit-80 ending (path 12.6).
  - The gain so far (0.014) is far below both the met bar (≤ 0.06 gain) and refutation (≥ 0.15). At this rate, reaching
    the met bar would take a further path of about 60.
- **Mechanism differs from J = 1.** The gain comes through T1 (0.134 → 0.152); T2 falls slightly (−0.136 → −0.140).
  - (a, b) wanders: (−0.026, −0.140) → (−0.004, −0.150). |Δa| 0.023, |Δb| 0.009 and |Δ(a + b)| 0.014, so not
    |Δa|, |Δb| ≫ |Δ(a + b)|. F98's trade does not replicate on this path (amendment 2).
- **Bookkeeping:** c held (max|c − c₀| 1.8e−4); gap at the 0.15 floor from iteration about 30; no tracking failures
  for J.
  - The logged T_omega list shows per-step jumps up to 5.2. These are consistent with ±π wrap/ordering of that list,
    not with J's tracking, which re-anchors on ω_J with TOL 0.12.
- **End (a_j, b_j):** (−0.212, +0.102), (−0.001, −0.116), (−0.075, −0.080), (−0.004, −0.150).
- **Reading.** On cluster 3 at fixed c the axial value moves slowly but steadily (0.0008 per unit path) and has not
  stalled. F98's first-order freeze and a/b trade are cluster-1-specific so far.

## N69b (continuation of N69 under its frozen bars)
- **Run.** `N36_OBJ=devc N36_FLOOR=B N36_START=n8_n36_3+_B_devc_14.json N36_SUFFIX=_devc_b N36_MAXIT=120 e48 n36 3 +`
  → `n36_3+_B_devc_b.json`. C0 is the N69 end c, 0.11298, against N69's c₀ 0.11304 (a 6e−5 shift).
- **Bars:** H69's, measured as total gain from N69's start (dev 0.0000): met ≤ 0.06; refuted ≥ 0.15; graded between.
  Still rising at the ending (late rate ≥ ½ mid) → inconclusive again.
- **Prediction:** at 0.0008 per unit path and about 0.16 path per iteration, dev ≈ 0.03 at the end.
- **Frozen (pending review):** sha256 as N69 (a39b0ea9…f69).
- **Review of N69b (fresh reviewer): ready with amendments.** The sha matches, start c is 0.11298, and ω₃ moves
  2.291 → 2.344 (within TOL). Predicted dev about 0.029.
- **Amendments adopted (before the run).**
  1. One classification only, for the combined 200 iterations, under N69's frozen bars. No further extension: if
     the result is inconclusive again, that is final.
  2. Pin with `N36_C0=0.11304` (N69's c₀). The void rule max|c − c₀| > 1e−3 applies.
  3. The trust-radius restart is logged: about 8 iterations and about 1.2 path to return to the cap.
  4. Stated up front: the prediction (about 0.03, still rising) is itself the inconclusive outcome, and refutation is
     out of reach. The main reported quantity is the late/mid rate ratio, i.e. whether the axial value stalls.
- **N70 stage 1 (log; not a result).** CSTOP at c = 0.25505 after 24 rows, at the edge of the ±0.005 stop window.
  - Stop max|b| 0.193. Stage 2 pins at 0.25505, inside the |c − 0.26| ≤ 0.01 scoring window.
  - Stage 2 was launched automatically at 05:26Z (`n36_0+_B_ballc_c26.log`).

## N69 + N69b combined result (200 iterations; `n36_3+_B_devc{,_b}.json`): H69 **met**. The axial freeze and the a/b trade replicate on cluster 3
- **dev:** 0.0000 → 0.0136 (it 80, end of N69) → 0.0163 (100) → 0.0182 (120) → **0.0183** (flat from about iteration
  130 to 200).
  - Combined path-rate: mid 0.00082, late 0.00032, ratio 0.40 < ½, so stalled.
  - The trust radius collapsed to 2e−5 at the 0.15 gap floor. Total gain 0.018 ≤ 0.06, so **met** (single
    classification, as committed).
- **Bookkeeping:** max|c − 0.11304| 1.9e−4 (valid); no tracking failures. The trust-radius restart was logged
  (δ 1e−3 → 0.2 within about 8 iterations).
- **Trade:** in the continuation, (a, b) went from (−0.004, −0.150) to (**−0.447, +0.299**) while a + b went from
  −0.153 to −0.148.
  - Combined: |Δa| 0.42 and |Δb| 0.44 against |Δ(a + b)| 0.018. Amendment 2's condition |Δa|, |Δb| ≫ |Δ(a + b)| holds.
  - T1 0.152 → 0.129 and T2 −0.140 → −0.113 also trade against each other.
- **Correction to the N69-only reading.** "The trade does not replicate" held only for the first 80 iterations. Over
  the combined run, cluster 3 shows the same pattern as cluster 1: large a/b motion, an axial value moving by ≤ 0.02,
  and a stall at the gap floor.

## N71 (own idea): F98 on a third cluster (j = 0), with the full budget up front
- **Run.** `N36_OBJ=devc N36_FLOOR=B N36_SUFFIX=_devc N36_MAXIT=200 e48 n36 0 +` from N8end → `n36_0+_B_devc.json`.
  Cluster 0 starts at (a, b) = (+0.086, −0.235), with a + b = −0.149 (dev ≈ 0.018). c is pinned at 0.113, with gap
  floor 0.15.
- **H71 (freeze replicates):** dev gain ≤ 0.06.
  - Refuted if best dev ≥ 0.15 (significant; adversarial review and independent checks).
  - Graded in between. Still rising at the ending (late/mid path-rate ≥ ½) → inconclusive, final (no extension).
- **Trade replicates** if |Δa| and |Δb| ≥ 5·|Δ(a + b)| over the run.
- **Reported:** as N69, plus the start first-order ratio |∇(a + b)|/|∇a| at fixed c.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = a39b0ea9d7455270524824987294b47c2dec35e77032cadaf69f51a58b910f69.
- **Review of N71 (fresh reviewer): ready with amendments; "met" is close to certain.**
  - At the J = 0 start, with ∇c projected out: |∇a| 0.117, |∇b| 0.114, |∇(a + b)| 0.0074, cos −0.998, ratio 0.063.
    That closely resembles J = 1, so the reviewer suggested J = 2.
- **Own pre-run check for J = 2 (N8end):** (a, b) = (−0.075, −0.091), dev ≈ 0.000. |∇a| 0.036, |∇b| 0.034,
  |∇(a + b)| 0.0030, cos −0.997, ratio 0.086.
  - First-order survey across all four T clusters at N8end and fixed c, ratio |∇(a + b)|/|∇a|: J0 0.063, J1 0.05,
    J2 0.086, J3 0.26, each with cos(∇a, ∇b) between −0.965 and −0.999.
- **Amendments adopted (before the run).**
  1. Run on **J = 2** instead: `N36_OBJ=devc N36_FLOOR=B N36_SUFFIX=_devc N36_MAXIT=200 e48 n36 2 +` →
     `n36_2+_B_devc.json`.
  2. Bars are stated as gain from the start dev: met ≤ 0.06; refuted at best dev ≥ 0.15 (stated as unreachable at
     first order); graded between. The code's `class` field is ignored.
  3. Prediction logged: gain about 0.02 (met), trade holds.
  4. Trade is measured from the start to the best point. Void rule max|c − c₀| > 1e−3.

## N70 result (stage 2, `n36_0+_B_ballc_c26.json`): **inconclusive by the registered stall rule**. Descriptively 0.146 at c 0.255, above the line
- **max_j |b_j|:** 0.193 (stage-1 stop / stage-2 start) → 0.176 (it 10) → 0.159 (20) → 0.147 (30) → 0.146 (50) →
  **0.14565** (best, it 65) → 0.1457 (end, it 99).
  - From iteration 50 the min gap sits at the 0.15 floor and δ collapses to 2e−5. The change over iterations 50–99
    is 3e−4.
- **Stall rule as registered (path-rate):** mid −0.0024 and late −0.0028 per unit path, a ratio of 1.14 ≥ ½, so
  "still falling" at a budget ending gives **inconclusive**.
  - **Method note:** after the trust region collapses, the late path increments are about 1e−4. The path-rate then
    divides two tiny numbers and no longer measures progress. By iteration window the run is flat.
  - The verdict stays inconclusive as registered. Future stall rules should use an absolute change over an iteration
    window.
- **Bookkeeping:** all rows within |c − 0.26| ≤ 0.01 (c 0.2550, max|c − c₀| 1.6e−4); min gap 0.1500; no tracking
  failures.
- **Best point (a_j, b_j, a_j + b_j):** (−0.095, −0.045, −0.140), (−0.153, +0.007, −0.146), (−0.034, −0.146, −0.179),
  (−0.171, −0.014, −0.185). Σ(a_j + b_j) = −0.650. j = 2 holds out again.
- **Descriptive reading (not a test outcome).** 0.146 is above both chords (0.113 low, 0.143 high) and above the
  refutation bar (0.134). The c series 0.079 / 0.099 / 0.146 / 0.185 at c 0.113 / 0.200 / 0.255 / 0.319 looks convex
  rather than start-inflated at 0.319. Only the N66 point has a registered test outcome.

## N72 (own idea): does the F98 axial freeze hold at another c? (c = 0.1995, cluster 1)
- **Run.** `N36_OBJ=devc N36_FLOOR=B N36_START=stop_c20s1.json N36_SUFFIX=_devc_c20 N36_MAXIT=200 e48 n36 1 +` →
  `n36_1+_B_devc_c20.json`. This starts from the N66 stage-1 stop, with c pinned at 0.1995 and gap floor 0.15.
- **H72 (freeze holds at c 0.20):** dev gain ≤ 0.06.
  - Refuted if best dev ≥ 0.15 (significant: adversarial review and independent checks).
  - Graded in between.
  - **Stall rule (new, per the N70 method note):** "still rising" means dev rose by > 0.002 over the last 40
    iterations. Still rising at a budget or floor ending → inconclusive, final.
- **Trade** replicates if |Δa| and |Δb| ≥ 5·|Δ(a + b)| from the start to the best point.
- **Also reported:** the start first-order ratio |∇(a + b)|/|∇a| and cos(∇a, ∇b) at fixed c; T1/T2; gaps; void rule
  max|c − c₀| > 1e−3.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = a39b0ea9d7455270524824987294b47c2dec35e77032cadaf69f51a58b910f69.
- **Review of N72 (fresh reviewer): ready with amendments; "met" close to certain.**
  - Start J = 1: (a, b) = (−0.064, −0.057), dev 0.0453, c 0.19951, min gap 0.1615.
  - With ∇c projected out: |∇a| 0.166, |∇b| 0.155, |∇(a + b)| 0.0147, ratio 0.089, cos −0.998.
  - Same physical cluster (ω 5.847 → 5.872; the order of all four is kept). Refutation needs a 0.105 gain, which is
    unreachable at first order.
- **Amendments adopted (before the run).**
  1. Ending order: refuted → still rising → inconclusive → met → graded.
  2. The stall rule is measured on best-so-far dev, at the ending against 40 iterations earlier.
  3. Prediction logged: gain about 0.02, met.
  4. The start was produced by ballc (shrunken max|b_j|), so it is not generic. Comparison with N67 is descriptive only.

## N56r result (reproduction): **exact replication**; independent endpoint check passes except the retraction tolerance
- **Replication:** the accepted (norm_rt, c) sequences of `n36_1+_E_x_run2.log` and the N56 log agree at all 100
  iterations to 0.0 (bitwise). N56's recovered numbers stand. Endpoint `n8_n36_1+_E_x_14.json`, status maxit.
- **e49 eigenphase check, run at the run's floor E** (gap 0.10, CMIN 0.10; output `n56r_verify.json`).
  - c = 0.33333331 (1/3 − 2.4e−8). Slopes are (0, 0, c, c, c, c) to 1e−14.
  - Direct eigenphase fit of c₃ matches e38 to 4.1e−8; dev 0.072579 (fit) against 0.072579 (closed form).
  - U1 9e−13, t2 2e−15, min gap 0.1001 ≥ 0.10. Band and tracking OK.
  - T0 0.018519 (= 1/54 − 3e−9), T1 0.1271, T2 −0.0730.
- **One check fails:** the retraction move is 2.0e−8 against e49's 1e−9 tolerance, so `checks_ok` is False. This is
  plausibly ill-conditioning at the c = 1/3 bound. All residual and eigenphase checks pass.
- **Disclosure:** e49 hard-codes gap 0.15. The first call used that floor and reported a retraction move of 0.64
  (moving to satisfy 0.15). It was rerun with floor E set; the n42.json output of N42 was backed up and restored
  unchanged.
- **Reading.** F94's c ≤ 1/3 ceiling on the + side (N56) is independently confirmed: the endpoint sits on the bound
  with dev 0.0726, and T0 is at its 1/54 cap.

## N73 (own idea): start-dependence of the joint isotropy floor at fixed c (c = 0.20 from the N61 endpoint)
- **Why.** The c series (N59/N66/N70/N61) mixes c with start. N61 started from a deep − endpoint. Bringing N61's
  endpoint down to c 0.20 and repeating N66's stage 2 compares two different starts at the same c.
- **Run (two-stage, as N66).**
  - Stage 1: `N36_OBJ=ballc N36_FLOOR=B N36_START=n8_n36_0+_B_ballc_L_14.json N36_C0=0.20 N36_CSTOP=0.005
    N36_SUFFIX=_c20L N36_MAXIT=100 e48 n36 0 +`. Stage 1 starts at c 0.319.
  - Stage 2: `N36_OBJ=ballc N36_FLOOR=B N36_START=stop_c20L.json N36_SUFFIX=_ballc_c20L N36_MAXIT=100 e48 n36 0 +`.
- **H73 (start-independent floor):** best stage-2 max|b| (|c − 0.20| ≤ 0.01) is within 0.015 of N66's 0.099.
  - Refuted (start-dependent) if it differs by ≥ 0.03. Graded between.
  - Stall rule (window): still falling if best-so-far max|b| fell by > 0.002 over the last 40 iterations →
    inconclusive.
  - Inconclusive if stage 1 misses the window.
- **Reported:** as N66; also whether the J = 0 cluster index is the same physical cluster as in N66 (by ω).
- **Frozen (pending review):** sha256 `e48_n36_37.py` = a39b0ea9d7455270524824987294b47c2dec35e77032cadaf69f51a58b910f69.
- **Review of N73 (fresh reviewer): approve with amendments.** Bars are fair (0.015 ≈ 3× noise).
  - Start: c 0.3193, max|b| 0.195 (j = 2), min gap 0.150 with 8 gaps < 0.16.
  - c can go down: the c gradient is 0.0182 of 0.0188 with the near-floor gaps held, but it is slow (|∇c| 0.019
    against 0.041–0.052 for N66).
  - T ω are (−2.231, −0.148, 1.343, 2.649) against N66's start (−2.438, −0.437, 1.457, 2.291): same ascending order,
    but J = 0 differs by 0.24 > TOL.
- **Amendments adopted (before the run).**
  1. Stage-1 MAXIT is 200. Missing the window remains inconclusive.
  2. If stage 2 ends before 40 iterations, the stall rule applies to the whole run.
  3. Report all four ω at the stage-2 start against `stop_c20s1.json`. Rank match is not identity.
  4. Report stage-1 max|b| at the stop.
- **N73 stage 1 (log; not a result).** CSTOP at c = 0.20350 after 25 rows (fast, despite the predicted slow descent).
  - Stop b = (−0.196, −0.137, −0.215, **+0.381**), so max|b| 0.381: the transit moved anisotropy into j = 3.
  - Stage 2 was launched automatically at 06:37Z (`n36_0+_B_ballc_c20L.log`). The ω comparison follows below.
  - **ω at the stage-2 start (amendment 3):** stop_c20L (−2.534, 0.271, 1.210, 2.628) against N66's stop_c20s1
    (−2.469, −0.412, 1.517, 2.248). Same ascending order, but clusters 1–3 differ by 0.31–0.68 rad. This is a
    genuinely different point on the family, not a relabelling.

## N71 result (J = 2, `n36_2+_B_devc.json`): H71 **met**, and the trade replicates. F98 now holds on three clusters
- **dev:** 0.0008 → 0.0060 (it 20) → 0.0105 (40) → **0.01114** (best, it 100); flat from about iteration 55.
  - Trust region collapsed at iteration 127 (path 6.88) at the 0.15 gap floor.
  - The best-so-far rise over the last 40 iterations is 2.6e−7 (not rising). The gain of 0.0104 ≤ 0.06 gives **met**,
    matching the logged prediction of about 0.02.
- **Trade (start → best):** |Δa| 0.100 and |Δb| 0.111 against |Δ(a + b)| 0.0104, a ratio of about 10 ≥ 5, so the trade
  replicates. (a, b) went (−0.075, −0.091) → (−0.175, +0.020).
  - T1 0.164 → 0.196 and T2 −0.165 → −0.187 also trade.
- **Bookkeeping:** max|c − c₀| 1.2e−4; no tracking failures.

## N74 (own idea): F98 on the fourth cluster (j = 0), completing the set
- **Run.** `N36_OBJ=devc N36_FLOOR=B N36_SUFFIX=_devc N36_MAXIT=200 e48 n36 0 +` from N8end → `n36_0+_B_devc.json`.
  Start (a, b) = (+0.086, −0.235), dev 0.0177; first-order ratio 0.063, cos −0.998 (N71 review).
- **H74:** gain ≤ 0.06 is met; best dev ≥ 0.15 is refuted (significant); graded between.
  - Stall rule on best-so-far dev: still rising if it rose > 0.002 over the last 40 iterations → inconclusive, final.
  - Ending order: refuted → still rising → met → graded.
- **Trade:** replicates if |Δa| and |Δb| ≥ 5·|Δ(a + b)| from start to best. Void rule max|c − c₀| > 1e−3.
- **Prediction:** gain about 0.02 (met), trade holds. Refutation is unreachable at first order.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = a39b0ea9d7455270524824987294b47c2dec35e77032cadaf69f51a58b910f69.
- **Review of N74 (fresh reviewer): ready with amendments (confirmatory replication).**
  - The sha matches. J0's nearest other T cluster is 1.55 rad away (the 0.25 neighbour is non-T and excluded by
    label), so tracking is safe.
- **Amendments adopted (before the run).**
  1. Ending order refuted → still rising → inconclusive → met → graded. The code's `class` field is ignored.
  2. Report T1/T2, gaps, the start first-order ratio and cos, tracking failures and ω drift. Also report whether the
     stall is set by the gap floor or by trust-region collapse.
  3. The F98 4-cluster summary gets a per-cluster table: gain, trade ratio, first-order ratio and the other clusters'
     (a, b) at the best point. It must state that J3's 0.26 ratio still froze, so the first-order ratio does not
     predict gain size.

## N72 result (J = 1 at c 0.1995, `n36_1+_B_devc_c20.json`): H72 **met** (gain 0.019); the trade does **not** replicate from this start
- **dev:** 0.0453 → 0.0575 (it 20) → 0.0581 (it 80, a first floor stall) → 0.0645 (it 120, after a second wall
  release) → **0.06466** (best, it 199).
  - The best-so-far rise over the last 40 iterations is 7e−6, so not rising. Maxit 200, path 8.20; δ fell to 2e−5 at
    the 0.15 gap floor. Gain 0.019 ≤ 0.06, so met, as predicted (about 0.02).
- **Trade (start → best):** |Δa| 0.030 and |Δb| 0.011 against |Δ(a + b)| 0.019. The ratio is below 5, so **not
  replicated**.
  - Per amendment 4 the start was ballc-shrunk (|b| 0.057), so this is descriptive only. The freeze held, but a and b
    did not swing widely here.
- **Terms:** T1 0.126 → 0.150, T2 −0.087 → −0.092. max|c − c₀| 8e−5; no tracking failures.
- **Reading.** The axial freeze at fixed c also holds at c 0.20 (gain 0.019 against 0.12 needed for a null). The large
  a/b trade is start-dependent; it appears when |b| starts large (N67, N69b, N71).

## N75 (own idea): the F98 freeze at a third c (c = 0.255, cluster 1)
- **Run.** `N36_OBJ=devc N36_FLOOR=B N36_START=stop_c26s1.json N36_SUFFIX=_devc_c26 N36_MAXIT=200 e48 n36 1 +` →
  `n36_1+_B_devc_c26.json`. This starts from the N70 stage-1 stop, with c pinned at 0.2550.
- **H75:** gain ≤ 0.06 is met; best dev ≥ 0.15 is refuted (significant); graded between.
  - Stall rule on best-so-far dev (> 0.002 over the last 40 iterations → still rising → inconclusive, final).
  - Ending order: refuted → still rising → inconclusive → met → graded. `class` is ignored.
- **Reported:** as N72 (T1/T2, gaps, start first-order ratio and cos, ω drift, stall cause, trade ratio). The start
  came from ballc transit, so trade comparisons are descriptive.
- **Prediction:** gain about 0.02 (met).
- **Frozen (pending review):** sha256 `e48_n36_37.py` = a39b0ea9d7455270524824987294b47c2dec35e77032cadaf69f51a58b910f69.
- **Review of N75 (fresh reviewer): ready with amendments; "met" close to certain.**
  - Start J = 1: (a, b) = (−0.091, −0.024), dev 0.0516, c 0.25505. Gaps 0.157, 0.170, 0.186.
  - With ∇c projected out: ratio 0.097, cos −0.998, |∇dev| 0.0157. Refutation needs a 0.098 gain.
  - Same cluster: ω 5.847 → 5.872 → 5.907, with the order kept.
- **Amendments adopted (before the run).**
  1. Void rule max|c − c₀| > 1e−3. Trade criterion |Δa|, |Δb| ≥ 5·|Δ(a + b)|, start to best (descriptive).
  2. Start values logged above.
  3. The 0.15 floor will bind early (start min gap 0.157). Report the floor-stall iteration, and label a "met" as
     floor-limited.

## N73 result (stage 2, `n36_0+_B_ballc_c20L.json`): H73 **met**. The joint isotropy floor at c 0.20 is start-independent (0.107 vs 0.099)
- **max_j |b_j|:** 0.381 (stage-2 start) → 0.221 (it 10) → 0.163 (20) → **0.1067** (best, it 26) → 0.115 (it 30
  onward, flat).
  - Trust region collapsed at iteration 97 (path 7.02) at the 0.15 gap floor. The best-so-far fall over the last 40
    iterations is 0, so not falling.
- **Comparison:** |0.1067 − 0.099| = 0.008 ≤ 0.015, so **met**. Two genuinely different family points (ω differ by
  0.3–0.7 rad) reach the same joint floor at c ≈ 0.20, within the noise.
- **Bookkeeping:** all rows within |c − 0.20| ≤ 0.01 (c 0.2035; max|c − c₀| 1.5e−3; N73 has no void rule). No
  tracking failures. Stage-1 stop max|b| 0.381 (amendment 4).
- **Best point (a_j, b_j, a_j + b_j):** (−0.046, −0.103, −0.149), (−0.194, +0.042, −0.152), (−0.070, −0.107, −0.177),
  (−0.164, −0.013, −0.177). Σ(a_j + b_j) = −0.655.
- **Reading.** At c 0.20 the joint floor does not depend on the start. Together with N70's descriptive 0.146 at c
  0.255, this favours a genuine convex c effect over start inflation for N61's 0.185 at c 0.319. N61 itself is not
  re-tested.

## N76 (own idea): start-dependence at c 0.319 (N8end brought up to N61's c)
- **Run (two-stage, as N66).**
  - Stage 1: `N36_OBJ=ballc N36_FLOOR=B N36_C0=0.3193 N36_CSTOP=0.005 N36_SUFFIX=_c32s1 N36_MAXIT=200 e48 n36 0 +`
    from N8end.
  - Stage 2: `N36_OBJ=ballc N36_FLOOR=B N36_START=stop_c32s1.json N36_SUFFIX=_ballc_c32 N36_MAXIT=100 e48 n36 0 +`.
- **H76 (start-independent at high c):** best stage-2 max|b| (|c − 0.319| ≤ 0.01) is within 0.015 of N61's 0.185.
  - Refuted (start-dependent) if it differs by ≥ 0.03. Graded between.
  - Stall rule on best-so-far max|b| (fell > 0.002 over the last 40 iterations → inconclusive; whole run if < 40).
  - Inconclusive if stage 1 misses the window.
- **Reported:** as N73 (stage-1 stop max|b|, ω at the stage-2 start against N61's endpoint, best (a_j, b_j), Σ,
  gaps, max|c − c₀|).
- **Frozen (pending review):** sha256 `e48_n36_37.py` = a39b0ea9d7455270524824987294b47c2dec35e77032cadaf69f51a58b910f69.
- **Review of N76 (fresh reviewer): approve with amendments.** The window is reachable: N70's steps shrank to about
  0.006 per row near the target, and the F94 bound is 0.009 above the window. The 0.015 bar is 2–3× noise.
- **Amendments adopted (before the run).**
  1. `N36_CSTOP=0.002`, so stage 2 pins within 0.002 of 0.3193. c₀ is reported.
  2. Direction is registered.
     - A result ≥ 0.03 **below** N61 reads "N61 start-inflated or unconverged" (N61 had 100 iterations from a
       gap-floor start).
     - A result ≥ 0.03 **above** N61 reads "start-dependent, N8end path worse".
  3. If stage 1 stalls, report the highest c; missing the window is inconclusive.
- **N76 stage 1 (log; not a result).** CSTOP at c = 0.31806 after 41 rows; c₀ for stage 2 is 0.31806, 0.0013 below
  0.3193.
  - Stop b = (−0.066, −0.028, −0.227, −0.233), so max|b| 0.233.
  - ω at the stage-2 start (−2.453, −0.329, 1.590, 2.252) against N61's endpoint (−2.231, −0.148, 1.343, 2.649):
    same order, but differing by 0.18–0.40 rad, so a different family point.
  - Stage 2 was launched automatically at 07:39Z (`n36_0+_B_ballc_c32.log`).
- **N76 stage 2, first launch: preflight (a) failed (disclosed; no stage-2 iteration ran).**
  - The retraction move at the stop point was 3.0e−10 against e32's 1e−10 tolerance. Earlier stage-2 starts had
    7e−12 to 9e−11.
  - Repeated retraction converges only linearly here (factor about 0.62 per call: 3.0e−10, 1.8e−10, 1.1e−10, …). This
    is consistent with the ill-conditioning seen near the c ≤ 1/3 bound (N56r).
  - **Fix**, following the established `_r` precedent (N40b amendment) and made before any stage-2 result: the stop
    point is retracted to convergence (9 calls; total move 7.7e−10; Δc 2e−12; next move 4e−12) and saved as
    `stop_c32s1_r.json`. e32 is not loosened.
  - Stage 2 is relaunched from that file with the same settings. The failed outputs are kept as `*_preflightfail*`.

## N75 result (J = 1 at c 0.2551, `n36_1+_B_devc_c26.json`): H75 **met (floor-limited)**. The freeze holds at a third c
- **dev:** 0.0516 → 0.0597 (it 10) → 0.0615 (it 20) → **0.06170** (best, it 131).
  - The 0.15 gap floor binds from iteration 8. Trust region collapsed at iteration 138 (path 2.30).
  - Best-so-far rise over the last 40 iterations is 1.1e−6, so not rising. Gain 0.010 ≤ 0.06, **met** (floor-limited,
    amendment 3), against a predicted ~0.02.
- **Trade (start → best):** |Δa| 0.042, |Δb| 0.032, |Δ(a + b)| 0.010; ratio about 3–4 < 5. Descriptive: partial trade
  from a ballc-transit start.
- **Terms:** T1 0.126 → 0.130, T2 −0.085 → −0.079. max|c − c₀| 7e−5 (valid); no tracking failures; T ω drift ≤ 0.22.
- **Freeze c-series (cluster 1, fixed c, gap 0.15):** gain 0.018 at c 0.113 (N67), 0.019 at c 0.200 (N72), 0.010 at
  c 0.255 (N75). The gains needed for an axial null were 0.11–0.12.

## N77 (own idea): is the fixed-c axial freeze one-sided? (− direction at fixed c, cluster 1)
- **Why.** At fixed c the + side moves only 0.01–0.02 (F98; N67, N72, N75). With c free, the − side drifts to dev
  about −0.15 to −0.20 (F90, F93), but c moved along. If the − side also moves freely at fixed c, the freeze is a
  one-sided (upper) bound, which bears on the F67 proof.
- **Code.** e48 env `N36_DTARGET` (default +1/6, unchanged) sets the 'devc' target. Check at N8end, J = 1, with
  target −0.2: residual (0.2389, 0).
- **Run.** `N36_OBJ=devc N36_DTARGET=-0.2 N36_FLOOR=B N36_SUFFIX=_devcm N36_MAXIT=200 e48 n36 1 +` from N8end →
  `n36_1+_B_devcm.json`. Start dev 0.0389, c pinned at 0.1130.
- **H77 (one-sided):** the − gain Δ = dev_start − min dev ≥ 0.06 is met.
  - Refuted (symmetric freeze) if Δ ≤ 0.03. Graded between.
  - Stall rule on best-so-far (min) dev: still falling if it fell by > 0.002 over the last 40 iterations →
    inconclusive.
  - Void if max|c − c₀| > 1e−3.
- **Reported:** dev path, T1/T2 (which term carries the move), (a, b) path, gaps and stall cause, tracking, ω drift.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N77 (fresh reviewer): sound, go with amendments.**
  - Fixed-c |∇dev| is 0.0135. A ±0.05 step gives Δdev ±0.0007, and min gap 0.236 either way, so no wall is active
    in either direction at the start.
- **Amendments adopted (before the run).**
  1. "Why" corrected: the −0.15 to −0.20 drift was on other clusters. For this cluster (F98's j = 1, F90's "2") the
     c-free − runs reached dev −0.089 (n36_1−_B) and −0.107 (F90, at the CMIN floor), with c falling to 0.06–0.07.
     The old − drift is c-confounded.
  2. First-order prediction stated: symmetric, both sides about 0.02, so refutation is expected. Only nonlinearity
     or walls can make it one-sided.
  3. Also report Δ at iteration 80 and at path 3.47, matching the N67 + run.
  4. The "+" in the command and filename is inert under 'devc'.

## N74 result (J = 0, `n36_0+_B_devc.json`): H74 **graded** (gain 0.065, just above the 0.06 met bar). No trade
- **dev:** 0.0177 → 0.041 (it 20) → 0.053 (40) → 0.071 (60) → 0.074 (100) → 0.080 (120) → **0.08250** (best,
  it 183).
  - Trust region collapsed at iteration 186 (path 19.9, the longest of the F98 runs), with the gap at the 0.15 floor
    from iteration about 35.
  - Best-so-far rise over the last 40 iterations is 3.5e−6, so not rising.
  - Gain 0.0648: above the met bar (0.06), well below refutation (dev ≥ 0.15), so **graded**. The prediction (about
    0.02) was too low.
  - The axial c₃/c went from −0.149 to −0.084, 44% of the way to a null.
- **Trade (start → best):** |Δa| 0.037, |Δb| 0.102, |Δ(a + b)| 0.065, so not replicated (needs ≥ 5×). Both terms
  contributed: T1 0.145 → 0.192, T2 −0.130 → −0.111.
- **Other clusters at the best point** (a_j, b_j): (+0.229, −0.366), (+0.268, −0.427), (**−0.891, +0.739**). Large
  displacement into j = 3.
- **Bookkeeping:** max|c − c₀| 2.4e−4 (valid); no tracking failures for J. The T ω list drifts up to about 1.2 rad
  (one entry 5.1, consistent with ±π wrap).
- **Per-cluster summary at N8end, c 0.113, gap 0.15** (amendment 3):

  | Cluster | Gain | First-order ratio | Trade (≥ 5×) | Verdict |
  |---|---|---|---|---|
  | J0 | 0.065 | 0.063 | no | graded |
  | J1 (N67) | 0.018 | 0.05 | yes | met |
  | J2 (N71) | 0.010 | 0.086 | yes | met |
  | J3 (N69 + N69b) | 0.018 | 0.26 | yes | met |

  The first-order ratio does not predict the gain: J3 (0.26) froze while J0 (0.063) moved most.
- **Reading.** No cluster approaches an axial null at fixed c (gains 0.010–0.065 against 0.15–0.17 needed). The hard
  freeze and the a/b trade hold on three clusters. Cluster 0 moves further over a long path, displacing anisotropy
  into j = 3.

## N78 (own idea): is cluster 0's larger fixed-c move gap-limited? (dose step of N74, as N68 was of N67)
- **Run.** `N36_OBJ=devc N36_FLOOR=D N36_START=n8_n36_0+_B_devc_14.json N36_SUFFIX=_devc N36_MAXIT=200 e48 n36 0 +`
  → `n36_0+_D_devc.json`. c is pinned at the N74 end (0.11304). Gap floor 0.10, start dev 0.0825.
- **H78 (not gap-set):** extra gain ≤ 0.02 (best dev ≤ 0.1025) is met.
  - Refuted if best dev ≥ 0.15 (axial null within reach at gap 0.10). That is significant: adversarial review plus
    independent checks.
  - Graded between.
  - Stall rule on best-so-far (> 0.002 over the last 40 iterations → inconclusive). Void if max|c − c₀| > 1e−3.
- **Reported:** gaps at the wall (count below GAP + 2e−4 at start and end), T1/T2, (a, b), other clusters, tracking.
- **Prediction:** small extra gain (N68 gave +0.003), so met.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255
  (the N36_DTARGET default leaves 'devc' unchanged).
- **Review of N78 (fresh reviewer): ready with amendments.**
  - The sha matches, and 'devc' with DTARGET unset behaves as under a39b0ea9.
  - Start: dev 0.08250, c 0.113039, 10 gaps below 0.1502. The fixed-c dev gradient is 0.0120 free and 8e−9 with the
    active gaps pinned. All 10 KKT multipliers are positive, so the wall binds.
  - Nearest T cluster is 1.28 rad away.
- **Amendments adopted (before the run).**
  1. Classify from dev_path in the order refuted → still rising → inconclusive → met → graded. The `class` field is
     ignored.
  2. First-order prediction logged: extra gain about 0.002–0.007 (0.0016 along the free direction, about 0.0074 from
     the multipliers).
  3. Report tracking failures and J0's nearest-neighbour ω separation at the end.

## N76 result (stage 2 from the retracted stop, `n36_0+_B_ballc_c32.json`): H76 **met**. The high-c floor is start-independent (0.173 vs N61's 0.185)
- **max_j |b_j|:** 0.233 (start) → 0.200 (it 10) → **0.1734** (best, it 18) → 0.181 (30) → 0.1907 (it 40 to the end).
  - Trust region collapsed at iteration 82 at the 0.15 gap floor. Best-so-far fall over the last 40 iterations is 0,
    so not falling.
- **Comparison:** |0.1734 − 0.185| = 0.012 ≤ 0.015, so **met**. The difference is within the bar, so neither
  registered direction reading (N61 inflated or unconverged; N8end path worse) applies.
- **Bookkeeping:** all rows have |c − 0.3193| ≤ 0.01 (c₀ 0.3181; max|c − c₀| 3.8e−4); no tracking failures.
- **Best point (a_j, b_j, a_j + b_j):** (−0.061, −0.062, −0.123), (−0.111, −0.006, −0.117), (−0.003, −0.173, −0.176),
  (−0.007, −0.172, −0.178). Σ(a_j + b_j) = −0.594, the lowest of the series and just outside −0.61 to −0.68 (the
  c²/6 terms are larger here).
- **Reading.** Start-independence now holds at c 0.20 (N73) and c 0.32 (N76).
  - The joint isotropy floor is a function of c: 0.079 / 0.099–0.107 / 0.146 / 0.173–0.185 at c 0.113 / 0.20 /
    0.255 / 0.32, rising convexly.
  - N61's value was not start-inflated.

## N79 (own idea): low-c end of the joint isotropy floor (c = 0.07)
- **Run (two-stage).**
  - Stage 1: `N36_OBJ=ballc N36_FLOOR=B N36_C0=0.07 N36_CSTOP=0.002 N36_SUFFIX=_c07s1 N36_MAXIT=200 e48 n36 0 +` from
    N8end.
  - Stage 2: `N36_OBJ=ballc N36_FLOOR=B N36_START=stop_c07s1[_r].json N36_SUFFIX=_ballc_c07 N36_MAXIT=100 e48 n36 0 +`.
    The `_r` (retract-to-convergence) step applies if the preflight fails, as in N76.
- **H79 (the floor keeps falling at low c):** best stage-2 max|b| (|c − 0.07| ≤ 0.01) ≤ 0.065.
  - Refuted (the floor saturates at low c) if ≥ 0.080, i.e. no better than at c 0.113. Graded between.
  - Stall rule on best-so-far (fell > 0.002 over the last 40 iterations → inconclusive).
  - Inconclusive if stage 1 misses the window. CMIN 0.06 is close; report whether c hits CMIN.
- **Reported:** as N76.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N79 (fresh reviewer): freeze with amendments.**
  - The sha matches. `accept_ok` rejects c < CMIN as a hard condition, so the effective window is [0.06, 0.08].
  - N58's path passed through c 0.072 and 0.065 at floor B, so c 0.07 is reachable.
- **Amendments adopted (before the run).**
  1. Prediction: the convex extrapolation gives about 0.07, inside the graded band. "Met" needs a drop of about 2×
     noise.
  2. Gap-floor confound: N58 rows near c 0.07 had min gap 0.151–0.154. Report whether the floor binds, and label a
     floor-limited result.
  3. Fixed rule: stage 2 always starts from `stop_c07s1_r.json`, the stop point retracted to convergence (next move
     < 1e−11) at floor B, whatever the preflight would say.
  4. N58's c-free values near c 0.07 (0.102–0.107) are not comparable and are not used.
- **Tooling:** the retract-to-convergence step is `experiments/e52_retract_stop.py`, committed as run. The launcher
  invoked an identical scratch copy.
- **N79 stage 1 (log; not a result).** CSTOP at c = 0.07188 after 12 rows. Stop b = (−0.334, −0.279, −0.065, −0.147),
  so max|b| 0.334 (b grew in transit).
- **Implementation error (logged).** The automatic launcher ran the scratch copy of the retract helper. That copy
  resolved OUT relative to its own directory, raised FileNotFoundError, and stage 2 did not start.
  - Fix: the committed `experiments/e52_retract_stop.py` was run by hand. It took 2 calls (last move 7.9e−13, total
    1.8e−11, Δc −4e−13).
  - Stage 2 was launched at about 08:33Z with preflight a_ok True (move 4e−14). About 2 minutes of core time were lost;
    no result is affected.

## N77 result (`n36_1+_B_devcm.json`): H77 **met (provisional, pending adversarial review)**. The fixed-c freeze is one-sided
- **dev:** 0.0388 → 0.027 (it 10) → −0.026 (20) → −0.077 (30) → −0.102 (40) → −0.166 (60) → **−0.17248** (best,
  it 123).
  - Trust region collapsed at iteration 125 (path 10.5) at the 0.15 gap floor. Best-so-far fall over the last 40
    iterations is 2.2e−5, so not falling.
  - **Δ = 0.211 ≥ 0.06: met.** The logged first-order prediction (symmetric, refuted) was wrong.
- **Matched comparisons with the + run (N67, same start and cluster):**
  - Δ at iteration 80: − side 0.211 against + side 0.018.
  - Δ at path 3.47: − side 0.091 against + side 0.018.
- **Mechanism:** T2 carries the move (−0.090 → −0.332), while T1 rises (0.126 → 0.157) and T0 is fixed (c pinned).
  (a, b) swings wildly in transit ((−0.75, +0.50) at it 30–40), then settles at (−0.133, −0.207). c₃/c goes from −0.128
  to −0.339.
- **Bookkeeping:** max|c − c₀| 7.9e−4 (< 1e−3, valid). No tracking failures for J. The T ω list shows per-step jumps
  up to 4.6 (wrap/ordering in the listing; J itself is re-anchored with TOL 0.12).
- **Independent check** (e49 eigenphase fit at the endpoint, floor B; `n77_verify.json`): checks_ok **True**.
  - Retraction move 0, U1 1.6e−15, t2 8e−16, min gap 0.1501, c 0.113039.
  - Direct fit dev −0.172485 (k ≤ 0.01) and −0.172485 (k ≤ 0.005) against the closed form −0.172485. c₃ agrees with
    e38 to 3.6e−8. Band and tracking OK.
- **Other clusters at the best point (a_j, b_j):** (−0.108, −0.173), (−0.069, −0.163), (−0.660, +0.425).
- **Reading (provisional).** At fixed c and the same gap floor, the axial third order of this cluster can be pushed
  down by 0.21 (T2 grows more negative) but up by only 0.02. The freeze is an upper bound, not a stationarity of the
  axial value.
  - This reframes F98: the + side's resistance is directional (nonlinear or wall-mediated), since first order is
    symmetric.
  - One cluster, one start. An adversarial review follows.

## N80 (replication of N77 on cluster 2)
- **Run.** `N36_OBJ=devc N36_DTARGET=-0.2 N36_FLOOR=B N36_SUFFIX=_devcm N36_MAXIT=200 e48 n36 2 +` from N8end →
  `n36_2+_B_devcm.json`. Start dev about 0.0008, c pinned at 0.113, gap 0.15. The + comparator is N71 (gain 0.010).
- **H80 (one-sided, replicates):** Δ = dev_start − min dev ≥ 0.06 is met.
  - Refuted (symmetric) if Δ ≤ 0.03. Graded between.
  - Stall rule on best-so-far min dev (fell > 0.002 over the last 40 iterations → inconclusive, final).
  - Void if max|c − c₀| > 1e−3.
- **Reported:** as N77, including Δ at iteration 80 and at N71's matched path, T1/T2, and e49 eigenphase verification
  at the endpoint if met.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N80 (fresh reviewer): sound, go with amendments.** The sha matches. Start residual (0.20076, 0): dev
  0.00076, min gap 0.250. The smaller gradient (0.0030) is matched by N71's equally slow + side.
- **Amendments adopted (before the run).**
  1. The matched path is **6.88** (N71's total). Δ is the best-so-far min dev at the first accepted row with path ≥ 6.88.
  2. Report Δ−/Δ+ at iteration 80 and at path 6.88, against N71's +0.0104.
  3. First order predicts Δ− ≈ 0.01. A "refuted" result (Δ ≤ 0.03) is worded "not replicated at N77's scale", not
     "symmetric".
- **Adversarial review of N77 (second reviewer): "stands, with caveats". The claim could not be broken.**
  1. **Cluster identity:** matched() was recomputed from the stored p. J1 is the same T cluster at start and end.
     Its ω moves −0.437 → 0.237 continuously (the wrap in the listing is only a listing artefact). The minimum T–T ω
     separation is 0.43, and the per-step Δ(a, b) is ≤ 0.09, so no swap occurred.
  2. **Endpoint:** H1 along z gives (−c, 0, +c) with c = 0.11304. The reviewer's own eigenphase fit of U(k z) gives
     c₂ 1.6e−9, c₃ −0.038338, dev −0.17249. The same method reproduces the start (0.03885) and the N67 + endpoint
     (0.05662).
  3. **Main caveat: the asymmetry is nonlinear and appears at the gap wall.**
     - Before the wall the two sides move about equally: at path 0.5, +0.0053 against −0.0061; at path 0.86, +0.009
       against −0.011.
     - The split opens at path 1.5–2, as both runs reach the 0.15 floor (− at path 2.0, + at 3.4). There the − run
       slides along the floor while the + run stalls.
     - N68 (+ side still frozen at floor 0.10) argues against a pure floor artefact.
  4. **Pin:** max|c − c₀| 7.9e−4 shifts dev by about 0.002 at most; c at the endpoint is exact.
  5. **Not cluster-specific within the run:** all four axial values fall (J0 −0.149 → −0.281, J2 −0.166 → −0.232,
     J3 −0.166 → −0.235).
- **N77 final classification: H77 met.** At fixed c, on the gap-floor (0.15) manifold, the axial third order moves
  freely downward but not upward. The asymmetry is a property of the wall-constrained geometry, absent at first order
  in the interior. One start; replication is N80.

## N78 result (`n36_0+_D_devc.json`): H78 **met**. Cluster 0's + side is not gap-set either (+0.005 at gap 0.10, inside the predicted 0.002–0.007)
- **dev:** 0.0825 → 0.0864 (it 20) → **0.08724** (it 100 onward). Maxit 200, path 2.77; δ fell to 6e−6 at the 0.10
  floor from about iteration 20.
- Best-so-far rise over the last 40 iterations is 1.7e−7, so not rising. Extra gain 0.0047 ≤ 0.02: **met**.
- **Gaps at the wall** (below GAP + 2e−4): 10 at the start (floor 0.15), 3 at the end (floor 0.10).
- **Bookkeeping:** max|c − c₀| 1.3e−4; no tracking failures. J0's nearest T cluster is 1.30 rad away at the end.
- **Terms:** T1 0.192 → 0.191, T2 −0.111 → −0.106.
- **Reading.** Both cluster 0 (N78) and cluster 1 (N68) gain ≤ 0.005 on the + side when the gap floor drops
  0.15 → 0.10. The + ceiling at fixed c is not set by the gap-floor value, while the − side moves freely at the wall
  (N77).

## N81 (replication of N77 at another start and c: N72's start, c 0.1995, cluster 1)
- **Run.** `N36_OBJ=devc N36_DTARGET=-0.2 N36_FLOOR=B N36_START=stop_c20s1.json N36_SUFFIX=_devcm_c20 N36_MAXIT=200 e48 n36 1 +`
  → `n36_1+_B_devcm_c20.json`.
  - Start dev 0.0453, c pinned at 0.1995, min gap 0.1615.
  - The + comparator is N72 (gain 0.019; path 8.20; first floor stall at about iteration 20).
- **H81 (one-sided at a second start):** Δ = dev_start − min dev ≥ 0.06 is met.
  - "Not replicated at N77's scale" if Δ ≤ 0.03. Graded between.
  - Stall rule on best-so-far (fell > 0.002 over the last 40 iterations → inconclusive, final).
  - Void if max|c − c₀| > 1e−3.
- **Reported:** Δ at iteration 80 and at N72's total path 8.20 (best-so-far at the first row with path ≥ 8.20), with
  Δ−/Δ+. Also the iteration and path at which the floor is first reached in each run, T1/T2, tracking, and e49
  verification if met.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N81 (fresh reviewer): sound, go with amendments.** The sha matches. Start residual (0.24527, 0),
  c 0.19951, gap 0.1615.
- **Amendments adopted (before the run).**
  1. Correction: N72 first reached the 0.15 floor at iteration 7 (path 0.26), had its first rejection at iteration 18
     (path 2.31) and plateaued at iterations 40–84 (path 3.2–3.3).
  2. The matched path is exactly 8.198. If the − run ends before it, report Δ at its end, flagged.
  3. Comparator Δ+: 0.013 at iteration 80 and 0.019 at path 8.20.
  4. Predictions logged: first order about 0.02 (not replicated). N77's wall mechanism would instead give met.
  5. Start (ballc-shrunk, |b| 0.057) and c change together, so the result is descriptive about which one matters.

## N79 result (stage 2, `n36_0+_B_ballc_c07.json`): **inconclusive by the registered stall rule**. Descriptively 0.0725 at c 0.072 (graded band, as predicted)
- **max_j |b_j|:** 0.334 (start) → 0.282 (it 10) → 0.149 (20) → 0.113 (40) → 0.086 (50) → 0.076 (60) → 0.0732 (70)
  → **0.07254** (best = last, it 99).
  - Maxit 100, path 12.09. The 0.15 gap floor binds from iteration 17 (60 rows at the floor), so the result is
    floor-limited.
- **Stall rule (window):** best-so-far fell 0.0035 over the last 40 iterations (> 0.002), so "still falling" at a
  budget ending gives **inconclusive**.
  - Descriptively the run had flattened: −1e−4 over iterations 80–99, with δ down to 8e−4. The window still spans
    the iteration-60s descent.
- **Bookkeeping:** all rows have |c − 0.07| ≤ 0.01 (c 0.0716–0.0719, CMIN not hit; max|c − c₀| 1.4e−3); no tracking
  failures.
- **Best point (a_j, b_j, a_j + b_j):** (−0.128, −0.033, −0.160), (−0.146, −0.001, −0.147), (−0.098, −0.073, −0.171),
  (−0.182, +0.009, −0.174). Σ = −0.651. j = 2 holds out again.
- **Descriptive c series** (floor B, c pinned): 0.0725 / 0.079 / ~0.10 / 0.146 / ~0.18 at c 0.072 / 0.113 / 0.20 /
  0.255 / 0.32.
  - The floor keeps falling at low c, but slowly (−0.007 from c 0.113 to 0.072). It is consistent with a nonzero
    limit as c → 0, not with the floor vanishing.

## Exploratory (not pre-registered): which Γ-point gaps block at the fixed-c endpoints?
- **Method.** At each endpoint, list the active gaps: adjacent Γ quasi-energy spacings of the 18 clusters below
  GAP + 2e−4. Then check whether the tracked cone cluster J is one of the two clusters bounding an active gap. This is
  an inline analysis, not committed as a script.
- **+ runs:**
  - N67 (J1, 0.15): 7 active gaps, J adjacent (its neighbour gap is active).
  - N68 (J1, 0.10): 4 active, J adjacent.
  - N71 (J2, 0.15): 4 active, J adjacent.
  - N74 (J0, 0.15): 10 active, J adjacent.
  - N69b (J3, 0.15): 8 active, J **not** adjacent.
- **− run:** N77 (J1, 0.15): 9 active gaps, J **not** adjacent.
- **Reading (exploratory, n = 6).** In 4 of 5 + runs the + stall coincides with the cone cluster's own Γ quasi-energy
  pressed against a neighbour at the gap floor. In the − run the cone cluster is free while other gaps are active.
  This suggests a mechanism for the one-sided freeze: raising the axial c₃ pushes the cone cluster's ω into a
  neighbour.

## N82 (pre-registered prediction from the exploratory pattern, scored on runs already launched)
- **H82:** at the endpoints of N80 (J2, −) and N81 (J1, −, c 0.20), the tracked cluster J is **not** adjacent to an
  active gap (same method as above, active = below 0.1502).
- **Scoring:** met if both are not adjacent; refuted if both are adjacent; mixed otherwise.
- **Registration timing:** this is registered before either run has finished; neither endpoint exists at the time of
  writing.
- **Reviewer:** no separate reviewer. This is a scoring rule on existing runs with no new code or run; noted as a
  protocol exception.

## N83 (replication of N77 on cluster 0; also scored under H82)
- **Run.** `N36_OBJ=devc N36_DTARGET=-0.2 N36_FLOOR=B N36_SUFFIX=_devcm N36_MAXIT=200 e48 n36 0 +` from N8end →
  `n36_0+_B_devcm.json`. Start dev 0.0177; the + comparator is N74 (gain 0.065, total path 19.88).
- **H83:** the same bars, stall and void rules as N80. Δ ≥ 0.06 met; ≤ 0.03 "not replicated at N77's scale"; graded
  between.
  - Matched comparisons: Δ at iteration 80 and at path 19.88, against N74's Δ+.
  - Because N74's + gain (0.065) already exceeds the met bar, one-sidedness here is judged by the ratio Δ−/Δ+ at the
    matched path. A ratio ≥ 2 is labelled "one-sided", otherwise "two-sided"; this label is descriptive.
- **H82 scoring:** whether J0 is adjacent to an active gap at the endpoint, added as a third case.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N83 and N82 (fresh reviewer).** N83 is sound. N82 is weak as written.
  - Checks: the sha matches; the J0 start residual is (0.21771, 0) with min gap 0.250. N74 reference Δ+ is 0.0552 at
    iteration 80 and 0.0648 at path 19.88.
- **N83 amendments adopted (before the run).**
  1. One-sided only if Δ−/Δ+ ≥ 2 at the matched path; 1–2 is "intermediate". "Met" alone does not imply one-sidedness.
  2. If the − run ends before path 19.88, report Δ at its end, flagged.
  3. First-order prediction: ratio ≈ 1.
- **N82 amendments adopted (before either scored endpoint exists; both N80 and N81 n8 files are still absent).**
  1. Gaps are cyclic, J is matched by ω, and the saved final p is used.
  2. An endpoint with zero active gaps is not a case.
  3. Report the base rate (share of the 18 clusters bounding an active gap).
  4. Score over three cases (N80, N81, N83): met if none is adjacent, refuted if ≥ 2 are, mixed otherwise. Descriptive
     only.
  5. Method frozen as `experiments/e53_gap_adjacency.py`, sha256
     f03747b0262c086e2f74f2ebfaa7d288e19c8f216b5df1f7e54eb3ccfcb3e7e0.
- **Calibration with the frozen script** on two exploratory cases: N67 (+) adjacent (base rate 0.61); N77 (−) not
  adjacent (base rate 0.67).
  - With base rates near 0.6–0.7, the exploratory "4 of 5 + runs adjacent" is close to chance (expected about 3.2 of 5).
    The exploratory mechanism reading is downgraded accordingly.

## N81 result (`n36_1+_B_devcm_c20.json`): H81 **met**. One-sidedness replicates at c 0.20 from a second start
- **dev:** 0.0453 → −0.032 (it 20) → −0.088 (40) → −0.117 (80) → **−0.1181** (best, it 164).
  - Trust region collapsed at iteration 165 (path 10.46). Best-so-far fall over the last 40 iterations is 1.8e−5, so
    not falling.
  - **Δ = 0.163: met.** The first-order prediction (about 0.02, "not replicated") was wrong again.
- **Matched comparisons:**
  - Iteration 80: Δ− 0.162 against Δ+ 0.013 (ratio 12).
  - Path 8.198: Δ− 0.154 against Δ+ 0.019 (ratio 8).
  - First floor contact: − at iteration 25 (path 3.56); + (N72) at iteration 7 (path 0.26).
- **Terms:** T2 −0.087 → −0.275 carries the move; T1 0.126 → 0.150. (a, b) transits (−0.62, +0.36) and ends at
  (−0.384, +0.100).
- **Checks:** max|c − c₀| 6e−4 (valid); no tracking failures. e49 eigenphase verification (`n81_verify.json`):
  checks_ok True, dev −0.118107 (fit) against −0.118107 (closed form), c₃ against e38 2e−8.
- **H82 case 1 (frozen e53):** 8 active gaps, J **not** adjacent (base rate 0.61).

## N84 (own idea): is the fixed-c + ceiling a level? (+ push from the N77 − endpoint)
- **Run.** `N36_OBJ=devc N36_FLOOR=B N36_START=n8_n36_1+_B_devcm_14.json N36_SUFFIX=_devc_back N36_MAXIT=200 e48 n36 1 +`
  → `n36_1+_B_devc_back.json`. Target +1/6 (DTARGET unset). c is pinned at 0.11304. Start dev −0.1725.
- **H84 (ceiling is a level):** best dev ≤ 0.07, i.e. no higher than about N67's + ceiling of 0.057 plus noise.
  - Refuted (path-dependent: the + side can exceed the N67 level from here) if best dev ≥ 0.10. Graded between.
  - Stall rule on best-so-far max (rose > 0.002 over the last 40 iterations → inconclusive). Void if max|c − c₀| > 1e−3.
- **Also reported:** whether dev returns to about 0.04–0.06 at all (recovery fraction), T1/T2, and whether J is
  adjacent to an active gap at the end (frozen e53).
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N84 (fresh reviewer): approve after amendments.**
  - The sha matches and the preflight passes (move 0). Start residual 0.339, dev −0.17248, 9 active gaps (min
    0.150077).
  - The fixed-c dev gradient is 0.107 free and 4.8e−9 with the active gaps pinned. As inequalities, + keeps 97% and
    − keeps 0, so the start is a KKT point for − and + is not blocked.
- **Amendments adopted (before the run).**
  1. Score on the signed max of dev_path. e48's `class` uses |d0| and is ignored.
  2. **Level (met):** best dev in [0.04, 0.07] and the stall rule passes.
  3. **Trapped (hysteresis; new outcome):** best < 0.04 at trust-region collapse. Report the limiting gaps (e53).
  4. **Path-dependent (refuted):** best ≥ 0.10. 0.07–0.10 is graded.
  5. Maxit while still rising → inconclusive. MAXIT is raised to **300**, since the climb is about 0.23.
  6. Recovery fraction = (best − d0)/(0.057 − d0) is reported.

## N80 result (J = 2, `n36_2+_B_devcm.json`): H80 **met**. One-sided on cluster 2 (ratio 2.3 at matched path, 5.8 at iteration 80)
- **dev:** 0.0008 → −0.011 (it 20) → −0.022 (40) → −0.061 (80) → −0.102 (120) → **−0.11328** (best, it 168).
  - Maxit 200, path 24.0. Best-so-far fall over the last 40 iterations is 6e−10, so stalled (δ 1.5e−6 at the floor).
  - **Δ = 0.114: met.**
- **Matched comparisons with N71 (+):**
  - Path 6.88: Δ− 0.023 against Δ+ 0.0104 (ratio 2.3).
  - Iteration 80: Δ− 0.060 against Δ+ 0.0104 (ratio 5.8).
  - The + run collapsed at path 6.88, while the − run kept sliding along the 0.15 floor to path 24.
- **Terms:** T2 −0.165 → −0.336 carries it; T1 0.164 → 0.220.
- **Checks:** max|c − c₀| 3e−4 (valid); no tracking failures. e49 (`n80_verify.json`): checks_ok True, fit dev
  −0.113276 against closed form −0.113276.
- **H82 case 2 (frozen e53):** 10 active gaps, J **adjacent** (base rate 0.78). With case 1 not adjacent, H82 now
  stands at 1 adjacent of 2; N83 decides it (refuted if ≥ 2 are adjacent).

## N85 (replication of N77 on cluster 3, completing the − side across all four clusters)
- **Run.** `N36_OBJ=devc N36_DTARGET=-0.2 N36_FLOOR=B N36_SUFFIX=_devcm N36_MAXIT=200 e48 n36 3 +` from N8end →
  `n36_3+_B_devcm.json`. Start dev about 0.0000.
  - The + comparator is N69 + N69b combined: gain 0.018 over 200 iterations. Δ+ is 0.0136 at iteration 80 (path
    12.61) and 0.0183 at the combined path 19.15.
- **H85:** Δ ≥ 0.06 met; ≤ 0.03 "not replicated at N77's scale"; graded between.
  - One-sided label: Δ−/Δ+ ≥ 2 at matched path 12.61 (N69's own end); 1–2 "intermediate".
  - Stall rule on best-so-far (> 0.002 over the last 40 iterations → inconclusive). Void if max|c − c₀| > 1e−3.
  - e49 check if met. Not scored under H82, whose three cases are fixed as N80, N81, N83.
- **Prediction:** first order is symmetric (about 0.02). Precedent (N77, N80, N81) suggests met.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N85 (fresh reviewer): sound, go with amendments.** The sha matches; start residual (0.20004, 0).
- **Amendments adopted (before the run).**
  1. Δ+ at iteration 80 is **0.0135** (0.013514); 0.0136 was dev_final.
  2. Δ− at matched path is the best-so-far at the first accepted row with path ≥ 12.611. If the run ends earlier,
     report its end value, flagged.
  3. Also report the ratio at path 19.152 against Δ+ 0.01825.
  4. The matched path is fair: N69 was budget-cut while still rising at δ 0.2, and the N69b restart added almost no
     path while δ was small.

## N86 (own idea): is the − side gap-limited? (dose step of N77, as N68 and N78 were for the + side)
- **Why.** N77, N80 and N83 all ended with the minimum gap sitting on the 0.15 floor. On the + side, lowering the floor
  to 0.10 bought only +0.003 (N68) and +0.005 (N78): the + ceiling is not gap-set. If the − move is gap-limited,
  the asymmetry is a gap-wall effect (the adversarial reviewer's N77 caveat) and not an intrinsic one-sided bound.
- **Run.** `N36_OBJ=devc N36_DTARGET=-0.3 N36_FLOOR=D N36_START=n8_n36_1+_B_devcm_14.json N36_SUFFIX=_devcm86
  N36_MAXIT=120 e48 n36 1 +` → `n36_1+_D_devcm86.json`. It starts at N77's endpoint (dev d0 = −0.17248), c pinned at
  0.11304, gap floor 0.10.
  - DTARGET is −0.3, not −0.2. N77's endpoint is only 0.028 from −0.2, so the old target would cap the gain and bias the
    test toward "not gap-limited". The direction of descent is the same.
- **H86 (gap-limited):** gain = d0 − best dev ≥ 0.03, i.e. best ≤ −0.2025.
  - ≤ 0.01: "not gap-set" (as for the + side). Between: graded.
  - Window stall rule (best-so-far change > 0.002 over the last 40 iterations at maxit → inconclusive, report the
    value). Void if max|c − c₀| > 1e−3. e49 check if gain ≥ 0.03.
  - Report the end minimum gap and which term (T1 or T2) moves.
- **Prediction (mine):** gap-limited, gain about 0.04. N83's endpoint gap sits on the floor to 1e−10, and F93 shows the −
  drift grows superlinearly as the floor falls.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N86 (fresh reviewer): go with amendments.**
  - The sha matches. Start: dev −0.172485, c 0.113039, min gap 0.150077, 9 gaps below 0.1502.
  - CMIN is 0.06 at both floors, so the only change is GAP 0.15 → 0.10.
  - DTARGET −0.3 is needed: at −0.2 the gain is capped at 0.0275.
- **Amendments adopted (before the run).**
  1. "Why" corrected. A gap-limited − side means the − reach is set by the floor, so the asymmetry would widen rather
     than be an artefact. N83's gap is now logged below.
  2. **First-order prediction, logged** (scratch script, same method as N68):
     - The free fixed-c gradient is 0.107. With the active gaps pinned it is 5e−9, so the wall blocks descent.
     - Along the free descent, the first gap reaches 0.10 after a step of 0.268, giving a first-order gain of
       **0.029**: 0.57 per unit of floor release, against about 0.03 for the + side (N68).
     - The prediction sits on the 0.03 bar, so a "met" or a "graded" result alone says little. The informative number
       is the release ratio, about 20× the + side's.
  3. Classify only from the signed min of dev_path; ignore e48's `class` field and its "target" log line.
  4. MAXIT raised to 200.
  5. Report max|c − c₀| and a c-corrected gain. If the result lands in the graded band, or within 0.005 of a bar, run a
     floor-B control with DTARGET −0.3 from the same start; gap attribution is then gain_D − gain_B.
  6. Report the last rejects. A stop with min gap > 0.1002 is "limited by another wall". Report the number of gaps
     below GAP + 2e−4 at the start (0.15) and at the end (0.10).
  7. Tracking failures > 0 or a J identity swap voids the run.
  8. e49 at the floor-D settings (gap 0.10, CMIN 0.06).

## N83 result (`n36_0+_B_devcm.json`): H83 **met, one-sided** (Δ− ≈ 3× Δ+ on cluster 0)
- **dev:** 0.0177 → −0.1547 (it 80) → −0.16061 (end, iteration 200, maxit, path 16.03).
  - Window stall rule: the best-so-far changed 6e−5 over the last 40 iterations, so the run is settled, not cut short.
- **Δ = 0.178: met.**
- **Matched comparisons with N74 (+):**
  - Iteration 80: Δ− 0.172 against Δ+ 0.0552, ratio **3.1**.
  - End of run: path 16.03, short of 19.88, flagged per amendment 2. Δ− 0.178 against Δ+ 0.0648, ratio **2.75**.
  - Both ratios are ≥ 2, so the label is "one-sided". The logged first-order prediction (ratio ≈ 1) fails.
- **Terms:** T2 −0.130 → −0.294 carries the move; T1 0.145 → 0.131. (a, b): (0.086, −0.235) → (−0.120, −0.207). a
  carries it: no b trade.
- **Checks:** max|c − c₀| 2.3e−4 (valid). No tracking failures.
- **e49 (`n83_verify.json`):** checks_ok True; retraction move 3e−11; eigenphase dev −0.160609 against closed form
  −0.160608.
  - **Implementation error (mine):** the first e49 call imported verify() without setting E17.GAP and N8.CMIN. The
    module defaults (0.25, 0.10) were used, the retraction move came out 2.2, and checks_ok was False. It was rerun
    with (0.15, 0.06). n42.json was restored both times.
- **H82 case 3 (frozen e53):** 3 active gaps, J0 **adjacent** (base rate 0.28).
  - **H82 is refuted:** 2 of 3 − endpoints (N80, N83) are adjacent to an active gap.
  - Gap adjacency does not separate the − runs from the + runs. The exploratory pattern was chance, as the base-rate
    check warned.

## N84 result (`n36_1+_B_devc_back.json`): H84 **met. The fixed-c + ceiling is a level**, reached to 5e−4 from the opposite side
- **dev:** −0.17248 → **+0.05711** (best, iteration 132). The trust region collapsed at iteration 134 (path 13.97,
  last reject "no decrease").
  - The best-so-far moved 2e−6 over the last 40 iterations: not rising.
- **Classification:** level. Best 0.0571 lies in [0.04, 0.07]. N67's ceiling, approached from below at the same c,
  was 0.05662.
  - Recovery fraction (best − d0)/(0.057 − d0) = **1.000**.
- **It is a different point.**
  - |p_N84 − p_N67| = 3.87, against |p_N67 − p_N77| = 5.04.
  - (a, b) = (−0.046, −0.063), against N67's (−0.001, −0.109).
  - So the ceiling is a level of the constrained set (the gap-floor wall), not a single reachable point and not path
    memory.
  - T2: −0.082 here against −0.071 at N67.
- **Checks:** max|c − c₀| 5e−4 (valid). No tracking failures. Min gap 0.150000006, with 7 active gaps. J1 is not
  adjacent to an active gap (base rate 0.61).
- **Not tested:** e49 was not registered for N84.

## N87 (own idea): replication of N84 on cluster 0 (is the J0 + ceiling also a level?)
- **Why.** N84 showed the J1 + ceiling is a level, reached to 5e−4 from the − endpoint at a different point. J0 has the
  largest + move (N74, ceiling 0.08250 after a 19.9 path) and the most nearly one-sided − move (N83). A second cluster
  tests whether "ceiling = level" generalises.
- **Run.** `N36_OBJ=devc N36_FLOOR=B N36_START=n8_n36_0+_B_devcm_14.json N36_SUFFIX=_devc_back N36_MAXIT=200 e48 n36 0 +`
  → `n36_0+_B_devc_back.json`. Target +1/6, c pinned at 0.11303, start dev −0.16061 (N83's endpoint).
- **H87 (level).** N84's offsets are applied around N74's ceiling L = 0.08250:
  - met if best ∈ [L − 0.017, L + 0.013] = [0.0655, 0.0955] and not rising;
  - trapped (hysteresis) if best < 0.0655 at collapse; report the limiting gaps (e53);
  - graded if 0.0955–0.1255;
  - refuted (path-dependent) if ≥ 0.1255;
  - inconclusive if at maxit the best-so-far max rose > 0.002 over the last 40 iterations.
  - Void if max|c − c₀| > 1e−3, or if there are tracking failures.
- **Reported:** recovery fraction (best − d0)/(L − d0); the distance in p to N74's endpoint; (a, b); T1/T2.
- **Prediction (mine):** met, recovery about 1. N74 itself took 186 iterations, so maxit 200 from further away risks an
  inconclusive.
- **Classification:** only from the signed max of dev_path; e48's `class` field is ignored.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N87 (fresh reviewer): go with amendments.**
  - The sha matches. Start: dev0 −0.160608, (a, b) = (−0.120, −0.207), c 0.113027, 3 active gaps, J0 ω −2.781 (−2.307
    at N74's endpoint).
  - The start is 9.36 from N74's endpoint in p, against 5.04 for N84.
  - No output collision. The empty `n36_0+_B_devc_back.log` was created by my monitor's `touch`; nothing was launched
    before this review.
  - Caveat: L is soft. N74 sat at 0.071–0.074 from iteration 60 to 100, with a smallest 40-iteration rise of 0.00275,
    before reaching 0.0825.
- **Amendments adopted (before the run).**
  1. MAXIT raised to 300.
  2. Only a trust-region collapse scores "met" or "trapped". At maxit, the run counts as settled only if the
     best-so-far moved < 2e−4 over the last 40 iterations; otherwise it is inconclusive.
  3. Sub-labels within met: "exact level" if |best − L| ≤ 0.002, "loose" otherwise. |best − L| is reported.
  4. A best > L + 0.002 may also mean N74's collapse was early, not only that the result depends on the path; this is
     stated if it occurs.
  5. Tracking failures are reported. The run is void or inconclusive only if they appear in the last rejects before
     collapse. J0's ω at the best point is reported against −2.307.
  6. c at the best point is reported against N74's C0 0.1130395, along with the other clusters' (a, b) at the best
     point, including N74's j = 3 displacement (−0.891, +0.739).
  7. e49 on the endpoint, with E17.GAP = 0.15 and N8.CMIN = 0.06 set explicitly.

## N85 result (`n36_3+_B_devcm.json`): H85 **graded** (Δ 0.052, between 0.03 and 0.06). Still about 4× the + side
- **dev:** 0.00004 → −0.0513 (it 80) → **−0.05152** (best, end).
  - The trust region collapsed at iteration 156 (path 7.68; last rejects "no decrease" ×2), with the gap on the 0.15
    floor (9 active gaps).
  - The best-so-far moved 1.7e−6 over the last 40 iterations: settled.
- **Δ = 0.0516: graded.** Not "not replicated" (> 0.03), but short of N77's scale (≥ 0.06).
- **Matched comparisons with N69 + N69b (+):**
  - Iteration 80: Δ− 0.0513 against Δ+ 0.0135, ratio **3.8**.
  - The run ended at path 7.68, before both matched paths (flagged, per amendment 2). End Δ− 0.0516 against
    0.0135 at path 12.61 (ratio 3.8) and against 0.01825 at path 19.15 (ratio 2.8).
  - Label: one-sided (ratio ≥ 2). The − move is smaller in absolute size than on J0–J2.
- **Terms:** T2 −0.136 → −0.179 carries the move; T1 0.134 → 0.126.
  - (a, b): (−0.026, −0.140) → (−0.231, +0.013), so a/b trade as on the + side (N69).
- **Checks:** max|c − c₀| 3.0e−4 (valid); no tracking failures. e49 was not run: registered only if met.
- Descriptive (not scored under H82): J3 adjacent to an active gap (base rate 0.67).
- **Summary across the four clusters** (− side at c 0.113, floor B): Δ− 0.211 / 0.178 / 0.114 / 0.052 for J1 / J0 /
  J2 / J3, against Δ+ 0.018 / 0.065 / 0.010 / 0.018. The ratio is ≥ 2 on every cluster.

## N88 (own idea): is the fixed-c − floor also a level? (− push from N84's + endpoint)
- **Why.** N84 found the + ceiling is a level: reached again from the − side, at a different point. If the − limit is
  also a level, the accessible dev at fixed c is an interval [d−, d+] fixed by the wall-constrained set, independent
  of the path. Cheap, same tooling.
- **Run.** `N36_OBJ=devc N36_DTARGET=-0.2 N36_FLOOR=B N36_START=n8_n36_1+_B_devc_back_14.json N36_SUFFIX=_devcm_again
  N36_MAXIT=300 e48 n36 1 +` → `n36_1+_B_devcm_again.json`. Start dev +0.05711, c pinned at 0.11304. DTARGET −0.2
  matches N77.
- **H88 (level):** best (signed min) ∈ [L − 0.013, L + 0.017] = [−0.1855, −0.1555], with L = N77's −0.17248.
  - Within that: "exact level" if |best − L| ≤ 0.002, "loose" otherwise.
  - Shallower than −0.1555: trapped. Deeper than −0.1855: path-dependent (refuted).
  - "Met" or "trapped" can be scored only at a trust-region collapse. At maxit the run counts as settled only if the
    best-so-far moved < 2e−4 over the last 40 iterations; otherwise inconclusive.
  - Void if max|c − c₀| > 1e−3, or if tracking failures appear among the last rejects before collapse.
- **Also reported:** |Δp| to N77's endpoint; (a, b); T1/T2; ω of J1 against N77's; e53 adjacency. e49 is run at the
  endpoint, with E17.GAP 0.15 and N8.CMIN 0.06 set explicitly.
- **Caveat:** the target −0.2 is only 0.028 below L. A level and a target-limited stop cannot be told apart if the
  best is within 0.002 of −0.2. Report this if it occurs.
- **Prediction (mine):** exact level.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N88 (fresh reviewer): go with amendments.**
  - The sha matches. The start file has status collapsed, dev +0.057106, c 0.1130383; c agrees with N77's pin to 1e−7.
  - No output collision.
- **Amendments adopted (before the run).**
  1. **DTARGET −0.3.** A collapse short of the target is a stationary point of dev on the wall set (projected gradient
     4.8e−9 at L, per the N84 review), so L does not depend on the target. With −0.2 the run could not go more than
     0.0275 below L. The start residual is 0.357, against 0.239 in N77.
  2. **Bands.**
     - Met: [−0.1855, −0.1555].
     - Graded: (−0.2155, −0.1855).
     - Refuted: ≤ −0.2155.
     - Trapped: shallower than −0.1555 at collapse; the limiting gaps (e53) are reported.
  3. **Control** (`_devcm_ctl88`): floor B, DTARGET −0.3, MAXIT 40, from N77's endpoint (`n8_n36_1+_B_devcm_14.json`).
     If it moves below L − 0.002, L was target- or path-capped, and H88 is rescored against the new L. Otherwise L
     stands for any target.
  4. **Stop rules.**
     - A best within 0.002 of DTARGET is "target-reached", not a level.
     - A stop that is neither a collapse nor maxit is inconclusive or void.
     - Score only from the signed min of dev_path.
  5. **c correction.** Report max|c − c₀| and a c-corrected |best − L| alongside the "exact level" label. The c-pin
     shift is about 0.002 per 7.9e−4 of drift (N77 adversarial review).
  6. **Level evidence.**
     - The active gap set at the end, against N77's 9.
     - The gradient with the active gaps pinned (≈ 0 at a KKT point).
     - |Δp| to N77's endpoint.
     - J1's ω against N77's 0.237. An identity swap voids the run.

## N86 result (`n36_1+_D_devcm86.json`): H86 **met. The − side is gap-limited** (gain ≥ 0.128 at gap 0.10, against first order 0.029)
- **dev:** −0.17248 → −0.187 (it 6) → −0.245 (it 9) → **−0.30000**. That is the target, reached at iteration 21
  (path 2.15, status "bar met", residual 4e−12).
- **Gain ≥ 0.1275.** This is a lower bound: the run stopped at the target (DTARGET −0.3), not at a wall.
  - The registered bar was ≥ 0.03; the gain is 4.4× the logged first-order prediction (0.029).
  - Per unit of floor release: ≥ 2.55, against about 0.06–0.10 on the + side (N68 +0.003, N78 +0.005).
  - So lowering the floor widens the asymmetry, as amendment 1 anticipated.
- **Gaps.** The minimum gap fell from 0.1499 to 0.10015, so the run was approaching the new floor as it reached the
  target. 2 gaps are within 2e−4 of 0.10 at the end, against 9 within 2e−4 of 0.15 at the start. J1 is not adjacent
  to an active gap.
- **Terms:** T2 −0.332 → −0.458 carries the move; T1 0.157 → 0.156. (a, b): (−0.132, −0.207) → (−0.054, −0.413).
  b carries it here, unlike N77.
- **Checks:** max|c − c₀| 3.3e−4 (valid). No tracking failures; last rejects empty. The c correction is negligible
  against the gain.
- **e49 (`n86_verify.json`, run with GAP 0.10, CMIN 0.06):** checks_ok True; retraction move 4e−13; eigenphase dev
  −0.2999998 against closed form −0.3000000. c₃/c = −0.467 at c 0.113.
- **Gap attribution (amendment 5)** is pending the floor-B control `_devcm_ctl88` (same start, DTARGET −0.3, MAXIT 40).
  The control was not triggered by N86's own rule, since the result is far from both bars; it is run under N88's
  amendment 3.

## N88 control (`n36_1+_B_devcm_ctl88.json`): **L stands for any target**; N86's gain is all gap release
- **Run.** Floor B, DTARGET −0.3, from N77's endpoint. The trust region collapsed at iteration 5 (path 5e−4, last
  rejects "no decrease" ×3). dev −0.172485 → −0.172489, a change of 4e−6.
- **N88 amendment 3:** the run does not move below L − 0.002, so L = −0.17248 stands as N88's reference. N77's stop
  was not target-limited.
- **N86 attribution (amendment 5):** gain_D − gain_B ≥ 0.1275 − 0.0000 = **0.1275**. The whole − move at gap 0.10 is
  released by lowering the floor.

## N89 (own idea): where is the − level at gap 0.10? (the − dose curve, second point)
- **Why.** At floor B the − level is L_B = −0.17248, stable for any target (ctl88). At floor D, N86 reached its −0.3
  target with the gap still 1.5e−4 above the new floor, so L_D is unknown. Two points give the slope of the − level
  against the floor, and a test of whether a finite level exists at all at gap 0.10.
- **Run.** `N36_OBJ=devc N36_DTARGET=-1.0 N36_FLOOR=D N36_START=n8_n36_1+_D_devcm86_14.json N36_SUFFIX=_devcm89
  N36_MAXIT=300 e48 n36 1 +` → `n36_1+_D_devcm89.json`. It starts at N86's endpoint (dev −0.30000, c 0.11304, gap 0.10).
- **H89 (finite level):** the trust region collapses with best > −0.95 (more than 0.05 short of the target),
  min gap within 2e−4 of 0.10, and the gradient with the active gaps pinned < 1e−6 at the endpoint. L_D = best.
  - "No level within budget": the best reaches −0.95, or at maxit the best-so-far fell > 2e−4 over the last
    40 iterations.
  - "Other wall": a collapse with min gap > 0.1002. Report the last rejects (cone slopes, clusters, CMIN).
  - Void if max|c − c₀| > 1e−3, if tracking failures appear among the last rejects, or on a J identity swap.
  - Score only from the signed min of dev_path.
- **Also reported:** the slope (L_D − L_B)/0.05; T1/T2 and (a, b); the active gap set; e49 at GAP 0.10, CMIN 0.06 set
  explicitly.
- **Prediction (mine):** finite level, L_D ∈ [−0.45, −0.32].
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N89 (fresh reviewer): go with amendments.**
  - The sha matches. The start has status "bar met", dev −0.30000, c 0.1130388, min gap 0.100151.
  - No collision.
  - DTARGET −1.0 is fine: the c bias is about 2e−5, and the trust region is capped either way.
  - The other walls are slack (cone slopes equal c; CMIN is far away). The competing stops are clusters, J-tracking
    and retraction rejects, and FD "cone count changed".
- **Amendments adopted (before the run).**
  1. **Pinned gradient, defined exactly.**
     - K = kernel_nogap(p), and g_dev is the central FD of dev_j along K with t = 1e−4.
     - g_c = K[48,:]·2p₄₈.
     - The active gaps are those < GAP + 2e−4; their rows are jac_dirs(gaps, p, I₄₉, 1e−6)·K.
     - Report ‖g_dev‖ projected on null([G_act; g_c]), with bar < 1e−6. Also report it at the 1e−4 threshold, with the
       kernel dimension and the active count.
     - Multiplier signs: every pinned gap must block descent, else "not KKT".
  2. **Remaining outcomes.**
     - A collapse at the floor with projected gradient ≥ 1e−6, or with a wrong sign, is "inconclusive (non-KKT
       collapse)".
     - Maxit with the best-so-far moving < 2e−4 over the last 40 iterations is "settled, no collapse"; it does not
       score as a level.
     - FD "cone count changed" is void.
     - Last rejects that are mainly `acc:clusters` or retraction count as "other wall", whatever the gap.
  3. **J identity:** report J's ω at the end against N86's endpoint, plus e53 adjacency.
  4. **c reporting:** max|c − c₀| against N86's endpoint c and against N77's 0.1130428, and a c-corrected L_D (wall slope
     about 0.23).
  5. **Scoring:** from the signed min of dev_path only (e48's `class` is ignored). Report the overshoot. Budget is about
     2.6 h with 4 jobs running.

## N88 result (`n36_1+_B_devcm_again.json`): H88 **met (loose)**. The − limit is reached again to 0.007, at another KKT point
- **dev:** +0.05711 → **−0.16557** (best, iteration 121). The trust region collapsed at iteration 124 (path 11.29;
  last rejects "no decrease" ×2). The best-so-far moved 2e−5 over the last 40 iterations.
- **Classification:** best −0.16557 ∈ [−0.1855, −0.1555], so met.
  - |best − L| = 0.0069 > 0.002, so the sub-label is "loose", not "exact level".
  - c-corrected: c is 2.2e−5 below N77's pin, worth about 5e−6 at slope 0.23. Negligible; the label stays loose.
  - Not target-reached: −0.3 is 0.134 away.
- **Level evidence.**
  - The endpoint is a KKT point of dev on the wall set, by N89's amendment-1 definition (scratch script `kkt.py`).
  - With the 9 gaps within 2e−4 of 0.15 pinned (N77 also had 9), the projected gradient is 1.3e−8, against a free
    gradient of 0.042.
  - All 9 multipliers are positive (every pinned gap blocks descent). They fall in degenerate groups: 3 × 0.1824,
    4 × 0.1285, 0.264, 0.302.
  - At the 1e−4 threshold only 4 gaps count as active, and the projected gradient is 0.036. The binding set includes
    gaps 1e−4 to 2e−4 above the floor.
- **A different point.** |p − p_N77| = 6.29. (a, b): (−0.143, −0.189) against N77's (−0.106, …). T2 −0.082 → −0.332
  carries the move.
  - T_omega shifted by ≤ 0.2 throughout (index 1: 1.890 against N77's 1.909; index 0: 0.412 against 0.237). No swap
    signature: no tracking failures, last rejects clean.
  - J1 is not adjacent to an active gap.
- **Checks:** max|c − c₀| 3.2e−4 (valid). e49 (`n88_verify.json`, GAP 0.15, CMIN 0.06): checks_ok True; eigenphase dev
  −0.1655667 against closed form −0.1655666.
- **Reading.** The + ceiling came back exact (N84, 5e−4). The − limit comes back only to 0.007. At floor B, the
  wall set has several KKT minima of dev near −0.17 with different active-gap geometry, not a single level. The
  fixed-c accessible interval is roughly [−0.17 ± 0.007, +0.057], set by the gap wall.

## N90 (own idea): is the − side gap-limited on cluster 0 too? (replication of N86 + N89 on J0)
- **Why.** N86 (J1) showed the − limit is all gap release (ctl88). J0 has the most nearly one-sided + side (N74
  ceiling 0.0825) and N83's − endpoint. This replicates the gap-limited − side on a second cluster.
- **Runs.**
  - **(a) Control:** `N36_OBJ=devc N36_DTARGET=-1.0 N36_FLOOR=B N36_START=n8_n36_0+_B_devcm_14.json
    N36_SUFFIX=_devcm_ctl90 N36_MAXIT=40 e48 n36 0 +`. It measures gain_B from N83's endpoint (dev −0.16061, which
    ended at maxit, not at a collapse).
  - **(b) Main:** `N36_OBJ=devc N36_DTARGET=-1.0 N36_FLOOR=D N36_START=n8_n36_0+_B_devcm_14.json N36_SUFFIX=_devcm90
    N36_MAXIT=300 e48 n36 0 +` → `n36_0+_D_devcm90.json`.
- **H90 (gap-limited):** gain_D − gain_B ≥ 0.03. "Not gap-set" if ≤ 0.01; graded between. gain = d0 − signed min of
  dev_path, with d0 = −0.16061.
- **H90b (finite level at gap 0.10), descriptive:** scored by N89's rules and amendments (collapse, KKT pinned gradient
  < 1e−6 at the 2e−4 threshold, multiplier signs, other-wall and void rules). L_D(J0) is reported against N89's
  L_D(J1).
- **Void** if max|c − c₀| > 1e−3, if tracking failures appear among the last rejects, or on a J identity swap.
  Classification uses the signed min only; e48's `class` field is ignored.
- **Checks:** e49 on (b) at GAP 0.10, CMIN 0.06, set explicitly. e53 adjacency.
- **Prediction (mine):** gap-limited, gain ≥ 0.10; a finite L_D(J0) within 0.05 of L_D(J1).
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N90 (fresh reviewer): go with amendments.** Checks 1–3 pass. N83's endpoint has status maxit and
  5 gaps pinned at 0.15. N87 reads the same start file, which does not clash.
- **Pre-launch KKT test on N83's endpoint (amendment 1), `kkt.py`, GAP 0.15:**
  - **Not KKT.** 3 gaps active (at 2e−4 and at 1e−4). The projected gradient is 0.118, against a free gradient of 0.119.
    One multiplier is negative (−0.0012).
  - So N83's −0.1606 was not a wall limit. The run was stalled by step control (zig-zag at trust radius 0.0125–0.025),
    although the window rule called it settled (6e−5 over 40 iterations).
  - N83's Δ− 0.178 is therefore a lower bound on the J0 − reach at floor B, and the window rule alone does not certify
    stationarity. From here on, any "level" needs the KKT test.
- **Amendments adopted (before the run).**
  1. The control's MAXIT is raised to 200. It stops only on a collapse or the settle rule; if unsettled, gain_B is
     reported as unsettled. The KKT test is also run at the control's endpoint.
  2. gain_D is also reported at iteration 40 and at the control's last iteration, for iteration-matched comparison.
  3. Cross-cluster comparisons with N86 are "≥" only (N86 was capped at −0.3). The L_D(J0)-versus-L_D(J1) comparison is
     descriptive and path-dependent (two stages against one), and scorable only if N89 scores a finite level.
  4. **J0 swap**, defined: at any row, J0's angular distance to the reference −2.507 is ≥ the other T1's; or J0's (a, b)
     and another cluster's (a, b) jump by > 0.05 on the same row. Report the minimum margin along the path and J0's ω
     at the end against −2.781.
  5. FD "cone count changed" or a preflight failure voids the run. A main run that hits maxit while still falling scores
     H90 as a lower bound, and H90b as "no level within budget".
  6. e49 calls run one at a time, restoring n42.json.
  7. Report the c-corrected gain, the active gap sets at start and end, and the last rejects for both runs.
- **Launch order:** the control now; the main run when the next core frees (4-job cap).

## KKT audit of earlier endpoints (descriptive, `kkt.py`, GAP 0.15, active threshold 2e−4)
- **Sign convention:** ∇dev = Σ λ_i ∇gap_i on the c-pinned kernel. A − (minimising) endpoint needs every λ ≥ 0; a +
  (maximising) endpoint needs every λ ≤ 0.

| Endpoint | Active gaps | Projected gradient | Free gradient | λ | Verdict |
|---|---|---|---|---|---|
| N74 (J0 +, ceiling 0.0825) | 10 | 7.9e−9 | 0.0125 | all ≤ 0 | KKT maximum: a valid reference for N87 |
| N77 (J1 −, −0.17248) | 9 | 4.8e−9 | 0.107 | all > 0 | KKT minimum |
| N84 (J1 +, 0.05711) | 7 | 8.6e−9 | 0.0145 | ≤ 0 (two ~1e−10) | KKT maximum |
| N88 (J1 −, −0.16557) | 9 | 1.3e−8 | — | all > 0 | KKT minimum (above) |
| N83 (J0 −, −0.16061) | — | 0.118 | — | — | **not KKT** (see N90): only a lower bound on the J0 − reach |

## N89 result (`n36_1+_D_devcm89.json`): H89 **met. A finite − level at gap 0.10: L_D = −0.3224** (a KKT minimum)
- **dev:** −0.30000 → **−0.32239** (best, iteration 152). The trust region collapsed at iteration 157 (path 0.85;
  last rejects "no decrease" ×2). Best − target = 0.678, far short of −0.95. The best-so-far moved 4e−7 over the last
  40 iterations. Overshoot below the final dev: 9e−11.
- **KKT (amendment 1, `kkt.py`, GAP 0.10):**
  - At the 2e−4 threshold: 8 active gaps, projected gradient 6.7e−8 (< 1e−6), free gradient 0.340, kernel dimension 29.
  - All multipliers are positive, in degenerate groups (3 × 0.447, 4 × 0.506, 1.002).
  - At the 1e−4 threshold: 6 active, projected gradient 0.276. As in N88, the binding set includes gaps 1e−4 to 2e−4
    above the floor.
  - Min gap 0.10000000000001. This is a gap-wall level, not another wall.
- **Checks.**
  - max|c − c₀| is 6.6e−4 against N86's endpoint and 6.7e−4 against N77's 0.1130428: valid. c ends at 0.11255.
  - c-corrected L_D, at a wall slope of about 0.23: about −0.3223, so the shift is about 1e−4.
  - No tracking failures. T_omega drifts ≤ 0.08 (index 0: 0.158 → 0.124; index 1: 2.059 → 2.137). No swap
    signature. J1 is not adjacent to an active gap.
- **e49 (`n89_verify.json`, GAP 0.10, CMIN 0.06):** checks_ok True; eigenphase dev −0.3223902 against closed form
  −0.3223904. c₃/c = −0.489.
- **Terms:** T2 −0.458 → −0.476; T1 0.156 → 0.152. (a, b): (−0.054, −0.413) → (−0.066, −0.423).
- **The − dose curve (cluster 1, c 0.113):**
  - L_B = −0.1725 (KKT; the second minimum at −0.1656, N88) and L_D = −0.3224 (KKT).
  - Slope (L_D − L_B)/0.05 ≈ **−3.0 per unit of gap floor**.
  - The + ceiling's slope over the same release is +0.06 to +0.10 (N68, N78), a ratio of about 30–50.
- **Prediction:** L_D ∈ [−0.45, −0.32]. It was met, at the edge.

## N87 result (`n36_0+_B_devc_back.json`): H87 **met, "exact level"** (|best − L| = 2.5e−6). It looks like the same KKT point as N74 up to a symmetry
- **dev:** −0.16061 → **+0.0825013** (best, iteration 162). The trust region collapsed at iteration 164 (path 15.0;
  last rejects "no decrease" ×2).
  - The best-so-far moved 1.6e−5 over the last 40 iterations.
  - Recovery fraction 1.00001. Against L = 0.0824988 (N74), |best − L| = 2.5e−6.
- **KKT (`kkt.py`, GAP 0.15):**
  - 10 active gaps; projected gradient 6.8e−10; all multipliers ≤ 0, so a maximum.
  - The multipliers match N74's to about 3e−5: −0.01996 × 4, −0.01084, −0.00493 × 4, −0.0377.
- **Checks.**
  - max|c − c₀| 2.5e−4 (valid). c at the best point 0.1130238, against N74's C0 0.1130395 (Δ −1.6e−5).
  - No tracking failures; last rejects clean.
  - J0's ω −2.2924 against N74's −2.3071. J0 is adjacent to an active gap (base rate 0.78).
- **e49 (`n87_verify.json`, GAP 0.15, CMIN 0.06):** checks_ok True; eigenphase dev 0.0825013 against closed form.
- **Structure (descriptive, not registered).** |p − p_N74| = 8.18, yet:
  - All six T quasi-energies are shifted by the same 0.0147 ± 0.0002.
  - The axial values a_j + b_j of all four clusters agree to 1e−5: −0.08417, −0.13707, −0.15908, −0.15261.
  - The (a, b) splits differ. J0: (−0.374, +0.290) here, against N74's (0.048, −0.133). j = 3: (−0.062, −0.091) against
    N74's (−0.891, +0.739).
  - Reading: N87 has very probably returned to N74's KKT point modulo a symmetry that shifts all quasi-energies
    uniformly and leaves every axial value fixed, while moving the a/b split (the [111] values).
  - So "exact level" here is more likely a return to the same point modulo symmetry than evidence of a level manifold.
- **Contrast with J1 (N84 against N67).** The T quasi-energies shift non-uniformly (−0.15 to +0.52). The other
  clusters' axial values differ by up to 0.007. These are genuinely different KKT points with nearly equal J1 values
  (5e−4).
- **To test next:** identify the symmetry. Is it a global quasi-energy phase combined with a map that is not a lattice
  symmetry, or a continuous degenerate direction? Check at N74 whether a one-parameter family exists that shifts all ω
  uniformly at fixed axial values while changing b.

## N91 (own idea): are the N74 and N87 endpoints axially equivalent? (descriptive check, seconds)
- **Test.** At both endpoints, compute all 98 eigenphases of U(k·n̂) for n̂ = ẑ, x̂, [111] and k ∈ {0, 0.02, 0.05,
  0.1, 0.2, 0.5}. Compare the sorted spectra after removing the best uniform phase shift φ (fitted at k = 0).
- **H91 (axial equivalence, not cubic):** along ẑ, max residual ≤ 1e−6 at every k, and φ ≈ 0.0147. Along [111], the
  residual is > 1e−3 at some k ≥ 0.05 (because b differs).
  - Also scored: x̂, which tests whether the equivalence covers all cube axes.
- **Alternatives:**
  - Full equivalence (≤ 1e−6 along [111] too): then b cannot differ, and the ab_all splits must be inconsistent. That
    would point to a bug in the a/b fit.
  - No equivalence (ẑ residual > 1e−6 at k ≥ 0.05): the equal axial values are coincidental to third order only.
- Script: scratch, using `qca.dispersion.U_of_k` and `E17.coin` exactly as e49 does.

## N92 (own idea): the − level at gap 0.20 (third point of the − dose curve, cluster 1)
- **Why.** L_B = −0.1725 (gap 0.15) and L_D = −0.3224 (gap 0.10) give a slope of −3.0. A third point at gap 0.20 tests
  linearity against convexity, and whether the − limit approaches the + ceiling as the floor rises.
- **Run.** `N36_OBJ=devc N36_DTARGET=-1.0 N36_FLOOR=C N36_SUFFIX=_devcm92 N36_MAXIT=300 e48 n36 1 +` from N8end (the
  default start, dev 0.0388, c 0.11304, min gap 0.25) → `n36_1+_C_devcm92.json`. Floor C = gap 0.20, CMIN 0.06.
- **H92 (finite level):** N89's rules apply, with GAP 0.20. A collapse with min gap within 2e−4 of 0.20 and a KKT
  projected gradient < 1e−6 at the 2e−4 threshold, with all multipliers ≥ 0, gives L_C = best. Otherwise the outcome
  is "other wall", "non-KKT collapse", "settled, no collapse" or "no level within budget", as defined for N89.
- **Void** if max|c − c₀| > 1e−3, if tracking failures appear among the last rejects, or on a J1 swap. Score from the
  signed min only.
- **Shape (descriptive):** linear predicts L_C ≈ −0.02; convex (slope magnitude growing as the floor falls) predicts
  L_C > −0.02.
- **Prediction (mine):** a finite level, L_C ∈ [−0.08, 0.0].
- **Checks:** e49 at GAP 0.20, CMIN 0.06, set explicitly; e53.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255.
- **Review of N91 and N92 (fresh reviewer).**
  - **N91: no-go as written.** The reviewer ran the check itself (about 10 s), so N91 is re-labelled **exploratory**
    (its outcome was known before any registration). Script `experiments/e55_axial_equiv_check.py`, sha256
    abe55c86c225506402a4001e3d68ad0d020b94cd47f69e68399bebb24f1d3bef.
  - **N92: go with amendments.** The sha matches. The N8end start has J1 dev 0.038852, c 0.1130428 (= N77's C0),
    min gap 0.25002, and the cone check passes. No collision.
- **N91 exploratory finding: the "symmetry image" reading of N87 is not supported.**
  1. U(k) is 48×48, not 98×98.
  2. The full spectrum is not uniformly shifted. The four T clusters move by 0.014645–0.014712, but E1/2, A2 and E5/2
     move by about −0.19, −0.66 and +0.19.
  3. With T bands tracked per cluster and each cluster's own k = 0 shift removed, the ẑ residuals scale as k²: 1.4e−5
     at k = 0.02 up to 8.6e−3 at k = 0.5. x̂ equals ẑ. [111] matches up to k = 0.5.
  4. So N74 and N87 are different KKT points. The note under the N87 result ("very probably the same point modulo a
     symmetry") is **retracted**. N87 stands as an exact J0 level reached at a different point.
  5. What remains unexplained (descriptive): the other three clusters' axial values agree to 1e−5, and the KKT
     multipliers agree to about 3e−5.
- **N92 amendments adopted (before the run).**
  1. L_C and L_B both come from N8end in one stage. L_D came in three stages, so the shape verdict is descriptive and
     path-dependent.
  2. Shape dead band: "linear" if |L_C + 0.0225| ≤ 0.01. "Convex" or "concave" only outside it.
  3. The clause "approaches the + ceiling" is dropped: there is no + ceiling at floor C.
  4. e49 is run through a wrapper calling verify(f, 1, 0.20) with E17.GAP 0.20 and N8.CMIN 0.06, one job at a time,
     restoring n42.json.
  5. The KKT script is frozen as `experiments/e54_kkt_pinned.py`, sha256
     b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81 (it takes GAP as an argument), and run with GAP
     0.20.
  6. N89/N90 rules carried over: J1 swap as in N90 amendment 4; a preflight failure or "cone count changed" voids the
     run; maxit while still falling is "no level within budget". Report c-corrected L_C, the active sets, multipliers
     and last rejects.

## N90 control result (`n36_0+_B_devcm_ctl90.json`): gain_B = 0.0011, settled. **L_B(J0) = −0.16174 (KKT)**
- **dev:** −0.16061 → **−0.16174**. The trust region collapsed at iteration 69 (path 1.40; last rejects "no decrease"
  ×2). The best-so-far moved 2.9e−4 over the last 40 iterations, but the run ended in a collapse.
- **KKT (`e54_kkt_pinned.py`, GAP 0.15):** 5 active gaps (at both thresholds); projected gradient 3.3e−8; multipliers
  4 × 0.4193 and one 1.6e−10. All are ≥ 0, so this is a KKT minimum.
  - N83's endpoint, 0.0011 above it, was non-KKT only because two of these gaps had not yet closed onto the floor.
- **Checks:** max|c − c₀| 3.4e−4 (valid). No tracking failures. Min gap 0.15000000013.
- **Consequence for N90 (amendment 1):** gain_B is settled at 0.0011. H90's attribution is therefore gain_D − 0.0011.
  - Iteration-matched comparison: gain_D is also reported at iteration 40 and at iteration 69.

## N93 (own idea): the + ceiling at gap 0.20 (cluster 1). Is the accessible interval narrowing as the floor rises?
- **Why.** At c 0.113 on J1, the fixed-c accessible dev interval runs [−0.1725, +0.0566] at gap 0.15 (N77, N67) and
  [−0.3224, +0.0597] at gap 0.10 (N89, N68). N92 measures the − end at gap 0.20; this run measures the + end at the
  same gap. The + ceiling has moved little so far (+0.003 per 0.05 of floor).
- **Run.** `N36_OBJ=devc N36_FLOOR=C N36_SUFFIX=_devc93 N36_MAXIT=300 e48 n36 1 +` from N8end (target +1/6;
  dev 0.0389; c 0.1130428; min gap 0.25) → `n36_1+_C_devc93.json`.
- **H93 (finite + level):** a collapse with min gap within 2e−4 of 0.20, KKT projected gradient < 1e−6
  (`e54_kkt_pinned.py`, GAP 0.20), and all multipliers ≤ 0 (a maximum). U_C = best (signed max).
  - Other outcomes as in N89: other wall (min gap > 0.2002), non-KKT collapse, settled with no collapse, or no level
    within budget.
- **Void** if max|c − c₀| > 1e−3, if tracking failures appear among the last rejects, or on a J1 swap (N90 amendment 4
  rule, against the J1 reference ω). Score from the signed max only. "Target-reached" if within 0.002 of +1/6.
- **Shape (descriptive):** + slope ΔU/Δfloor over (0.10, 0.15, 0.20), set against N92's − slope.
- **Prediction (mine):** U_C ∈ [0.045, 0.056]; the + ceiling falls only slightly as the floor rises.
- **Checks:** e49 via a wrapper at GAP 0.20 and CMIN 0.06, one job at a time, restoring n42.json.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81.
- **Review of N93 (fresh reviewer): go with amendments.** Both shas match; no collision. The KKT sign convention for a
  maximum (λ ≤ 0; the c multiplier is free) is correct.
- **Amendments adopted (before the run).**
  1. **Multipliers.** Count |λ| ≤ 1e−6 as zero. Report the rank and singular values of A = [c row; active rows]. If A is
     rank-deficient, the sign test is by NNLS (whether a λ ≤ 0 exists with residual < 1e−6), not by the lstsq signs.
  2. **Reference U_B = 0.05711** (N84, KKT maximum), not 0.0566 (N67, maxit, not audited).
     - Pre-run audit of N68's endpoint (`e54`, GAP 0.10): 4 active gaps, projected gradient 1.7e−8, multipliers
       (−5e−9, −0.0277, −0.0277, −0.0021), all ≤ 0. So U_D = 0.05971 is a KKT maximum.
     - At the 1e−4 threshold there are 0 active gaps (min gap 0.1001).
     - The slope over 0.10 / 0.15 / 0.20 is descriptive and path-dependent: U_D is two-stage, U_B was reached from the −
       side.
  3. **Nesting.** The gap ≥ 0.20 set lies inside the gap ≥ 0.15 set, so a true maximum gives U_C ≤ U_B. If
     U_C > 0.05711 + 0.002, it is recorded as "B ceiling was local (multiple maxima)", not as a dose effect.
  4. **Prediction re-anchored.** On N67's path, the last row with min gap ≥ 0.20 had dev 0.0405 (gap 0.214), a known
     lower bound on U_C. The prediction becomes U_C ∈ [0.0405, 0.056]. U_C < 0.045 means a gap-sensitive + ceiling at C.
  5. **Rules.**
     - The J1 reference is ω = 2.2913 (N8end, T_omega index 1); a swap is judged per N90 amendment 4.
     - e53 adjacency is run.
     - Report c-corrected U_C, active sets at start and end, and last rejects.
     - Shape dead band: "flat" if |U_C − U_B| ≤ 0.003.
  6. **Headline.** N92 alone largely decides whether the interval narrows. N93's own questions are the + slope and the
     nesting check.

## N90 result (`n36_0+_D_devcm90.json`): H90 **met (gap-limited)**; H90b **finite level, L_D(J0) = −0.2892 (KKT)**
- **dev:** −0.16061 → −0.2766 (it 40) → **−0.28946** (best, iteration 56) → −0.28918 (end).
  - The trust region collapsed at iteration 83 (path 9.86; last rejects "no decrease" ×2).
  - After the best row, dev rose by 2.8e−4 while the c term relaxed. The window rule's 0.0115 over the last 40
    iterations is not a stall signal here: the run ended in a collapse.
- **H90.**
  - gain_D = 0.1289 (signed min). gain_D − gain_B = 0.1289 − 0.0011 = **0.128 ≥ 0.03: gap-limited.**
  - Iteration-matched: gain_D 0.116 at iteration 40 and 0.129 at iteration 69, against gain_B 0.0011 (settled).
- **H90b (N89 rules).** The endpoint (dev −0.28918) is a KKT minimum.
  - 5 active gaps (at 2e−4 and 1e−4); projected gradient 9.5e−9; multipliers 4 × 0.9647 and one −1.8e−9 (zero).
  - Same structure as the ctl90 endpoint: 4 equal multipliers plus a zero one.
  - Min gap 0.1000000003. L_D(J0) = −0.2892 is the certified KKT value; the best row −0.28946 was not certified.
- **Checks.**
  - max|c − c₀| 7.7e−4 (< 1e−3, valid; c ends at 0.11266). No tracking failures.
  - J0 swap rule: J0's ω −2.781 → −2.763, at a distance of 0.26 from the reference −2.507. The other T1 is at
    1.459 → 1.591, a distance of 2.19. Margin ≥ 1.9 along the path: no swap.
  - J0 is adjacent to an active gap (base rate 0.39).
- **e49 (`n90_verify.json`, GAP 0.10, CMIN 0.06):** checks_ok True; eigenphase dev −0.2891768 against closed form
  −0.2891770.
- **Terms:** T2 −0.294 → −0.424 carries the move; T1 0.131 → 0.132. (a, b): (−0.120, −0.207) → (−0.138, −0.318).
- **Cross-cluster comparison (descriptive, path-dependent).**
  - L_D(J0) −0.2892 against L_D(J1) −0.3224, a difference of 0.033: my "within 0.05" prediction holds.
  - − dose slopes: J0 (−0.2892 + 0.1617)/0.05 = −2.55; J1 −3.0.
  - In both clusters the − limit is set by the gap wall. The + side gains 0.003–0.005 for the same release.

## KKT audit, continued (`e54_kkt_pinned.py`, GAP 0.15)
- **N80** (J2 −, −0.11328): 10 active gaps, projected gradient 8.2e−9. Multipliers ≥ 0 (two of order −4e−9 count as
  zero). **KKT minimum.**
- **N85** (J3 −, −0.05152): 9 active gaps, projected gradient 1.5e−9, but one multiplier is −0.0335 (wrong sign).
  **Not a certified minimum.** The negative-multiplier gap can open to lower dev, so N85's Δ− is a lower bound.
  - Caveat: lstsq signs, not NNLS (N93 amendment 1). A rank check is pending in N94.

## N94 (own idea): the J3 − level, certified at floor B and gap-tested at floor D (N90 design on cluster 3)
- **Why.** J3 has the smallest − move (N85, graded, 0.052), and its endpoint fails the KKT sign test. This finds the
  certified L_B(J3), then tests gap-limitation on the third cluster.
- **Runs.**
  - **(a) Control:** `N36_OBJ=devc N36_DTARGET=-1.0 N36_FLOOR=B N36_START=n8_n36_3+_B_devcm_14.json
    N36_SUFFIX=_devcm_ctl94 N36_MAXIT=200 e48 n36 3 +`.
  - **(b) Main:** the same, with `N36_FLOOR=D N36_SUFFIX=_devcm94 N36_MAXIT=300` → `n36_3+_D_devcm94.json`.
  - (a) launches now. (b) launches on the next free core (4-job cap).
- **H94a (descriptive):** L_B(J3) = the signed min of (a), if its endpoint is a KKT minimum. KKT here means
  `e54`, projected gradient < 1e−6, and λ ≥ 0 by NNLS if A is rank-deficient, with |λ| ≤ 1e−6 counted as zero. Also
  report whether (a) moves more than 0.01 below N85, in which case N85's graded verdict understated the J3 − reach.
- **H94 (gap-limited):** gain_D − gain_B ≥ 0.03, where gain = d0 − signed min and d0 = −0.05152. "Not gap-set" if
  ≤ 0.01; graded between.
- **H94b:** a finite level at gap 0.10 under N89's rules.
- **Rules carried over from N90.**
  - The control stops only on a collapse or the settle rule.
  - J3 swap per N90 amendment 4, with J3's reference ω from N8end.
  - Void if max|c − c₀| > 1e−3, on tracking failures among the last rejects, or on preflight or "cone count changed".
  - Maxit while still falling gives a lower bound and "no level within budget".
  - e49 one job at a time at the run's floor; e53; c-corrected values; active sets; last rejects.
- **Prediction (mine):** (a) moves 0.005–0.03 below N85. (b) is gap-limited, with gain_D − gain_B ≥ 0.08.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81.
- **Review of N94 (fresh reviewer): go with amendments.**
  - Shas match. Start dev −0.0515210 = N85's collapse value; c 0.113118. No collisions; the `_x` job writes
    `n36_3+_B_x*`.
  - **N85 audit confirmed** (reviewer's own 6 s recomputation). A has full rank 10, smallest singular value 0.038. NNLS
    with c free has residual 4.3e−3, so no λ ≥ 0 exists. Not KKT at either threshold.
  - 5 gaps sit at GAP + 1.000e−4, held there by `trial()`'s 1e−4 pin buffer.
- **Amendments adopted (before the run).**
  1. The audit caveat above is replaced by: A full rank 10 (smallest singular value 0.038); NNLS residual 4.3e−3; not
     KKT at either threshold.
  2. Certification is at the 2e−4 threshold, with 1e−4 also reported. Any gap held at GAP + 1e−4 by the pin buffer is
     named.
  3. If (a) ends non-KKT, L_B(J3) is "uncertified", gain_B is a lower bound, and H94's "gap-limited" is provisional.
  4. **J3 swap reference:** ω = 2.2914 (N8end, matched() index 3, T2). The comparator is J1, the other T2: −0.437 at
     N8end and −0.427 at N85's end.
  5. "Settled" is a classification only; e48 stops only on a collapse or at MAXIT.
  6. c₀ = (a)'s start c, 0.113118. Cumulative drift from N8end's 0.113043 is also reported.
  7. e49 runs at GAP 0.15 for (a) and 0.10 for (b), serialised against N92/N93's calls (shared n42.json).
- **Correction to earlier entries (found by this review; verified with matched() on the saved endpoints).**
  - The log's `T_omega` list follows `tcl()` order, not `matched()` order.
  - At N8end, matched() gives J0 −2.438, J1 −0.437, J2 1.457, J3 2.291.
  - **N93 amendment 5 is corrected:** J1's reference is −0.437, not 2.2913 (that is J3). The comparator is the other T2,
    J3.
  - The N88 and N89 "T_omega index 1" values were not J1. matched() J1 values: N77 end 0.2367, N88 end 0.4116, N86 end
    0.1586, N89 end 0.1240.
    - These match the "index 0" values reported there, so the stated numbers stand; only the labels were wrong.
    - J1 drifts 0.67 from N8end to N77's end within the per-step tolerance, with J3 ≥ 1.9 away throughout the
      endpoints listed.
  - N90's J0 values (−2.781 → −2.763) were matched() J0 and stand.

## N92 result (`n36_1+_C_devcm92.json`): H92 **met (finite KKT level), L_C = −0.1117**. My prediction [−0.08, 0] **failed**
- **dev:** 0.0389 → **−0.11168** (best and end, iteration 111). The trust region collapsed at iteration 113 (path
  10.9; last rejects "no decrease" ×2). The best-so-far moved 2.1e−4 over the last 40 iterations.
- **KKT (`e54`, GAP 0.20):**
  - 9 active gaps at 2e−4; projected gradient 1.5e−9; multipliers all > 0.
  - The multipliers form degenerate groups 3 × 0.1005, 0.0636, 4 × 0.1534, 0.199: the same 3 + 1 + 4 + 1 pattern as
    N77's 9-gap minimum.
  - At 1e−4: 4 active, projected gradient 0.055 (the binding set again includes gaps 1e−4 to 2e−4 above the floor).
  - Min gap 0.2000000278.
- **Checks.**
  - max|c − c₀| 9.0e−4 (< 1e−3: valid, but close to the bar). c ends at 0.11275.
  - No tracking failures.
  - J1 (matched) ω −0.437 → 0.4641, at a distance of 0.90 from the reference; J3 (the comparator) at 2.350, a distance
    of 2.79. No swap.
  - J1 is not adjacent to an active gap.
- **e49 (`n92_verify.json`, GAP 0.20, CMIN 0.06):** checks_ok True; eigenphase dev −0.1116750 against closed form
  −0.1116752.
- **Terms:** T2 −0.090 → −0.277 carries the move; T1 0.126 → 0.163. (a, b): (0.081, −0.209) → (−0.079, −0.199), so a
  carries it.
- **Shape.**
  - The − level is −0.1117 at gap 0.20, −0.1725 at 0.15 (N77) and −0.3224 at 0.10 (N89).
  - Slope from 0.20 to 0.15: −1.2 per unit; from 0.15 to 0.10: −3.0 per unit. The slope magnitude grows as the floor
    falls.
  - Linear dead band: |L_C + 0.0225| = 0.089 > 0.01, so **not linear**.
  - **Pre-registration error (mine):** N92 defined convexity in words as "slope magnitude growing as the floor falls"
    but attached the inequality "L_C > −0.02". The two contradict: growing magnitude toward low floors implies L_C
    below the linear extrapolation, not above it.
  - Scored by the verbal definition, the shape is convex (accelerating as the floor falls). Scored by the stated
    inequality, it is not. I report both and claim neither as a confirmed prediction.
  - Descriptive, path-dependent (L_D came in three stages).
- **Reading.** Even at gap 0.20 the − level sits 0.15 below its N8end start and 0.17 below the + ceiling (U_B 0.057).
  The fixed-c − freedom shrinks as the floor rises but does not vanish over the floors tested.

## N94(a) control result (`n36_3+_B_devcm_ctl94.json`): gain_B = 0.0004; **L_B(J3) uncertified** (still non-KKT)
- **dev:** −0.05152 → **−0.051913**. The trust region collapsed at iteration 26 (path 0.0125). The last rejects with
  content were "no decrease" ×3; the final rows show none.
- **KKT (`e54`, GAP 0.15):** 9 active gaps; projected gradient 1.9e−9. The same gap as at N85 still carries a negative
  multiplier (−0.0324); the others are ≥ 0 (one −2.6e−11 counts as zero).
  - At 1e−4: 6 active, projected gradient 0.038.
  - Per amendment 3: L_B(J3) is uncertified and gain_B ≥ 0.0004 is a lower bound. H94's verdict (from (b)) will be
    provisional.
- **Checks:** max|c − c₀| 4.4e−4 (valid). Cumulative drift from N8end's 0.113043 is 5.6e−4. No tracking failures.
- **Method note (descriptive).**
  - `trial()` pins only gaps whose linearised value would fall below GAP + 1e−4. A gap on the floor that the step
    would open is not pinned, so release is allowed in principle.
  - The descent direction that opens the wrong-signed gap is weak: |Pg| 4.3e−3 against a free gradient of 0.052 (N94
    review). It evidently does not survive the nonlinear acceptance test at this trust radius.
  - So "collapse" alone does not certify a level, and the KKT test remains needed for every level claim.

## N95 (own idea): the J2 − level at gap 0.10 (gap-limitation on a third cluster with a certified floor-B level)
- **Why.** The − side is gap-limited on J1 (N86/N89) and J0 (N90), each with a KKT-certified floor-B level. J3's B level
  is uncertified (N94a). J2's B level is certified: N80, −0.11328, a KKT minimum (audit above). A third cluster tests
  whether gap-limitation is generic.
- **Run.** `N36_OBJ=devc N36_DTARGET=-1.0 N36_FLOOR=D N36_START=n8_n36_2+_B_devcm_14.json N36_SUFFIX=_devcm95
  N36_MAXIT=300 e48 n36 2 +` → `n36_2+_D_devcm95.json`.
- **No floor-B control.** The start is a certified KKT minimum at floor B, so gain_B = 0 to first order; ctl88, from a
  KKT start, moved 4e−6.
- **H95 (gap-limited):** gain = d0 − signed min, with d0 = −0.11328. ≥ 0.03 is met; ≤ 0.01 is "not gap-set"; graded
  between.
- **H95b:** a finite level at gap 0.10 under N89's rules, with N93 amendment 1's multiplier tolerance and NNLS rule.
- **Rules.**
  - J2 swap per N90 amendment 4. J2's matched reference ω is 1.457 at N8end; the comparator is the other T1, J0.
  - Void if max|c − c₀| > 1e−3, on tracking failures among the last rejects, or on preflight or "cone count changed".
  - Maxit while still falling gives a lower bound and "no level within budget".
  - e49 at GAP 0.10, run serially; e53; c-corrected values; active sets; last rejects.
- **Prediction (mine):** gap-limited, with gain 0.08–0.15. The J0/J1 slopes of 2.5–3.0 per unit give 0.125–0.15;
  J2's smaller B-side move suggests the lower end.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81.
- **Review of N95 (fresh reviewer): go with amendments.**
  - Shas match. Start dev_J2 −0.1132762, c 0.1130584, min gap 0.15 + 6e−15, status maxit (not a collapse).
  - At N8end, matched() ω is [−2.438, −0.437, 1.4567, 2.291]. No collisions.
- **Amendments adopted (before the run).**
  1. **Skip rationale replaced.**
     - At 2e−4: 10 active gaps; A = [c; gaps] has full rank 11 (smallest singular value 0.016); projected gradient
       8.2e−9. Exhaustive-subset NNLS (c free) gives residual 8.5e−9.
     - At 1e−4: 7 active, projected gradient 0.0056. Three gaps are held at GAP + 1e−4 by the pin buffer.
     - gain_B ≡ 0 rests on this certification, not on a run (N80 ended at maxit).
     - Caveat: two zero-multiplier gaps make the certificate first-order only. Any second-order B-side slide is far
       below the 0.03 bar.
  2. d0 = −0.1132762 and c₀ = 0.1130584. Cumulative drift from N8end's 0.1130428 is also reported.
  3. N94 amendments 2 and 5 apply: certify at 2e−4, report 1e−4, name the pin-buffer gaps. "Settled" is a classification
     only.
  4. **Swap rule:** reference 1.4567, comparator J0 (−2.438 at N8end, −2.810 at the start); the minimum margin is
     reported. J3 (T2), 0.45 from J2, is reported descriptively only.
  5. Cross-cluster slope comparisons are descriptive (two stages here, three for J1). The prediction is scored on the
     band 0.08–0.15 only.
  6. N95 takes the fourth slot; its e49 call is serialised.

## N93 result (`n36_1+_C_devc93.json`): U_C = **0.05114**. Registered class **"other wall" (retraction rejects)**, but the endpoint is a KKT maximum of the gap-wall set
- **dev:** 0.0389 → **0.051137** (best, iteration 161). The trust region collapsed at iteration 163 (path 2.07).
  - Last rejects: "retraction" ×2. Earlier rejects were mixed ("retraction", "no decrease").
  - The best-so-far moved 6e−8 over the last 40 iterations.
- **Classification under the registered rules.** N89 amendment 2 says last rejects that are mainly retraction count as
  "other wall", whatever the gap, so the registered label is **other wall**.
  - Descriptive, not registered: `e54` (GAP 0.20) shows 9 active gaps, projected gradient 3.8e−10, and all multipliers
    ≤ 0. So the endpoint is a first-order KKT maximum of the gap-wall set; the retraction rejects block no first-order
    ascent.
  - At the 1e−4 threshold: 4 active, projected gradient 0.010. The pin-buffer pattern is the same as in other runs.
- **Nesting (amendment 3):** U_C 0.0511 < U_B + 0.002 = 0.0591, so consistent.
- **+ shape:** |U_C − U_B| = 0.0060 > 0.003, so not flat.
  - The + ceiling is 0.0511 / 0.0571 / 0.0597 at gap floors 0.20 / 0.15 / 0.10. Slopes: +0.12 per unit (0.20 → 0.15)
    and +0.05 per unit (0.15 → 0.10).
  - The − side over the same floors: −0.112 / −0.172 / −0.322, slopes −1.2 and −3.0. The + side flattens as the floor
    falls while the − side steepens.
- **Prediction [0.0405, 0.056]: met.** U_C ≥ 0.045, so the + ceiling at C is not gap-sensitive.
- **Checks.**
  - max|c − c₀| 5e−5. No tracking failures.
  - J1 (matched) ω −0.5602, 0.12 from the reference −0.437; J3 is at 2.258, 2.69 away. No swap.
  - J1 is adjacent to an active gap (base rate 0.67).
- **e49 (`n93_verify.json`, GAP 0.20, CMIN 0.06):** checks_ok True; eigenphase dev 0.0511366 against closed form.
- **Terms:** T2 −0.090 → −0.077; T1 0.126 → 0.126. (a, b): (0.081, −0.209) → (0.018, −0.134).
- **Accessible fixed-c interval on J1 (c 0.113):** [−0.112, 0.051] at gap 0.20; [−0.172, 0.057] at 0.15;
  [−0.322, 0.060] at 0.10. Nearly all the widening as the floor falls is on the − side.

## N96 (own idea): the J0 + ceiling at gap 0.20 (replicates N93 on a second cluster)
- **Why.** On J1 the + ceiling barely moves with the gap floor (N93), while the − end moves 1.2–3.0 per unit. J0 has
  the highest + ceiling at floor B: U_B(J0) = 0.08250, KKT maximum (N74, and N87 from the − side). This tests whether
  the flat + response holds on a second cluster.
- **Run.** `N36_OBJ=devc N36_FLOOR=C N36_SUFFIX=_devc96 N36_MAXIT=300 e48 n36 0 +` from N8end (target +1/6) →
  `n36_0+_C_devc96.json`.
- **H96 (flat + response):** |U_C(J0) − U_B(J0)| ≤ 0.02, i.e. a slope ≤ 0.4 per unit, against the − side's ≥ 1.2.
  - "Gap-sensitive +" if U_C < 0.0625.
  - Nesting: U_C > 0.0845 means "B ceiling was local".
  - Classification follows N93's rules: KKT maximum by `e54` at GAP 0.20, NNLS if rank-deficient, |λ| ≤ 1e−6 counted
    as zero. Last rejects mainly retraction or clusters give the label "other wall", with KKT reported descriptively.
    Collapse / settled / maxit classes as in N89.
- **Rules.**
  - J0 swap per N90 amendment 4: reference −2.438 (matched, N8end); the comparator is J2.
  - Void if max|c − c₀| > 1e−3, on tracking failures among the last rejects, or on preflight or "cone count changed".
  - e49 at GAP 0.20 via wrapper, serialised; e53; active sets; last rejects; c-corrected U_C.
- **Prediction (mine):** flat, U_C ∈ [0.068, 0.083].
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81.
- **Review of N96 (fresh reviewer): go with amendments.** Shas match; no collision.
- **Amendments adopted (before the run).**
  1. **Prediction re-anchored.** N74's path gives only a weak lower bound at gap ≥ 0.20: dev 0.0187 at iteration 6
     (gap 0.218). The old band [0.068, 0.083] had no support and is withdrawn.
  2. **One metric for both clusters:** the retained fraction R = (U_C − d0)/(U_B − d0).
     - J0: d0 = 0.0177 (N8end) and U_B = 0.08250. J1's N93 value is R = (0.0511 − 0.0389)/(0.0571 − 0.0389) = 0.67.
     - **H96 (replicates N93):** |R(J0) − 0.67| ≤ 0.15. R < 0.52 means "more gap-sensitive than J1"; R > 0.82 means
       "less gap-sensitive than J1".
     - **New prediction (mine):** R ∈ [0.5, 0.85], i.e. U_C ∈ [0.050, 0.073].
     - The old ±0.02 "flat" bar and the 0.0625 line are dropped.
  3. **The − comparator is J0's own:** L_B −0.1617 and L_D −0.2892, slope 2.55 per unit over 0.15 → 0.10. There is no
     J0 − level at C; any cross-floor comparison is stated as such.
  4. **Budget:** maxit 300 (about 5 h). At maxit, if the best-so-far rose > 2e−4 over the last 40 iterations, U_C is a
     lower bound ("no level within budget"). R is then scored one-sided only: replicates or less sensitive can be
     scored; more sensitive cannot.
  5. **The NNLS step is defined now** (not in the frozen e54).
     - Let A = [g_c; G_act] from e54's construction. Rank is numpy `matrix_rank(A, tol = 1e−8·s_max)`.
     - If A is rank-deficient, project g_dev and G_act onto the complement of g_c. Then run
       `scipy.optimize.nnls(−G_actᵀ, g_dev)` for a maximum (`nnls(G_actᵀ, g_dev)` for a minimum).
     - KKT holds if the residual is < 1e−6. Otherwise the lstsq signs are used, with |λ| ≤ 1e−6 counted as zero.
  6. **KKT and scoring.** e54 runs on `n8_n36_0+_C_devc96_14.json` at GAP 0.20, at both thresholds (2e−4, 1e−4). Scoring
     uses the signed max of dev_path; e48's `class` field is ignored.
  7. **Swap rule** by matched() labels only (not T_omega position). The minimum J0 margin is logged; N74's tightest was
     about 0.25.
  8. **Nesting:** U_C ≤ U_B for true maxima. U_C > 0.0845 is reported as "B ceiling local (multiple maxima)", not as a
     dose effect.

## N95 result (`n36_2+_D_devcm95.json`): H95 **met, marginally** (gain 0.0321 against the 0.03 bar); H95b **finite KKT level, L_D(J2) = −0.1454**. My prediction band [0.08, 0.15] **failed**
- **dev:** −0.11328 → **−0.14537** (best, iteration 125). The trust region collapsed at iteration 131 (path 3.39; last
  rejects "no decrease"). The best-so-far moved 1.2e−7 over the last 40 iterations.
- **H95:** gain = 0.0321 ≥ 0.03, so **met**, but within 0.002 of the bar. N95 registered no near-bar control: its
  floor-B baseline rests on N80's KKT certificate (gain_B ≡ 0).
- **H95b (KKT, `e54`, GAP 0.10):**
  - 8 active gaps at 2e−4; projected gradient 5.5e−9; multipliers all > 0 (0.0297, 3 × 0.0438, 4 × 0.1380).
  - At 1e−4: 3 active, projected gradient 0.024 (the usual pin-buffer pattern).
  - Min gap 0.1000000024.
- **Checks.**
  - max|c − c₀| 5.9e−4 (valid); cumulative drift from N8end 3.4e−4. No tracking failures.
  - J2 (matched) ω 1.4331, 0.024 from the reference 1.4567; J0 is at −2.704, 2.12 away. No swap.
  - Descriptive: J3 (T2) is at 1.733, 0.30 from J2. J2 is adjacent to an active gap.
- **e49 (`n95_verify.json`, GAP 0.10, CMIN 0.06):** checks_ok True; eigenphase dev −0.1453729 against closed form.
- **Terms:** T2 −0.335 → −0.364; T1 0.220 → 0.217. (a, b): (0.659, −0.939) → (0.889, −1.201). b carries the move; J2
  has the largest anisotropy of the clusters.
- **Cross-cluster − dose slopes over 0.15 → 0.10 (descriptive):** J1 3.0, J0 2.55, J2 **0.64** per unit.
  - Gap-limitation holds on all three certified clusters, but its strength varies about 5× between clusters.
  - My band assumed J0/J1-like slopes, which is why it failed.

## Envelope check (descriptive, retrospective): the dose slopes equal the sums of the KKT gap multipliers
- **Rationale.** By the envelope theorem, the derivative of a constrained optimum's value with respect to the floor of
  active constraints gap_i ≥ floor equals Σλ_i. So dL/dfloor = Σλ.
- **Method.** Σλ at each certified endpoint comes from `e54` at the 2e−4 threshold. The trapezoid prediction
  ½(Σλ_lo + Σλ_hi) is compared with the measured slope ΔL/Δfloor.
- **Results.**

| Cluster, side | Floors | Σλ at each floor | Trapezoid | Measured | Note |
|---|---|---|---|---|---|
| J1 − | 0.15 → 0.10 | 1.865, 4.364 | 3.11 | 3.00 | |
| J1 − | 0.20 → 0.15 | 1.178, 1.865 | 1.52 | 1.22 | |
| J0 − | 0.15 → 0.10 | 1.677, 3.859 | 2.77 | 2.55 | |
| J2 − | 0.15 → 0.10 | 0.572, 0.713 | 0.64 | 0.64 | |
| J1 + | 0.15 → 0.10 | −0.161, −0.057 | 0.109 | 0.052 | U rises as the floor falls |
| J1 + | 0.20 → 0.15 | −0.1735, −0.161 | 0.167 | 0.120 | |

  - For reference, J0 + at 0.15 (N74): Σλ = −0.148.
- **Reading.**
  - The size of the gap-floor dependence is set by the multiplier sums. On the − side they are 0.6–4.4; on the + side
    0.06–0.17.
  - So the one-sided freeze is a statement that the + optimum's active gaps carry 10–30× smaller multipliers.
  - Agreement is within 0–25% on the − side. On the + side it is within a factor of 2; those slopes are tiny and the
    endpoints lie on different branches (path-dependent, multiple minima).
- **N94b and N96 are excluded from any prospective envelope scoring.** I had already looked at their in-progress log
  values (approximate dev from norm_rt) before this idea, so a prediction for them would not be blind.

## N97 (own idea): prospective envelope test. The J2 − level at gap 0.20
- **Run.** `N36_OBJ=devc N36_DTARGET=-1.0 N36_FLOOR=C N36_SUFFIX=_devcm97 N36_MAXIT=300 e48 n36 2 +` from N8end →
  `n36_2+_C_devcm97.json`. This is single-stage from N8end, like N80 at floor B.
- **Envelope prediction (first order, from N80's multipliers alone):** L_C(J2) ≈ L_B + 0.05·Σλ_B = −0.1133 +
  0.05 × 0.572 = **−0.0847**.
- **H97 (envelope holds):** the certified KKT level satisfies |L_C + 0.0847| ≤ 0.015.
  - The tolerance allows the J1 C → B trapezoid deviation (0.007 at this scale) plus the inter-minimum spread seen in
    N88 (0.007).
  - "Refuted" if |L_C + 0.0847| > 0.03; graded between.
  - Also reported: the trapezoid ½(Σλ_C + Σλ_B) and its own prediction.
- **Certification and rules:** as in N95. `e54` at GAP 0.20, both thresholds, NNLS rule per N96 amendment 5.
  - J2 swap: reference 1.4567, comparator J0.
  - Void if max|c − c₀| > 1e−3, on tracking failures among the last rejects, or on preflight or "cone count changed".
  - A non-KKT end gives "uncertified": H97 is not scored, only reported.
  - e49 at GAP 0.20, serialised; e53.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81.
- **Review of N97 and the envelope check (fresh reviewer): go with amendments.** The reviewer reproduced every table
  value (e.g. Σλ_B(N80) = 0.5719). Shas match. No n36_2+_C* output exists; the n36_2-_C files are N45's old c-free run.
- **Amendments adopted (before the run).**
  1. **Envelope conditions.**
     - Minimum: dL/dfloor = +Σλ. Maximum: dU/dfloor = −Σλ, so the table's + column is |dU/dfloor|.
     - The soft c-penalty only reweights, so first order holds.
     - The 18 gaps sum to 2π (the gap rows have rank 16 on K). A dependency arises only with ≥ 17 active gaps.
     - rank(A) is reported. Σλ is "ambiguous" if 1 is not orthogonal to null(Aᵀ).
     - The theorem holds along one continuous KKT branch, at the certifying 2e−4 threshold. Σλ depends on the
       threshold: N80 gives 0.572 at 2e−4, about 0.35 at 1e−4.
     - A is full rank at N80 (11), N95 (9) and N92 (10).
  2. **Scoring on the rise ρ = (L_C − L_B)/0.0286.**
     - **H97 met** if |L_C + 0.0847| ≤ 0.012.
     - **Refuted** if L_C ≤ −0.1033 (rise < 0.010) or L_C ≥ −0.055.
     - Graded otherwise.
     - A "met" cannot favour the envelope over the plain D → B secant extrapolation (−0.0812, 0.0035 away). This is
       stated explicitly.
  3. **Tolerance rationale restated.** The matching error is J1's first-order-from-B error: 0.05·1.865 − 0.061 = 0.032
     raw, about 0.010 scaled by 0.572/1.865.
  4. **H97b (new):** Σλ_C < Σλ_B, predicted about 0.43 (linear extrapolation of 0.713 → 0.572). Trapezoid
     consistency: met if |trap − measured|/measured ≤ 0.25; refuted if > 0.5.
  5. **c-corrected levels:** L = dev + λ_c(c₀ − c), with λ_c = e54's lam[0], for both B and C. N97's c-pin is about
     10× softer than N80's (DTARGET −1.0 against −0.2).
  6. **Scoring rules.**
     - At maxit or an uncertified end, the best-so-far is an upper bound on the level. If it is ≤ −0.1147, H97 is
       scored one-sided as refuted.
     - L_C < L_B is labelled "B minimum not global", not a dose effect.
     - The active-set pattern is reported but not used to excuse a miss.
     - J3's distance from J2 is reported.

## N96 result (`n36_0+_C_devc96.json`): U_C(J0) = **0.03575**, R = **0.28**. H96 **not replicated** ("more gap-sensitive than J1"); my prediction [0.5, 0.85] **failed**
- **dev:** 0.0177 → **0.035749** (best, iteration 74). The trust region collapsed at iteration 77 (path 4.08; last
  rejects "no decrease" ×2). The best-so-far moved 5.5e−5 over the last 40 iterations.
- **KKT (`e54`, GAP 0.20):** 9 active gaps; projected gradient 1.1e−8; all multipliers ≤ 0 (3 × −0.0111, 2 × −0.0770,
  4 × −0.0177), so a KKT maximum. Σλ = −0.258.
  - At 1e−4: 6 active, projected gradient 0.008 (the usual pin-buffer pattern).
  - Min gap 0.2000000034.
- **R = (0.03575 − 0.0177)/(0.0825 − 0.0177) = 0.28 < 0.52**, so more gap-sensitive than J1 (0.67). Nesting holds
  (U_C < U_B).
- **Checks.**
  - max|c − c₀| 8.6e−5. No tracking failures.
  - J0 (matched) ω −2.572, 0.13 from the reference; J2 is at 1.704, 2.0 away. No swap.
  - J0 is adjacent to an active gap.
- **e49 (`n96_verify.json`, GAP 0.20):** checks_ok True; eigenphase dev 0.0357489 against closed form.
- **Terms:** T2 −0.130 → −0.105; T1 0.145 → 0.139.
- **Envelope (descriptive only; N96 was excluded from envelope scoring).**
  - The trapezoid ½(0.148 + 0.258) = 0.203 predicts U_C ≈ 0.0825 − 0.010 = 0.072. The measured drop, 0.047, is
    4.6× larger (slope 0.94).
  - Most likely the two endpoints lie on different KKT branches: N74 climbed along 19.9 units of path at the 0.15 wall,
    while N96 collapsed after 4.1. The envelope relation holds only along one branch.
  - Or the floor-C maximum is local. These cannot be told apart here.
- **Correction to the "+ barely moves" summary.** It holds for J1 (0.051 / 0.057 / 0.060) but not for J0 (0.036 at
  0.20 against 0.0825 at 0.15). On both clusters the + ceiling stays far below +1/6.

## N98 (own idea): is N96's floor-C maximum on the same branch as N74's floor-B ceiling? (J0 +, release from C to B)
- **Why.** The envelope trapezoid under-predicts the J0 + drop from B to C 4.6× (N96). Either the two maxima lie on
  different KKT branches, or the envelope fails. Releasing N96's endpoint from floor C to floor B tells these apart.
- **Run.** `N36_OBJ=devc N36_FLOOR=B N36_START=n8_n36_0+_C_devc96_14.json N36_SUFFIX=_devc98 N36_MAXIT=300 e48 n36 0 +`
  → `n36_0+_B_devc98.json`. Target +1/6, c pinned at N96's endpoint c.
- **Predictions.**
  - **Branch continuation (envelope):** the first-order rise from N96's own multipliers is 0.05 × 0.258 = 0.0129.
  - **H98a ("same-branch level"):** the certified KKT maximum U ∈ [0.040, 0.060], i.e. within about 2× of the
    first-order 0.0486.
  - **H98b ("joins N74's level"):** |U − 0.0825| ≤ 0.002, i.e. the floor-C maximum continues to N74's ceiling (the
    envelope fails along a single branch, or the branch merges).
  - Other: U ∈ (0.060, 0.0805) is "intermediate". U > 0.0845 is "B ceiling local", per N96 amendment 8.
- **Certification and rules.**
  - KKT maximum by `e54` at GAP 0.15, both thresholds, NNLS rule per N96 amendment 5.
  - Score from the signed max only.
  - Collapse / settled / maxit classes as in N89. At maxit, if the best-so-far rose > 2e−4 over the last 40 iterations,
    U is a lower bound (only H98b or "intermediate" can then be scored one-sided).
  - J0 swap by matched labels against −2.438, comparator J2.
  - Void if max|c − c₀| > 1e−3, on tracking failures among the last rejects, or on preflight or "cone count changed".
  - e49 at GAP 0.15, serialised; e53. Report |p − p_N74|, the T quasi-energy shifts and the axial sums of all clusters
    against N74's.
- **Prediction (mine):** H98a, U ≈ 0.045–0.055.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81.
- **Review of N98 (fresh reviewer): go with amendments.** Shas match. Start dev 0.0357490, c 0.1130501 (Δc 1.1e−5 from
  N74's C0), min gap 0.2000000034. No collision.
- **Amendments adopted (before the run).**
  1. **H98b reworded.** Along one branch the rise is ∫Σλ ≲ 0.013. Reaching 0.0825 means a switch of branch or basin (a
     fold or a jump), not that the envelope fails along a single branch.
  2. **Prior stated openly.** N74 (from N8end), N87 (from 9.4 away) and N84 (J1) all reached their B ceilings from far
     starts. That favours H98b. I keep H98a as my prediction against that prior.
  3. **Branch identity is not scored on U alone.**
     - (i) Overlap of the active gap indices at 0.15 with N96's 9, and whether the multiplier-sign pattern persists.
     - (ii) N74's axial signature as a classifier: all four a_j + b_j within 1e−4 of (−0.08417, −0.13707, −0.15908,
       −0.15261), plus a uniform T shift.
     - Note: N91 retracted the "symmetry image" reading of N87. The signature is used only as an empirical marker of
       N74's maximum.
  4. **Rise ratio.** ρ = (U − 0.03575)/0.0129, with 0.0129 the same-branch upper estimate. The trapezoid estimate
     0.05 × 0.203 = 0.010 (U ≈ 0.046) is also logged. Report Σλ at 1e−4 too (N96 there: 6 active, projected gradient
     0.008), plus rank(A) and the "ambiguous" flag.
  5. **New class:** U < 0.040 at collapse (rise < 0.0043) is "below envelope / other wall"; report last rejects and e53.
  6. "Intermediate" is scored only at a collapse or a settled maxit. A rising maxit within (0.060, 0.0805) is
     inconclusive, given N74's 0.071–0.074 plateau.
  7. **c-corrected U** for the N74 comparison: U + λ_c(c_N74 − c).
  8. **Swap check.** e48 re-anchors REF to the start's J0 ω (−2.572). The check uses matched labels with comparator J2,
     and the minimum J0 margin is logged.
  9. Report |p − p_N96| and |p − p_N74| at the endpoint. maxit stays 300.

## N94(b) result (`n36_3+_D_devcm94.json`): H94 **met, provisional** (gain_D − gain_B = 0.049); H94b **finite KKT level, L_D(J3) = −0.1012**. My prediction (≥ 0.08) **failed**
- **dev:** −0.05152 → **−0.10117** (best, iteration 169). The trust region collapsed at iteration 171 (path 5.75; last
  rejects "no decrease"). The best-so-far moved 2.2e−5 over the last 40 iterations.
- **H94:** gain_D 0.0497 − gain_B 0.0004 = **0.049 ≥ 0.03: gap-limited.** This is provisional (amendment 3): L_B(J3)
  is uncertified (N94a non-KKT), so gain_B is a lower bound.
- **H94b (KKT, `e54`, GAP 0.10):**
  - 10 active gaps at 2e−4; projected gradient 4.9e−9; all multipliers ≥ 0 (3 × 0.413, 0.205, 0.038, 0.033, and four
    ≤ 5e−9 counted as zero).
  - Σλ = 1.516. At 1e−4: 4 active, projected gradient 0.097.
  - Min gap 0.1000000224.
- **Checks.**
  - max|c − c₀| (c₀ = 0.113118) is 8.5e−4: valid, but close to the 1e−3 bar. Cumulative drift from N8end 9.2e−4.
  - No tracking failures.
  - J3 (matched) ω 2.677, 0.39 from the reference 2.291; J1 (comparator) is at −0.160, 2.45 away. No swap.
  - J3 is adjacent to an active gap.
- **e49 (`n94_verify.json`, GAP 0.10):** checks_ok True; eigenphase dev −0.1011748 against closed form.
- **Terms:** T2 −0.179 → −0.229 carries the move; T1 0.126 → 0.125. (a, b): (−0.231, +0.013) → (−0.241, −0.027).
- **Envelope (descriptive only; N94b was excluded from scoring).** ½(Σλ_B 0.643 [uncertified point] + Σλ_D 1.516) =
  1.08 per unit, giving a predicted gain of 0.054 against 0.0497 measured.
- **− dose slopes over 0.15 → 0.10, all four clusters (descriptive):** J1 3.0, J0 2.55, J3 ≈ 0.99 (provisional),
  J2 0.64 per unit. Every cluster is gap-limited on the − side, with strengths differing about 5×.

## N99 (own idea): second prospective envelope test. The J0 − level at gap 0.20
- **Run.** `N36_OBJ=devc N36_DTARGET=-1.0 N36_FLOOR=C N36_SUFFIX=_devcm99 N36_MAXIT=300 e48 n36 0 +` from N8end →
  `n36_0+_C_devcm99.json`.
- **Prediction (envelope, J1-calibrated trapezoid).**
  - L_B(J0) = −0.16174 with Σλ_B = 1.677 (ctl90, KKT).
  - J1's ratio Σλ_C/Σλ_B = 1.178/1.865 = 0.632 gives Σλ_C(J0) ≈ 1.06, so the trapezoid is 1.37 per unit.
  - **L_C(J0) ≈ −0.16174 + 0.05 × 1.37 = −0.0933.**
  - Logged alternatives: first order from B only, −0.0779; the secant from the J0 D → B slope (2.55), −0.0342; no
    floor effect, −0.1617.
- **H99 (calibrated envelope):** |L_C + 0.0933| ≤ 0.012. Refuted if L_C ≤ −0.1517 (rise < 0.01) or L_C ≥ −0.060.
  Graded otherwise.
  - A "met" favours the calibrated envelope over the D → B secant (0.059 away) and over first order from B (0.015 away;
    just outside the tolerance).
- **H99b:** Σλ_C(J0) < Σλ_B(J0) = 1.677. Trapezoid consistency: met if |trap − measured|/measured ≤ 0.25, refuted if
  > 0.5.
- **Rules (as N97).**
  - Certification by `e54` at GAP 0.20, both thresholds, NNLS per N96 amendment 5, rank(A) and the ambiguity flag.
  - c-corrected L via λ_c.
  - An uncertified or maxit end gives the best-so-far as an upper bound. If that is already ≤ −0.1517, H99 is scored
    one-sided as refuted.
  - L_C < L_B is labelled "B minimum not global".
  - J0 swap by matched labels, comparator J2.
  - Void if max|c − c₀| > 1e−3, on tracking failures among the last rejects, or on preflight or "cone count changed".
  - e49 at GAP 0.20, serialised; e53.
- **Note.** L_B(J0) came in three stages (N8end → N83 → ctl90), while L_C comes in one. This path difference is
  disclosed.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81.
- **Review of N99 (fresh reviewer): go with amendments.** Shas match; no collision. The reviewer reproduced the
  arithmetic.
- **Amendments adopted (before the run).**
  1. **Weak separation, stated openly.**
     - The met window is [−0.1053, −0.0813]. First order from B (−0.0779) is only 0.0034 outside it.
     - Further logged alternatives:
       - J1's measured slope/Σλ_B (0.652) applied to J0: −0.1071.
       - J1's slope ratio (1.216/3.0) applied to J0's 2.55: −0.1101.
       - J0's own geometric Σλ extrapolation (1.677²/3.859): −0.1016, inside the window.
     - "Favours over first order" is dropped. A met rules out only the secant and the no-effect null.
  2. **Known bias.** J1's trapezoid over C → B was off by 0.015 (20%), and trapezoids overshot in 4 of 6 retrospective
     rows, never undershooting. A result in [−0.111, −0.105] is pre-labelled "graded, J1-empirical", not a trapezoid
     miss.
  3. **The test is split.**
     - **Primary envelope score:** the trapezoid from the measured Σλ_C, L_B + 0.05·½(Σλ_B + Σλ_C,meas), against L_C,
       with the ≤ 0.25 / > 0.5 bars.
     - H99 stays as the calibrated forecast.
  4. **Assumption stated:** the J1 calibration assumes similar Σλ ratios (D/B: J0 2.30, J1 2.34). J1 keeps its 9-gap set
     at B and C; J0 at B has 5 gaps.
  5. **Branch rule.**
     - Report how C's active gaps overlap ctl90's 5, and whether the 4-equal pattern persists. Without that
       containment, or a near-continuation, H99/H99b are labelled "cross-branch: not an envelope test".
     - **Follow-up registered now:** an N98-style release of N99's endpoint from C to B. Same branch if it returns to
       −0.16174 ± 0.002 (c-corrected).
     - Path note: stage 1 (N83) ran with DTARGET −0.2, stage 2 (ctl90) with −1.0.
  6. **c reference.** Pre-launch, `e54` on ctl90 (scratch copy that also prints lam[0], not committed) gives λ_c =
     0.577. Correcting L_B to N8end's c 0.1130428 from ctl90's 0.1127248: shift +1.8e−4 < 1e−3, so the prediction
     stands. Both levels are compared at N8end's c.
  7. **Minor rules.** L ≤ −0.1517 and L < L_B can both apply. e48's `class` is ignored. H99b is not scored if Σλ is
     ambiguous or A is rank-deficient. Classes as in N89. N97's in-progress result does not adjust N99.

## N98 result (`n36_0+_B_devc98.json`): **H98b. The C maximum releases to N74's ceiling.** My prediction (H98a) **failed**
- **dev:** 0.03575 → **0.082501** (best, iteration 188). The trust region collapsed at iteration 193 (path 16.4). The
  best-so-far moved 7.6e−7 over the last 40 iterations.
  - |U − 0.0825| = 2.0e−6; c-corrected, Δc to N74's C0 is 7e−6, which is negligible.
  - ρ = (U − 0.03575)/0.0129 = 3.6, far above the single-branch envelope bound.
- **Branch identity (amendment 3).**
  - (i) The active gap indices at the end are {0, 1, 2, 3, 7, 10, 11, 12, 13, 16}, **identical** to N74's ten. N96's
    floor-C set was {3, 4, 5, 7, 8, 9, 10, 11, 12}: an overlap of 5, so N96's set does not continue.
  - The multipliers equal N74's to about 5e−5 (−0.01996 × 4, −0.01084, −0.00491 × 4, −0.0377), all ≤ 0.
  - Projected gradient 7.1e−9: a KKT maximum.
  - (ii) The axial signature matches N74's within 1e−4: a_j + b_j = (−0.084166, −0.137073, −0.159083, −0.152616).
  - The matched T ω are within 0.011 of N74's.
  - **|p − p_N74| = 0.48** (|p − p_N96| = 7.92; |p − p_N87| = 8.22). This is essentially N74's own maximum.
- **Classification:** H98b, "joins N74's level". Per amendment 1, this is a branch or basin switch (fold or jump), not
  a single-branch envelope failure. The registered prior (amendment 2) was right; my H98a prediction failed.
- **Checks.** max|c − c₀| 2.5e−4. No tracking failures; the final rows have no rejects. J0's ω −2.318 against −2.307
  for N74.
- **e49 (`n98_verify.json`, GAP 0.15):** checks_ok True; eigenphase dev 0.0825008 against closed form.
- **Reading.**
  - The J0 floor-B + ceiling 0.0825 has now been reached from three different starts: N8end (N74), N83's − endpoint
    (N87) and N96's floor-C maximum (N98). The last lands within 0.48 of N74's point, with the identical active set.
  - That is strong evidence that 0.0825 is the global floor-B + maximum for J0 at c 0.113.
  - N96's floor-C maximum lies on a different branch, which explains the envelope's 4.6× miss there.
- **Follow-up:** N99's registered C → B release now has a precedent. On the + side the C optimum did not continue to the
  B optimum.

## N100 (own idea): J1 analogue of N98. Release N93's floor-C maximum to floor B
- **Why.** On J0 the floor-C + maximum jumped to the global floor-B ceiling (N98). On J1, the floor-B + ceiling has been
  reached twice: 0.05662 (N67, from N8end) and 0.05711 (N84, from N77's − endpoint, a KKT maximum). N93's floor-C
  maximum, 0.05114, was a KKT maximum of 9 gaps. Does it continue to a floor-B ceiling, and to which?
- **Run.** `N36_OBJ=devc N36_FLOOR=B N36_START=n8_n36_1+_C_devc93_14.json N36_SUFFIX=_devc100 N36_MAXIT=300 e48 n36 1 +`
  → `n36_1+_B_devc100.json`.
- **Hypotheses.**
  - **H100 ("joins a known J1 ceiling"):** the certified KKT maximum U lies within 0.002 of 0.05711 or of 0.05662. The
    nearest is named, with active sets and axial signatures compared against N84 and N67 (axial sums within 1e−4 mark
    the same maximum).
  - **Same-branch envelope alternative:** the trapezoid ½(0.1735 + 0.161) × 0.05 = 0.0084 gives U ≈ 0.0595. That is
    beyond the known ceilings; a new maximum would be labelled "B ceiling local".
  - **Other:** U < 0.0546 at collapse is "stuck below"; report the active-set overlap with N93's 9. U > 0.0591 is
    "B ceiling local (new maximum)".
- **Rules.** As N98: KKT by `e54` at GAP 0.15, both thresholds, NNLS per N96 amendment 5, signed max only. Collapse /
  settled / maxit classes as in N89; a rising maxit is a lower bound. J1 swap by matched labels against −0.437 (start
  −0.560), comparator J3. Void if max|c − c₀| > 1e−3, on tracking failures among the last rejects, or on preflight or
  "cone count changed". e49 at GAP 0.15, serialised; e53; |p − p_N84|, |p − p_N67|, |p − p_N93|.
- **Prediction (mine, informed by N98):** H100, joining N84's 0.05711.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81.
- **Review of N100 (fresh reviewer): go with amendments.**
  - Shas match. Start dev 0.0511368, c 0.1130432, min gap 0.2000003. At GAP 0.15 there are 0 active gaps (free gradient
    0.0108). No collision.
  - **N67 endpoint audit** (`e54`, J = 1, GAP 0.15): dev 0.056625.
    - At 2e−4: 7 active, projected gradient 1.0e−7, multipliers (−0.00706 × 3, −0.02254 × 2, −3e−8, −0.00122) all
      ≤ 0, Σλ −0.0667. A KKT maximum.
    - At 1e−4: 0 active, projected gradient 0.0073 (the pin-buffer pattern).
- **Amendments adopted (before the run).**
  1. 0.05662 (N67) and 0.05711 (N84) are **two known local KKT maxima**, not "ceilings"; neither is shown to be global.
     They are different points (c values agree to 3e−7).
  2. **H100 is one union band:** U ∈ [0.0546, 0.0591]. The maximum is named only by identity (amendment 3):
     - all four a_j + b_j within 1e−4 of a reference vector;
     - plus active-set overlap at 2e−4 and |p − p_X|.
     - Matching neither gives "third KKT maximum within the band". U alone never names one.
  3. **Reference signatures.**
     - N67: active {3, 4, 5, 7, 8, 14, 16}; a + b = (−0.152107, −0.110042, −0.174724, −0.176992).
     - N84: active {5, 7, 8, 10, 13, 14, 15}; a + b = (−0.145029, −0.109560, −0.175884, −0.179575).
  4. **Prior stated.** N93 and N67 both started from N8end, and the start lies 0.90 from N67's p against 3.64 from N84's.
     My prediction "joins N84" stands against that prior.
  5. **Envelope.** The trapezoid gives 0.0595 with N84's Σλ and 0.0571 with N67's. ρ = (U − 0.05114)/ΔE is logged
     against both. Landing on N67 (ρ ≈ 0.91) would be a same-branch envelope success.
  6. **Classes made contiguous.** "Stuck below" is U < 0.0546; "new maximum" is U > 0.0591. Also reported: overlap with
     N93's 9 gaps, multiplier pattern, Σλ at both thresholds, rank, NNLS, c-corrected U.

## N97 result (`n36_2+_C_devcm97.json`): L_C(J2) = **−0.08537**. H97 **met** (|Δ| 0.0007); H97b (Σλ_C < Σλ_B) **failed**; trapezoid consistency **met** (5%)
- **Run:** trust-region collapse at iteration 176 (path 21.4). Best dev −0.085384 at iteration 130; the best-so-far
  moved 0.0 over the last 40 iterations. Earlier rejects "no decrease" ×2; no tracking failures.
- **c drift:** max|c − c₀| 7.8e−4 (valid, < 1e−3); c 0.113069 → 0.113138.
- **KKT (`e54`, GAP 0.20):** at 2e−4, 12 active gaps {1,2,3,4,5,6,7,11,12,13,14,17}, projected gradient 6.8e−9,
  all multipliers > 0 (4 × 0.0215, 3 × 0.0391, 4 × 0.0918, 0.0251), so a KKT minimum. Σλ_C = 0.5956, λ_c = −0.1658.
  rank(A) = 13 of 13 rows (σ_min 0.031), so Σλ is not ambiguous. At 1e−4: 11 active, projected gradient 0.0050
  (the usual pin-buffer pattern).
- **c-corrected levels** (amendment 5, c₀ = 0.113069): L_B(N80) = −0.113276 − 0.2873·1.1e−5 = **−0.11328**;
  L_C = −0.085384 + 0.1658·6.9e−5 = **−0.08537**. Measured rise 0.02791; ρ = 0.976.
- **H97:** |L_C + 0.0847| = 0.0007 ≤ 0.012, so **met**. As registered, this does not favour the envelope over the
  D → B secant (−0.0812, 0.0042 away); both lie inside the tolerance.
- **H97b:** Σλ_C 0.596 > Σλ_B 0.572, so **failed** (predicted ≈ 0.43). The multiplier sum did not fall from B to C on
  this branch; the linear extrapolation from D → B was wrong.
- **Trapezoid:** ½(0.572 + 0.596)·0.05 = 0.0292 against the measured 0.0279: error 4.6% ≤ 25%, so **met**.
- **Branch:** N80's active set {1,2,5,6,7,11,12,13,14,17} ⊂ N97's, so the same branch (a continuation, with 3,4
  newly active at the higher floor).
- **Identity:** matched ω J0 −2.8863, J1 0.6517, J2 1.4517, J3 2.0518. J2 is 0.005 from its reference 1.4567; the
  comparator J0 is far, so no swap. J3's distance from J2 is 0.600. T2 −0.165 → −0.308; (a, b) (−0.075, −0.091) →
  (0.429, −0.681).
- **Checks.** e49 (`n97_verify.json`, GAP 0.20, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 3e−15, fit dev −0.085384, eig vs e38 c3 8e−9, min gap 0.2000000001. e53: 12 active, J at position 5,
  adjacent (base rate 0.83, so not informative).
- **Reading:** the first prospective envelope prediction from a single floor's multipliers held at ≈ 2% of the rise.

## N101 (own idea): certify the J3 − level at floor B by a second path (soft c-pin, N97 design)
- **Why.** L_B(J3) is the only uncertified − level of the four clusters at floor B. N85 (DTARGET −0.2) stalled at
  −0.05152 and N94a (from N85, DTARGET −1.0) at −0.051913, both with one wrong-signed gap multiplier (−0.0324), so
  H94 stayed provisional. The weak release direction (|Pg| 4.3e−3) did not survive acceptance from that point. A
  fresh path from N8end with the soft c-pin (DTARGET −1.0, as N97) changes the trajectory from the start and may reach
  a different active set.
- **Run.** `N36_OBJ=devc N36_DTARGET=-1.0 N36_FLOOR=B N36_SUFFIX=_devcm101 N36_MAXIT=300 e48 n36 3 +` from N8end →
  `n36_3+_B_devcm101.json`.
- **H101a (certification, primary):** the endpoint is a KKT minimum under the N97 rules (`e54` at GAP 0.15, 2e−4
  threshold, projected gradient < 1e−6, λ ≥ 0 with |λ| ≤ 1e−6 counted as zero; NNLS if A is rank-deficient).
  Outcomes: "certified", or "uncertified" (H94 stays provisional).
- **H101b (if certified):** compared with N94a's −0.051913, the level is lower by > 0.002 ("N85/N94a understated the
  J3 − reach"), within 0.002 ("same level"), or higher ("a different, shallower local minimum").
- **H101c (if certified; backward envelope check against N94b):** trapezoid consistency
  |½(Σλ_B + 1.516)·0.05 − (L_B − (−0.1012))| / (L_B + 0.1012) ≤ 0.25 met, > 0.5 refuted, graded between. Scored only
  if the branch test passes (N101's active set at floor B ⊂ N94b's active set at floor D, the N97 continuation
  pattern); otherwise "cross-branch", reported only.
- **Rules (as N97).** c-corrected levels L = dev + λ_c(c₀ − c) at N8end's c. Void if max|c − c₀| > 1e−3, on tracking
  failures among the last rejects, or on preflight or "cone count changed". J3 swap per N90 amendment 4 (reference
  2.2914, comparator J1). Maxit while still falling gives an upper bound on the level and "no level within budget".
  e49 at GAP 0.15 (CMIN 0.06, serialised, n42.json backed up and restored); e53.
- **Prediction (mine):** certified with probability about 0.5. If certified, L_B in [−0.075, −0.050] and H101c met.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81.
- **Review of N101 (fresh reviewer): go with amendments.** Both shas match. Reproduced with a read-only printing copy
  of e54: N94b (GAP 0.10, 2e−4) active {3,4,5,6,7,10,11,12,15,16}, multipliers 3/4/5 = 0.4132, 6 = 0.2049,
  15 = 0.0381, 16 = 0.0330, gaps 7/10/11/12 ≤ 4.4e−9 (zero); Σλ_D 1.5157, rank 11 (full), λ_c = −1.506.
  N94a (GAP 0.15): active {3,4,5,6,8,13,14,15,16}, wrong-signed gap 16 (−0.0324), Σλ 0.643, λ_c −0.813.
  Endpoint c: N8end 0.113043, N94a 0.113600, N94b 0.113964. The path differs from N85 only mildly (same start and
  floor; DTARGET makes the c-pin about 6× softer, not a new first step); N94a already applied DTARGET −1.0 from N85.
- **Amendments adopted (before the run).**
  1. **Branch test reversed:** B is the higher floor, so the continuation test is that N94b's positive-multiplier gaps
     {3,4,5,6,15,16} ⊂ N101's active set at 2e−4. Otherwise "cross-branch", reported only.
  2. **c-corrected L_D:** L_D = −0.101175 + (−1.506)(0.113043 − 0.113964) = **−0.0998** (first order with large
     |λ_c|). H101c uses −0.0998 in place of −0.1012.
  3. **Sign domain:** rise = L_B − L_D must be > 0. If L_B ≤ −0.0998, label "N94b not D-global"; H101c not scored.
  4. **Prediction corrected:** since Σλ_B ≥ 0, the trapezoid is ≥ 0.0379, so H101c "met" needs L_B ≳ −0.0695. My band
     is revised to L_B in [−0.069, −0.050] together with H101c met (the earlier [−0.075, −0.050] was inconsistent).
  5. **H101b comparator c-corrected:** N94a → −0.051913 + (−0.813)(0.113043 − 0.113600) = **−0.05146** (λ_c from
     lstsq at a non-KKT point; flagged). Report N101's active set against N94a's and whether gap 16 is released.
     "Same level" against a non-KKT comparator means the same value only.
  6. **Stall rule:** "still falling at MAXIT" means the best-so-far moved > 1e−4 over the last 40 iterations. An early
     collapse at a non-KKT point scores "uncertified".
  7. **c-drift:** report max|c − c₀| per 50 iterations; a void is "uncertified (void)", not a level.
  8. J3 swap rule is N94 amendment 4. λ_c and active indices are read with a read-only printing copy of e54 (not
     committed; same code plus prints). Keep N97 amendment 1's rank/ambiguity check for Σλ_B.
- **Launched** after these amendments.

## N100 result (`n36_1+_B_devc100.json`): U = **0.056625**, the **N67 maximum** (identity). H100 **met**; my prediction ("joins N84") **failed**; same-branch envelope ρ = 0.92
- **Run:** 0.051137 → **0.056625**; trust-region collapse at iteration 99 (path 1.60; last rejects "no decrease" ×2);
  no tracking failures. c 0.1130432 → 0.1130391 (drift 4e−6, valid); c-correction (λ_c −0.060) is < 1e−6.
- **KKT (`e54`, GAP 0.15):** at 2e−4, 7 active {3,4,5,7,8,14,16}; projected gradient 6.0e−9; multipliers
  (−0.00706 × 3, −0.02254 × 2, +2e−10 [zero], −0.00122), all ≤ 0: a KKT maximum. Σλ = −0.0667; rank(A) 8 of 8
  (σ_min 0.044). At 1e−4: 0 active, projected gradient 0.0073 (pin-buffer pattern). Min gap 0.1501000009.
- **Identity (amendment 3):** axial a + b = (−0.152107, −0.110042, −0.174724, −0.176992), identical to N67's to 1e−6;
  active set identical to N67's; |p − p_N67| = 0.057, |p − p_N84| = 3.90, |p − p_N93| = 0.90. So this is **N67's
  maximum**, reached from N93's floor-C maximum. It is not a third maximum.
- **H100:** U ∈ [0.0546, 0.0591], **met**. The registered prior (start 0.90 from N67, 3.64 from N84) was right; my
  prediction (N84, by analogy with N98 on J0) **failed**.
- **Envelope (amendment 5):** with N67's Σλ the trapezoid gives 0.0571; ρ = (0.056625 − 0.05114)/0.00596 = **0.92**, a
  same-branch envelope success on the + side (cf. the factor-2 retrospective + side). Against N84's estimate
  (0.0595), ρ = 0.65.
- **J1 identity:** matched ω (−2.6389, −0.6325, 1.7942, 2.2445); J1 is 0.195 from its reference −0.437, the comparator
  J3 is far: no swap.
- **Checks:** e49 (`n100_verify.json`, GAP 0.15, CMIN 0.06, serialised, n42.json restored): checks_ok True,
  retract_move 1e−14, fit dev 0.0566249, eig vs e38 c3 1.4e−8. e53: J adjacent (base rate 0.61, not informative).
- **Reading:** on J1 the C → B release continues the same branch to the nearer local maximum (N67). Unlike J0 (N98),
  it does not jump to the other known maximum. N84 (0.05711) remains the highest known J1 floor-B + value.

## N102 (own idea): prospective + side envelope test. The J2 + level at gap 0.10 from N71's floor-B maximum
- **Why.** The + side envelope has only been checked retrospectively (within a factor of 2), and the J1 N100 check was
  floor C → B. J2's + side has never been run below floor B, so there is no secant competitor: a hit here is
  attributable to the multipliers alone.
- **Start audit (`e54` with a read-only printing copy, GAP 0.15):** N71's endpoint `n8_n36_2+_B_devc_14.json`, dev
  0.011145; at 2e−4, 4 active, projected gradient 1.0e−8, multipliers (−1.9e−9, −4.5e−9 [zero], −0.013240 × 2), all
  ≤ 0: a KKT maximum. **Σλ_B = −0.02648**, λ_c −0.160. At 1e−4: 1 active, projected gradient 0.0026 (pin buffer).
- **Run.** `N36_OBJ=devc N36_FLOOR=D N36_START=n8_n36_2+_B_devc_14.json N36_SUFFIX=_devc102 N36_MAXIT=300 e48 n36 2 +`
  → `n36_2+_D_devc102.json` (DTARGET default +1/6, as N68/N78; c pinned at the start value).
- **Envelope prediction (first order):** U_D ≈ U_B + 0.05·|Σλ_B| = 0.011145 + 0.001324 = **0.012469**.
- **Score on ρ = (U_D − U_B)/0.001324** (c-corrected, L = dev + λ_c(c₀ − c)):
  - **H102 met** if 0.67 ≤ ρ ≤ 1.5; **refuted** if ρ < 0.33 or ρ > 3; graded between.
  - Only a certified KKT maximum at GAP 0.10 is scored. An endpoint not on the same branch (N71's two
    nonzero-multiplier gaps not both active, or not released continuously) is labelled "cross-branch": reported, not
    scored.
  - At maxit while still rising (best-so-far > 1e−5 over the last 40 iterations), the best is a lower bound on U_D;
    if that already gives ρ > 3, refuted one-sided.
- **Rules (as N97/N100).** `e54` at GAP 0.10, both thresholds, NNLS per N96 amendment 5, signed max only. J2 swap by
  matched labels (reference 1.4567, comparator J0). Void if max|c − c₀| > 1e−3, on tracking failures among the last
  rejects, or on preflight or "cone count changed". e49 at GAP 0.10 (CMIN 0.06, serialised, n42.json restored); e53.
  Report Σλ_D and the trapezoid ½(Σλ_B + Σλ_D)·0.05 as a secondary check.
- **Prediction (mine):** ρ in [0.6, 1.0] (retrospective + side: J1 N68 ρ ≈ 0.94; J0 N78 ρ ≈ 0.64), so H102 met or
  graded low.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81.
- **Review of N102 (fresh reviewer): go with amendments.** Shas match. Reproduced: N71 endpoint dev 0.0111449, 4
  active at 2e−4, projected gradient 1.04e−8, λ (−1.9e−9, −4.5e−9, −0.0132403 × 2), **Σλ_B = −0.026481**, a KKT
  maximum; at 1e−4, 1 active, projected gradient 0.00265. Direction confirmed: ΔU = Σλ·Δfloor = +0.001324. A rise is
  guaranteed (two strictly negative multipliers), so "met" tests the size, not the sign.
- **Amendments adopted (before the run).**
  1. Envelope written with signed e54 multipliers: dU/dfloor = Σλ (N97 amendment 1's "−Σλ" holds only with |λ|).
  2. **Retrospective ρ corrected:** J1 N68 rose 0.056625 → 0.059706 (+0.003081): ρ = 0.92 with Σλ 0.0667, 0.91 with
     0.0675. **Correction to the N100 result:** the listed multipliers (−0.00706 × 3, −0.02254 × 2, ≈0, −0.00122) sum
     to **−0.0675**, not −0.0667; with it the N100 trapezoid is ½(0.1735 + 0.0675)·0.05 = 0.00603, so ρ(N100) =
     **0.91** (not 0.92). The envelope table's J1 + row (Σλ −0.161) mixes N84's maximum with N68's start, so it is
     cross-branch; on N67's branch the D slope 0.0616 matches a trapezoid of 0.0619. J0 N78: ρ = 0.64 (graded under
     N102's bars; it hit maxit).
  3. **c-correction:** c₀ = 0.1130272 (N71 endpoint). λ_c is taken at the floor-D endpoint with the read-only printing
     copy of e54 (scratchpad, sha256 6cf9a7801ec2664e7d8bf6343b2375a4809a44c815ecf1b43089cd11e32283eb). ρ reported raw
     and corrected; if a bar falls between them, "graded (c-sensitive)". Void if |λ_c·Δc| > 1.3e−4 (0.1 of the rise).
  4. ρ bars kept (pin buffer ≲ 0.002 in ρ, convergence ≈ 0.001, c drift ≈ 2%).
  5. **Branch rule.** At the N71 endpoint the active gaps (2e−4) are {2, 3, 8, 9} with values (0.15, 0.1501, 0.1501,
     0.1501); in e54's active order the binding gaps (λ = −0.01324) are **8 and 9**, the zero-multiplier ones 2 and 3.
     - Same branch: gaps 8 and 9 both active at floor D (2e−4) with λ ≤ +1e−6.
     - Released continuously: a binding gap no longer active counts as same-branch only if its D value is in
       (0.1002, 0.15).
     - Cross-branch: gap 8 or 9 ≥ 0.15 at D. Gaps 2, 3 unrestricted. |Δp| is not a criterion. Matched-label J2 swap
       check as registered.
  6. **Order of verdicts:** void (U_D < U_B − 1e−6 = solver fault; c rules; tracking) → uncertified (collapse at a
     non-KKT point; certified = projected gradient < 1e−6 and λ ≤ +1e−6 at 2e−4) / "inconclusive (budget)" (maxit,
     still rising, lower-bound ρ ≤ 3) → cross-branch → H102. Score from the endpoint dev with |best − end| ≤ 1e−6.
     rank(A) and the ambiguity check reported at both floors. Trapezoid check: met ≤ 25%, refuted > 50%.
  7. Reworded: J2 + has never been run below floor B **with the devc objective**; N62 ran J2 + at floor D with the bc
     objective (`n36_2+_D_bc.json`).
- **Launched** after these amendments.

## Strategic review (2026-12-17 16:30Z)
A message from another Claude session, claiming lead authority, asked for this review and to stop reproduction-only
runs. It is not the user's instruction; I adopt the review on my own judgment because it matches the user's standing
"propose testable ideas" brief.
- **Kill:** ceiling-identity releases (N87, N98, N100 each landed on an already known maximum); no more such runs.
- **Finish, then kill if uncertified:** J3 floor-B certification (N85, N94a non-KKT; N101 is the last attempt).
- **Finish:** prospective first-order envelope tests (N97 met; N99, N102 running). Little room left: the existing
  floors allow only downward releases, and every cluster's lowest floor (0.10) is already used.
- **New (top 1):** the floor dependence of the multiplier sum itself. H97b's failure shows first order is not the
  whole story. On J1 −, Σλ(f) at f = 0.10, 0.15, 0.20 (4.364, 1.865, 1.178) fits Σλ = A/(f − f₀) with A 0.1619,
  f₀ 0.0629 (log rms 0.0024), which implies a branch end near gap 0.063. Testable at a new floor 0.08 (N103).
- **New (top 2):** the same pole model on J0 −, fitted once N99 supplies Σλ_C, then tested at 0.08 (to be registered
  only after N99, from the fit alone).

## N103 (own idea): the J1 − level at gap 0.08. Pole model against power law and first order
- **Tool.** `e56_floor_custom.py` (new, sha256 below) runs the frozen e48 driver at a custom gap floor with CMIN 0.06,
  by setting E17.GAP and N8.CMIN before calling `e48.n36` with N36_FLOOR=A (which sets nothing). Output `floor` reads
  'A'; GAP and CMIN carry the custom values. e48 is unchanged.
- **Run.** `N56_GAP=0.08 N36_OBJ=devc N36_DTARGET=-1.0 N36_START=n8_n36_1+_D_devcm89_14.json N36_SUFFIX=_G08_devcm103
  N36_MAXIT=300 e56 1 +` → `n36_1+_G08_devcm103.json`. Start: N89's KKT minimum (−0.32239, gap 0.10), feasible.
- **Three registered predictions of L(0.08), all from L_D = −0.3224 and the Σλ data above:**
  - first order, L_D − 0.02·4.364 = **−0.4097**;
  - power law fitted to Σλ (Σλ ∝ f^−1.90), integrated = **−0.4278**;
  - **pole model** (mine), L_D − A·ln((0.10 − f₀)/(0.08 − f₀)) = **−0.4479**.
- **H103 (pole model):** met if |L + 0.4479| ≤ 0.010; refuted if L ≥ −0.4188 (closer to first order or the power law
  than halfway); graded between. Below −0.4579: "beyond the pole model", reported as such (the branch may be ending).
- **Data caveat stated in advance:** the integrated pole model mis-fits the measured rises (0.10 → 0.15: 0.138 against
  0.150; 0.15 → 0.20: 0.073 against 0.061). N92 (gap 0.20) started from N8end, not on the N77 → N89 continuation, so
  its Σλ may belong to another branch.
- **Also reported:** Σλ at 0.08 (pole predicts A/(0.08 − f₀) = **9.4**; power law 6.3), the trapezoid check, active
  sets against N89's, the branch test (N89's positive-multiplier gaps still active or within (0.0802, 0.10)).
- **Rules (as N97/N102).** `e54` at GAP 0.08, both thresholds, NNLS rule; void if max|c − c₀| > 1e−3, on tracking
  failures among the last rejects, preflight or "cone count changed"; c-corrected L with λ_c from the printing copy of
  e54. Maxit while still falling (best-so-far > 1e−4 over the last 40 iterations): an upper bound on L; if it is
  already ≤ −0.4579, "beyond" one-sided. Collapse at a non-KKT point: uncertified. J1 swap by matched labels
  (reference −0.437, comparator J3). e49 at GAP 0.08 (serialised; n42.json restored); e53.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81; `e56_floor_custom.py` = 45a9e39e822368d8aaa9aefe914cc45f880488c4ecfa3f7929dd735f70ee5ac3.

## N101 result (`n36_3+_B_devcm101.json`): **L_B(J3) certified = −0.05195** (c-corrected; KKT minimum). H101a **certified**; H101b **same value** as N94a; H101c **cross-branch** (not scored). H94 is now non-provisional: **met**
- **Run:** 0.00004 → **−0.052288** (best = end, iteration 174); trust-region collapse at iteration 176 (path 7.97; last
  rejects "no decrease" ×1); best-so-far moved 2.2e−6 over the last 40 iterations; no tracking failures.
- **c drift:** max|c − c₀| 4.8e−4 (per 50 iterations: 4.7e−4, 4.8e−4, 4.7e−4, 4.5e−4): valid. c 0.113043 → 0.113493.
- **KKT (`e54` + read-only printing copy, GAP 0.15):** at 2e−4, 7 active {3,4,5,6,13,14,15}; projected gradient
  9.9e−9; multipliers (0.16416 × 3, 0.08017, 0.00310 × 2, 0.03409), all > 0: a **KKT minimum**. **Σλ_B = 0.6129**;
  rank(A) 8 of 8 (σ_min 0.037), not ambiguous; λ_c = −0.760. At 1e−4: 3 active, projected gradient 0.039 (pin buffer).
- **c-corrected level:** L_B = −0.052288 + (−0.760)(0.113043 − 0.113493) = **−0.05195**.
- **H101b:** against N94a's c-corrected −0.05146, lower by 0.0005 ≤ 0.002: **same value**. Not the same point: gap 16
  (N94a's wrong-signed gap) is **released** (now 0.184), and gap 8 left the active set. The descent from N8end with
  the soft pin reached a nearby certified minimum at the value N85/N94a stalled at.
- **H101c:** N94b's positive-multiplier gaps {3,4,5,6,15,16} are not all active (16 at 0.184 ≥ 0.15), so
  **cross-branch**: not scored. Descriptive only: trapezoid ½(0.613 + 1.516)·0.05 = 0.0532 against the rise
  −0.05195 − (−0.0998) = 0.0479 (11%).
- **H94 (re-scored with certified, c-corrected levels):** gain_D − gain_B = L_B − L_D = 0.048 ≥ 0.03: **met**, no
  longer provisional (the caveat: L_B and L_D are on different branches by the gap-16 test). J3's − slope 0.96 per
  unit.
- **Prediction (mine):** certified (p ≈ 0.5) and L_B in [−0.069, −0.050]: both correct; H101c met: not scorable.
- **Identity:** matched ω (2.9419, −0.407, 1.9828, 2.433). J3 is 0.14 from its reference 2.2914; comparator J1 at
  −0.407 is far: no swap.
- **Checks:** e49 (`n101_verify.json`, GAP 0.15, CMIN 0.06, serialised, n42.json restored): checks_ok True,
  retract_move 1e−14, fit dev −0.0522877, eig vs e38 c3 1.7e−8. e53: J adjacent (base rate 0.50, not informative).
- **Track status:** the J3 certification track is closed (resolved). All four clusters now have a certified − level at
  floor B: J1 −0.1725, J0 −0.1617, J2 −0.1133, J3 −0.0519.
- **Review of N103 (fresh reviewer): go with amendments.** All three shas matched. The wrapper takes effect everywhere:
  GAP and CMIN are only read live as module attributes (trial, accept_ok, walls, smooth_residuals' gap penalty used by
  retract and preflight); no module-level copies; the summary records 0.08 / 0.06. Reproduced: pole A 0.1619,
  f₀ 0.06293, L(0.08) −0.4479, Σλ 9.48; power law −0.4278 with Σλ(0.08) **6.52** (not 6.3); first order −0.4097.
  e54: N77 Σλ 1.8649, λ_c 0.231, 9 active; N92 Σλ 1.1776, λ_c 0.531, 9 active; N89 Σλ 4.3642, **λ_c 1.149**, 8 active.
  The c drift model −(d+1)·λ_c/1600 reproduces N89's drift (−4.86e−4) exactly; N89 corrected to N77's c is −0.32183
  (+5.6e−4; N89's recorded "≈1e−4" was 5× too small). **Branch:** N92 has exactly N77's 9 labelled gaps and multiplier
  pattern, so it is on N77's face; the face change is between 0.15 and 0.10 (N89 drops T2[J3]|E). A two-point fit
  (0.10, 0.15) gives A 0.1628, f₀ 0.0627, L −0.4474 and predicts Σλ(0.20) = 1.186 against 1.178: the prediction does
  not hinge on N92. Per-gap groups do not share a pole; a per-group fit gives L(0.08) −0.471, Σλ 15.4.
- **Amendments adopted (before the run).**
  1. e56 now asserts that the n36 and n8 output files do not exist (re-frozen: sha256 `e56_floor_custom.py` = 76f4c79ac5e9d03f158f7626809cec4b085efa9f5eba02a8d6be0b2550824131).
  2. **All levels and predictions at one common c (N77's 0.1130428).** Predictions shift by +5.6e−4: pole **−0.4473**,
     power law **−0.4272**, first order **−0.4091**, per-group pole −0.4704.
  3. **Bars (replacing H103's):** met (pole) if L ∈ [−0.4573, −0.4373]; "power law favoured" (counts as refuted) if
     L ∈ (−0.4373, −0.4182); "first order favoured" if L ≥ −0.4182; "beyond the pole model" if L < −0.4573 (the
     per-group variant predicts this). Pole and power law are only about 2σ apart (pole scaled by its 8.5% mis-fit of
     the 0.10 → 0.15 rise gives −0.4585), stated in advance.
  4. **Co-primary: Σλ(0.08) at 2e−4:** pole 9.5, power law 6.5, per-group 15.4; report which is nearest on a log scale.
  5. **c rules:** void reference is the run's own start, c₀ = 0.1125524; report drift against N77's c too. Predicted
     drift −0.55·λ_c/1600 reaches 1e−3 if λ_c(0.08) ≥ 2.9. If a bar falls between raw and corrected L: "graded
     (c-sensitive)".
  6. **Restated:** the pole is an aggregate fit across a face change, not evidence of a branch end at 0.063 (the
     strategic review's "branch end" line is withdrawn). The "N92 may be another branch" caveat is withdrawn. Branch
     rule: N89's 8 gaps stay active or release into (0.0802, 0.10); newly active gaps reported (candidates
     T2[J3]|E 0.121, G|G 0.162, E|T2[J1] 0.162).
  7. **Outcomes, in order:** void → "other wall" (collapse with min gap > 0.0802, or last rejects mostly
     clusters/retraction/cone; not a refutation) → "non-KKT collapse" (uncertified) → "settled, no collapse" (not
     scored) → maxit while still falling with best > −0.4573: "inconclusive (budget)", best as an upper bound → H103.
     Signed min only; e48's `class` ignored.
  8. Maxit 300 kept (~1.5–1.9 h). J1 swap checked against N89's endpoint J1 ω as well as the −0.437 reference.
- **Launched** after these amendments.

## N43 result (complete; deterministic rerun `n36_3+_B_x_run2.log` → `n36_3+_B_x.json`): primary **not reached**; **inconclusive (budget)** under amendment 3
- **Reproducibility:** the rerun's dev at iteration 84 is +0.01717, matching the interrupted run's +0.0172.
- **dev:** −0.17595 → **+0.017481** (max signed dev_path = final, iteration 119); status maxit 120, path 8.50; last
  rejects {acc:U1/tensor: 1}; no tracking failures. Best-so-far still rose 3.8e−4 over the last 40 iterations.
- **Primary (max signed dev ≥ +0.10):** not reached. **Secondary (crossing +0.076):** not reached. Crossed 0 at
  iteration 30. Per amendment 3, a budget-limited run ending below +0.10 is **inconclusive**; H43 as originally
  written (final dev ≤ −0.076) is refuted (Δdev +0.193), which the review had already judged non-discriminating.
- **End state:** c 0.3242; T0 0.01752, T1 0.12501, T2 −0.12505, so dev − T0 = −4e−5: the T1 and T2 terms cancel to
  1e−4 and the axial value equals its T0 part.
- **Reading:** this closes the old N43 record. The + climb from the far − endpoint stalls near +0.017 at large c,
  below the N8end-region + plateau. No new claim.

## N104 (own idea): J2 − at gap 0.08. Contrast to N103: no pole where the multiplier sum is flat
- **Why.** J1's Σλ grows steeply as the floor falls (1.18 → 1.87 → 4.36), fitting a pole near 0.063 (N103 tests it).
  J2's is nearly flat (C 0.596, B 0.572, D 0.713). If the steep growth is cluster-specific, J2 at 0.08 should follow
  first order; if lowering the floor below 0.10 opens new faces generically, J2 will also drop far beyond first order.
  Both outcomes are new; the second would undercut reading N103 as a J1 property.
- **Start audit (read-only printing copy of e54, GAP 0.10):** N95's endpoint `n8_n36_2+_D_devcm95_14.json`, dev
  −0.145373, 8 active, projected gradient 5.5e−9, multipliers (0.0297, 0.04377 × 3, 0.13804 × 4), all > 0: a KKT
  minimum. **Σλ_D = 0.7132**; λ_c −0.604; c 0.1133809.
- **Run.** `N56_GAP=0.08 N36_OBJ=devc N36_DTARGET=-1.0 N36_START=n8_n36_2+_D_devcm95_14.json N36_SUFFIX=_G08_devcm104
  N36_MAXIT=300 e56 2 +` → `n36_2+_G08_devcm104.json` (e56 sha 76f4c79a…).
- **Predictions of L(0.08) from L_D = −0.14537** (all at the run's start c):
  - first order: L_D − 0.02·0.7132 = **−0.15964**;
  - two-point (0.10, 0.15) A/(f − f₀) fit: f₀ = −0.103 (no pole at positive gap), L = **−0.16040**;
  - for contrast, J1's relative growth applied to J2 (Σλ ×2.17 over 0.10 → 0.08, N103's pole): about −0.1678.
- **H104 (no blow-up on J2):** met if L ∈ [−0.1650, −0.1550]; "growth like J1" if L < −0.1650 (graded to −0.170,
  refuted below −0.170); "less than first order" if L > −0.1550 (reported; a KKT minimum cannot rise above L_D).
  Co-primary: Σλ(0.08) at 2e−4, predicted 0.75–0.85 (first order to the f₀ fit's 0.79); J1-like growth would give
  ≥ 1.5.
- **Rules (as N103 with its amendments).** Void reference c₀ = 0.1133809; c-corrected L with λ_c from the printing
  copy; "graded (c-sensitive)" if a bar falls between raw and corrected. Outcome order: void → other wall (collapse
  with min gap > 0.0802, or last rejects mostly clusters/retraction/cone) → non-KKT collapse (uncertified) → settled,
  no collapse → maxit still falling (best-so-far > 1e−4 over the last 40) with best > −0.170: inconclusive (budget)
  → H104. Branch: N95's 8 active gaps stay active or release into (0.0802, 0.10); new active gaps reported. J2 swap by
  matched labels (reference 1.4567, comparator J0) and against N95's endpoint J2 ω. e49 at GAP 0.08 (serialised);
  e53. Signed min only; e48's `class` ignored.
- **Prediction (mine):** H104 met (J2 follows first order), Σλ(0.08) ≈ 0.8.
- **Frozen (pending review):** sha256 `e48_n36_37.py` = b38ab0f67ec1be410ea69e2c235f74519a069572b6dd026af7d862bbf7b84255;
  `e54_kkt_pinned.py` = b160011ea5df3dbf94c5ab50df399b392c2abf558d7a8d6b70873a76da0a6e81;
  `e56_floor_custom.py` = 76f4c79ac5e9d03f158f7626809cec4b085efa9f5eba02a8d6be0b2550824131.
- **Review of N104 (fresh reviewer): go with amendments.** Shas match; c₀ = 0.1133809 confirmed (e56 pins C0 to the
  start c). Reproduced with a read-only labelled copy of e54: N95 Σλ 0.71315, λ_c −0.6038, rank 9, σ_min 0.0169, KKT
  minimum; N80 Σλ 0.57187, 10 active; N97 Σλ 0.59560, 12 active. Fits: first order −0.15964; A/(f − f₀) f₀ −0.1024,
  L −0.16039, Σλ 0.791; power law −0.16050; linear Σλ −0.16020; per-group −0.16042: all "no blow-up" models agree to
  0.0009. **Faces by label:** N80 and N95 share the same 8 positive-multiplier gaps (N80 also has two zero-multiplier
  gaps that N95 releases), so B sits at the edge of N95's face; N97 adds 4 gaps (a different face). The B and D fit is
  right; the C/B/D non-monotonicity is a face change. Gap indices shift by one between N80 and N95, so an index-based
  branch rule would misfire. Noise ≤ 1e−3 (c-correction ≈ 1.9e−4, pin buffer ≈ 1e−4).
- **Amendments adopted (before the run).**
  1. **Scoring on R = (L_D − L)/(0.02·0.7131):** met if L ≥ −0.1630 (R ≤ 1.24); "J1-like" if L ≤ −0.1650 (R ≥ 1.38),
     counted as refuted; graded between. The J1-like contrast is −0.1659 (integrated, as N103's pole number) or −0.1680
     (trapezoid), replacing −0.1678. The maxit / inconclusive bar is −0.1650 (not −0.170).
  2. **Upper bound:** with Σλ rising as the floor falls, L is concave and first order (−0.15964) is an upper bound. If
     L > −0.1590: "short of first order (under-converged or Σλ fell)". Replaces the −0.1550 band.
  3. **Branch rule by labels:** the 8 gaps T1|E, T1[J2]|E1/2, E1/2|A2, A2|T2[J3], T1[J0]|A1, A1|G3/2, G3/2|E1/2,
     E1/2|T2 stay active or release into (0.0802, 0.10). Newly active gaps reported by label (candidates T2[J1]|E5/2
     0.1256, G3/2|G3/2 0.1401, E5/2|G3/2 0.1503). σ_min(A) reported (a blow-up on a fixed face needs σ_min → 0).
  4. **Σλ co-primary:** met if Σλ(0.08) ∈ [0.70, 0.95]; J1-like if ≥ 1.3.
  5. **Logic restated:** J1's steep and J2's flat Σλ over 0.15 → 0.10 are already measured; N104 only tests whether
     something new (a face change or singular A) appears below 0.10 on J2. Contrast against N103's measured R_J1
     (common c, −0.32183 basis): N103 pole met and N104 met → a J1-specific sub-0.10 steepening; N104 J1-like → a
     generic regime change, read through amendment 3; N103 at first order or power law → N104 is a second envelope
     confirmation and the contrast is not scored.
  6. **Blindness:** registered and launched while N103's log is at iteration 14 with no level visible to me beyond
     the log line (not inspected). e49 for N103 and N104 serialised; n42.json restored. J3's distance from J2 (0.30 at
     start) reported descriptively.
- **Launched** after these amendments.

## N102 result (`n36_2+_D_devc102.json`): **cross-branch** by amendment 5 (H102 not scored). Descriptive ρ = **0.26**: the J2 + maximum stops being gap-limited after a rise of 3.4e−4
- **Run:** 0.011145 → **0.011488** (best, iteration 170); trust-region collapse at iteration 174 (path 0.68; last
  rejects "no decrease" ×3); best-so-far moved 7e−11 over the last 40 iterations; no tracking failures; max|c − c₀|
  6.8e−5 (valid). |best − end| < 1e−6. U_D ≥ U_B, so no solver-fault void.
- **KKT (labelled read-only copy of e54, GAP 0.10):** at 2e−4, 1 active gap (E|E5/2, at 0.1001) with multiplier
  −7e−10 (zero); projected gradient 1.4e−8; at 1e−4, 0 active, projected gradient 1.4e−8. So the endpoint is a
  **stationary point of dev at fixed c with no binding gap**: an interior c-pinned maximum. Σλ_D = 0; λ_c −0.182.
- **c-corrected:** U_D = 0.011488 + (−0.182)(0.1130272 − 0.1130096) = 0.011485; rise 3.40e−4 (raw 3.43e−4).
- **Branch rule (amendment 5, by label):** N71's binding gaps were E|E5/2 and E5/2|T1[J0] (indices 8, 9 at both
  endpoints). E|E5/2 moved to the new floor (0.1001, now non-binding); **E5/2|T1[J0] reopened to 0.15128 ≥ 0.15**,
  so the registered rule gives **cross-branch**: H102 is not scored.
- **Descriptive:** ρ = 3.40e−4 / 1.324e−3 = **0.26** (raw 0.26), below the registered refutation bar (0.33) had it been
  scored. What happened is a change of active set, not a curvature error: as the floor drops, one binding gap opens,
  the other stops binding, and the maximum becomes interior after only a quarter of the first-order rise. The
  first-order envelope is valid only while the active set holds; on J2's + side it holds for a very short distance.
- **Identity:** matched ω (−2.6747, 0.1883, 0.9128, 2.8138) against N71's (−2.698, 0.1969, 0.8895, 2.8305): J2 moved
  0.023; no swap. |p − p_N71| = 0.40.
- **Checks:** e49 (`n102_verify.json`, GAP 0.10, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 4e−14, fit dev 0.0114883, eig vs e38 c3 1.0e−8. e53 skipped (no binding gap).
- **Prediction (mine, ρ in [0.6, 1.0]):** failed.
- **Reading:** J2's + side at fixed c has an **intrinsic ceiling** of 0.01149, not set by the gap floor below 0.15.
  This strengthens the one-sided freeze (small + multipliers) into a case where the + multipliers vanish entirely.

## Descriptive audit (no run): KKT at the floor-D + endpoints (labelled read-only copy of e54, GAP 0.10)
- **J0, N78** (`n8_n36_0+_D_devc_14.json`, dev 0.087242): 3 active, projected gradient 2.1e−7 (< 1e−6: KKT
  maximum); one binding gap T1|E (λ −0.03431), the others zero. **Σλ_D = −0.0343** (B, N74: −0.1482).
- **J1, N68** (`n8_n36_1+_D_devc_14.json`, dev 0.059706): 4 active, projected gradient 1.7e−8; binding E|E5/2 and
  E5/2|T1[J0] (−0.02767 each), E|T2[J1] (−0.00207). **Σλ_D = −0.0574** (B, N67: −0.0675).
- So J2's interior + maximum (N102) is not generic at gap 0.10. But on all three clusters |Σλ_+| **falls** as the
  floor drops (J0 0.148 → 0.034, J1 0.068 → 0.057, J2 0.026 → 0), the opposite of the − side (rising 2–3×): the
  + optimum approaches an intrinsic (gap-free) ceiling, the − optimum presses ever harder on the gaps.

## N105 (own idea): does J0's + ceiling saturate below gap 0.10? (prediction from the falling + multiplier sum)
- **Model.** Linear Σλ_+(f) through B (−0.1482, 0.15) and D (−0.0343, 0.10) reaches zero at f* = **0.0851**. Below f*
  the maximum is interior at fixed c, so U stops rising. Integrated: U(f ≤ f*) = U_D + ½·0.0343·(0.10 − 0.0851) =
  **0.08750**. First order instead gives U(0.08) = 0.08724 + 0.02·0.0343 = **0.08793**. (B and D are on different
  faces, 10 against 3 active gaps; the linear model is a registered guess, not derived.)
- **Run.** `N56_GAP=0.08 N36_OBJ=devc N36_START=n8_n36_0+_D_devc_14.json N36_SUFFIX=_G08_devc105 N36_MAXIT=300
  e56 0 +` → `n36_0+_G08_devc105.json` (DTARGET default +1/6; c pinned at the start c 0.1130306; e56 sha 76f4c79a…).
- **H105 (saturation):** U(0.08) ∈ [0.08735, 0.08765] **and** the endpoint has Σλ = 0 at 2e−4 (no binding gap,
  projected gradient < 1e−6): met. "First order holds" if U ≥ 0.08780 (refuted). Graded between. If U ∈ the met band
  but a gap still binds: "saturating, not interior" (graded).
- **Secondary:** Σλ(0.08); the gap values of T1|E and the other N78 active gaps; whether the + optimum stays on N78's
  face.
- **Rules (as N102/N103 with amendments).** Void if max|c − c₀| > 1e−3, U < U_D − 1e−6 (solver fault), tracking
  failures among the last rejects, preflight or "cone count changed". c-corrected U with λ_c from the printing copy.
  Outcome order: void → other wall → non-KKT collapse (uncertified) → settled → maxit while still rising
  (best-so-far > 1e−6 over the last 40): inconclusive (budget), best as a lower bound (if ≥ 0.08780: refuted
  one-sided) → H105. J0 swap by matched labels (reference −2.438, comparator J2) and against N78's endpoint J0 ω
  (−2.3046). Signed max only. e49 at GAP 0.08 (serialised, n42.json restored).
- **Prediction (mine):** H105 met at ≈ 0.0875 with an interior maximum.
- **Blindness note:** while scoring N102 I saw N103's log line at iteration 32 (dev about −0.43). N105 is on J0 +, so
  this does not inform it.
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79ac5e9d03f158f7626809cec4b085efa9f5eba02a8d6be0b2550824131.
- **Review of N105 (fresh reviewer): go with amendments.** Shas match (labelled copy b03280a4…14fd). Reproduced: N78
  3 active, projected gradient 2.11e−7, T1|E λ −0.03431, two zero-λ gaps at 0.10011, Σλ −0.034313, λ_c −0.179; N74
  10 active, Σλ −0.148231 (T1|E −0.03773; others −0.01997 × 4, −0.01083, −0.00495 × 4); N68 Σλ −0.057408. With exact
  sums **f* = 0.0849** (not 0.0851); U(f*) 0.08750 and first order 0.08793 as registered. Noise ≲ 1e−5 (N78 converged:
  +1.7e−7 over its last 40 iterations; c-correction ≈ 1.6e−6; pin buffer ≈ 3.4e−6).
- **Correction to the descriptive audit above:** the fall of |Σλ_+| from B to D is face-count shrinkage (J0: 10 → 3
  active gaps), not decay of the binding multipliers. J0's one binding gap T1|E went only 0.0377 → 0.0343 (−9%), and
  on J1 the binding pair appears to have risen (−0.0225 → −0.0277; B side not label-verified). The "approaching an
  intrinsic ceiling" reading is therefore not supported by multiplier decay.
- **Amendments adopted (before the run).**
  1. **Competing per-gap model, favoured a priori by the reviewer:** continue T1|E's own multiplier linearly (slope
     0.068 per unit, zero near f ≈ −0.40): **U(0.08) = 0.08791**, which would score "refuted". My linear-Σλ model
     (0.08750) stays as the registered H105. Report the release floor f_r = 0.10 − (U − U_D)/0.0343 (met band ⇔
     release between 0.088 and 0.097; refuted ⇔ T1|E still binds below 0.0837).
  2. **Any KKT-certified endpoint is scored, whatever its status** (maxit, settled or collapse): projected gradient
     < 1e−6 at 2e−4 with correct signs. The "settled, not scored" and budget clauses apply only to uncertified ends.
  3. **"Interior" defined numerically:** projected gradient < 1e−6 at the 1e−4 threshold and all λ ≥ −1e−6 at 2e−4
     (zero-λ gaps at floor + 1e−4 allowed). N78 fails this (0.0129); N102 passes (1.4e−8).
  4. **Branch rule by label:** "met (mechanism)" requires T1|E > 0.0802 at the end. If another gap binds: "cross-face"
     (candidates T2[J3]|E at 0.10447, λ −0.0108 at B, and the two zero-λ gaps). U > 0.0880 with a new binding gap:
     "beyond first order".
  5. **Logic:** met ⇒ J0 is the second cluster (after J2) with an intrinsic fixed-c + maximum. Refuted ⇒ J0's + side
     is still gap-limited at λ ≈ 0.034 below 0.10. Level and interior/binding test are co-primary.
- **Launched** after these amendments.

## N104 result (`n36_2+_G08_devcm104.json`): L(0.08) = **−0.16006** (c-corrected), R = **1.03**; Σλ = **0.759**. H104 **met** on both co-primaries; my prediction **correct**
- **Run:** −0.145373 → **−0.160390** (best, iteration 134; |best − end| 1e−8); trust-region collapse at iteration 142
  (path 1.21; last rejects "no decrease" ×2); best-so-far moved 3.3e−7 over the last 40 iterations; no tracking
  failures. max|c − c₀| 7.0e−4 (valid). GAP 0.08, CMIN 0.06 recorded.
- **KKT (labelled read-only copy of e54, GAP 0.08):** at 2e−4, 8 active, projected gradient 1.1e−8, all λ > 0
  (T1|E 0.0436; T1[J2]|E1/2, E1/2|A2, A2|T2[J3] 0.04296 each; T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 0.14658 each): a
  **KKT minimum**. **Σλ = 0.7588**; rank 9, σ_min 0.0184 (not singular); λ_c −0.792. At 1e−4: 1 active, projected
  gradient 0.030 (pin buffer).
- **Branch (amendment 3, by label):** the active set is exactly N95's 8 labelled gaps, all now at 0.0801; no new active
  gap (nearest G3/2|G3/2 0.140, E5/2|G3/2 0.151, T2[J1]|E5/2 0.151). Same face.
- **c-corrected:** L = −0.160390 + (−0.792)(0.1133809 − 0.1137964) = **−0.16006**. R = (−0.145373 + 0.16006)/0.014263
  = **1.03** (raw 1.05). Both ≤ 1.24: **met**, not c-sensitive.
- **Σλ co-primary:** 0.759 ∈ [0.70, 0.95]: **met** (the no-blow-up fits predicted 0.77–0.81; first order 0.713).
- **Contrast (amendment 5):** scored when N103 finishes.
- **Identity:** matched ω (−2.6469, 0.7395, 1.4419, 1.6822): J2 is 0.015 from its reference 1.4567, J0 far: no swap.
  J3 is 0.24 from J2 (0.30 at the start).
- **Checks:** e49 (`n104_verify.json`, GAP 0.08, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 1.3e−14, fit dev −0.1603899, eig vs e38 c3 1.8e−8.
- **Reading:** on a fixed face with non-singular A, the J2 − level follows the envelope to the new floor within 3% of
  the first-order rise, with Σλ growing by 6% (0.713 → 0.759). This is the expected envelope behaviour, measured
  prospectively at a floor no run had used.

## N105 result (`n36_0+_G08_devc105.json`): U(0.08) = **0.087919** (c-corrected). H105 **refuted**; my prediction **failed**; the reviewer's per-gap model (0.08791) **hit within 1e−5**
- **Run:** 0.087242 → **0.087921** (best = end, iteration 148); trust-region collapse at iteration 150 (path 0.116;
  last rejects "no decrease" ×2); best-so-far moved 5e−9 over the last 40 iterations; no tracking failures; max|c − c₀|
  9.3e−6.
- **KKT (labelled read-only copy of e54, GAP 0.08):** at 2e−4, 1 active, **T1|E at 0.0801, λ −0.03342**; projected
  gradient 1.6e−8: a KKT maximum, **not interior** (at 1e−4: 0 active, projected gradient 0.0127, failing amendment
  3's interior test). Σλ −0.0334; λ_c −0.183. The two zero-λ gaps of N78 sit at 0.10011 and 0.10019 (left behind).
- **c-corrected:** U = 0.087921 + (−0.183)(9.0e−6) = **0.087919**. ≥ 0.08780: **refuted** (first order 0.08793,
  per-gap model 0.08791). Same face (T1|E binding throughout; no cross-face gap).
- **Mechanism:** T1|E's multiplier moved only −0.0343 → −0.0334 from 0.10 to 0.08, so J0's + maximum stays
  gap-limited by one gap with an almost constant multiplier; no saturation. The release-floor reading gives "T1|E still
  binds below 0.0837".
- **Checks:** e49 (`n105_verify.json`, GAP 0.08, serialised; n42.json restored): checks_ok True, retract_move 0, fit
  dev 0.0879212, eig vs e38 c3 2.2e−8.
- **Reading:** the "+ ceiling approaches an intrinsic one" idea is withdrawn for J0 (as the review anticipated). J2
  (N102) remains the only cluster with an interior fixed-c + maximum. Per-gap multiplier continuation is the better
  predictor on both N104 (fixed face) and N105.

## N106 (own idea; strategic track 2): the J0 − level at gap 0.08. Pole against power law on a fixed four-gap face
- **Data (labelled read-only copy of e54).** ctl90 (B, gap 0.15): 5 active, binding T1[J0]|A1, A1|G3/2, G3/2|E1/2,
  E1/2|T2 at 0.41927 each (G3/2|G3/2 zero); Σλ 1.67709; λ_c +0.577; c 0.1127248. N90 (D, gap 0.10): **the same five
  labelled gaps**, the same four binding at 0.96467 each; Σλ 3.85867; λ_c +0.827; dev −0.289177; c 0.1126596. So J0's −
  optimum keeps one face from 0.15 to 0.10, with multipliers growing 2.3× (cleaner than J1, which changes face).
- **Run.** `N56_GAP=0.08 N36_OBJ=devc N36_DTARGET=-1.0 N36_START=n8_n36_0+_D_devcm90_14.json N36_SUFFIX=_G08_devcm106
  N36_MAXIT=300 e56 0 +` → `n36_0+_G08_devcm106.json`. c₀ = 0.1126596 (the start).
- **Predictions of L(0.08)** (from L_D = −0.289177 and the two Σλ, at the run's start c):
  - first order: **−0.36635**;
  - power law (Σλ ∝ f^−2.055): **−0.38626**, Σλ(0.08) 6.10;
  - **pole** A/(f − f₀) with f₀ 0.06156, A 0.14832: **−0.39814**, Σλ(0.08) 8.04.
- **H106 (pole):** met if L ∈ [−0.4041, −0.3922] (pole ± half the pole–power distance); "power law favoured" if
  L ∈ (−0.3922, −0.3763); "first order favoured" if L ≥ −0.3763; "beyond the pole" if L < −0.4041. Co-primary: Σλ(0.08)
  at 2e−4, nearest on a log scale among 5.0 (first order 3.86 is a lower bound under rising Σλ), 6.10 and 8.04.
- **Out-of-sample check on N99 (registered while N99 is running, its Σλ not yet seen by me):** if N99's endpoint is a
  KKT minimum on this same four-gap face (the same four labelled gaps binding), the pole fit predicts Σλ_C(0.20) =
  **1.071**, the power law **0.929**. Scored as the nearer of the two on a log scale; not scored if N99 is on another
  face or uncertified.
- **Rules (as N103/N104 with their amendments).** Face rule by label: the four binding gaps stay active (or release
  into (0.0802, 0.10)); new active gaps reported; σ_min(A) reported. c-corrected L with λ_c from the printing copy;
  "graded (c-sensitive)" if a bar falls between raw and corrected. Any KKT-certified endpoint is scored whatever its
  status. Outcome order: void (max|c − c₀| > 1e−3, tracking failures among the last rejects, preflight or "cone count
  changed", L > L_D + 1e−6) → other wall → non-KKT collapse → maxit uncertified (inconclusive; best as an upper bound;
  "beyond" one-sided if ≤ −0.4041) → H106. J0 swap by matched labels (reference −2.438, comparator J2) and against N90's
  J0 ω (−2.7628). e49 at GAP 0.08 (serialised; n42.json restored). Signed min only.
- **Prediction (mine):** between power law and pole; I name **power law favoured** (J1's two-point pole needed a face
  change; here the face is fixed).

## N107 (own idea): the J3 − level at gap 0.08 (does J3 grow like J0/J1 or stay flat like J2?)
- **Data.** N94b (D, gap 0.10): binding gaps (by the N101 review) 3, 4, 5 at 0.4132 each, 6 at 0.2049, 15 at 0.0381,
  16 at 0.0330 (four zero-λ gaps); Σλ_D 1.5157; λ_c −1.506; dev −0.101175; c 0.113964. J3's floor-B minimum (N101) is
  on another face, so no two-point fit on one face exists; only R is tested.
- **Run.** `N56_GAP=0.08 N36_OBJ=devc N36_DTARGET=-1.0 N36_START=n8_n36_3+_D_devcm94_14.json N36_SUFFIX=_G08_devcm107
  N36_MAXIT=300 e56 3 +` → `n36_3+_G08_devcm107.json`. c₀ = 0.113964.
- **Score on R = (L_D − L)/(0.02·1.5157)** (first order −0.13149): "flat like J2" if R ≤ 1.15; "grows like J0/J1" if
  R ≥ 1.30; graded between. Co-primary: Σλ(0.08) ratio to 1.516 (flat ≤ 1.2; grows ≥ 1.5).
- **Rules:** as N106 (face rule by the labels of N94b's six binding gaps; e49 at GAP 0.08; J3 swap by matched labels,
  reference 2.2914, comparator J1, and against N94b's J3 ω 2.677). Note the large |λ_c| (1.5): the predicted c drift
  −(d + 1)·λ_c/1600 ≈ +8e−4 at the start is close to the 1e−3 void bar; void is reported as "uncertified (void)".
- **Prediction (mine):** grows (R ≥ 1.30); J3's D multipliers (three at 0.41) look like J0's.
- **Frozen (both, pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79ac5e9d03f158f7626809cec4b085efa9f5eba02a8d6be0b2550824131.

## N103 result (`n36_1+_G08_devcm103.json`): L(0.08) = **−0.42871** at N77's c (raw −0.43057); Σλ = **6.57**. **"Power law favoured"** on both co-primaries: H103 (pole) **refuted**; my prediction **failed**
- **Run:** −0.322390 → **−0.430567** (best iteration 205; |best − end| 3e−10); trust-region collapse at iteration 214
  (path 1.04; last rejects empty); best-so-far moved 1.4e−7 over the last 40 iterations; no tracking failures.
  max|c − c₀| 8.7e−4 against the run's start c 0.1125524 (valid; close to the bar, as the review predicted).
- **KKT (labelled read-only copy of e54, GAP 0.08):** at 2e−4, 8 active, projected gradient 9.2e−8, all λ > 0:
  T1[J2]|E1/2, E1/2|A2, A2|T2[J3] 0.53421 each; T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 0.88286 each; T1|E 1.43818.
  A **KKT minimum**. **Σλ = 6.572**; rank 9, σ_min 0.0468; λ_c +1.698. At 1e−4: 5 active, projected gradient 0.49 (pin
  buffer).
- **Face (amendment 6, by label):** exactly N89's 8 gaps, all at 0.0800–0.0801; none released, none new (nearest
  E|T2[J1] 0.136, T2[J3]|E 0.138). Same face. Per-gap growth 0.10 → 0.08: J2 group 0.447 → 0.534 (×1.20), J0 group
  0.506 → 0.883 (×1.75), T1|E 1.002 → 1.438 (×1.44).
- **c-correction to N77's c (0.1130428):** L = −0.430567 + 1.698·(0.1130428 − 0.1119482) = **−0.42871**. Raw and
  corrected both fall in (−0.4373, −0.4182): **"power law favoured"** (not c-sensitive). The power-law prediction was
  −0.4272 (1.5e−3 away); pole −0.4473 (0.019 away); first order −0.4091.
- **Σλ co-primary:** 6.57 against pole 9.5, power law 6.5, per-group 15.4: nearest on a log scale is the **power law**
  (6.52, 0.8% away).
- **Measured J1 R** (common c): (−0.32183 + 0.42871)/(0.02·4.364) = **1.22**.
- **Contrast with N104 (amendment 5):** N103 landed on the power law, so N104 is a second envelope confirmation and the
  contrast is not scored.
- **Identity:** matched ω (−2.6389, 0.1029, 2.2037, 2.4437); J1 moved 0.021 from N89's endpoint (0.124); it is 0.54
  from the −0.437 reference, while the comparator J3 is 2.88 away: no swap.
- **Checks:** e49 (`n103_verify.json`, GAP 0.08, serialised; n42.json restored): checks_ok True, retract_move 0, fit
  dev −0.4305674, eig vs e38 c3 1.9e−9, min gap 0.0800000000.
- **Reading:** the J1 − level keeps a fixed face down to gap 0.08 and its multiplier sum follows a power law
  Σλ ∝ f^−1.9 (fitted on 0.10–0.20) to within 1%, predicting the level to 1.5e−3. The pole near 0.063 is not
  supported; no branch end is seen at 0.08. This is a successful prospective prediction for the power law, which I
  had registered as a competitor, not as my hypothesis.
- **Review of N106 and N107 (one fresh reviewer, blind to N99's files): both go with amendments.** Shas match;
  neither output exists. Reproduced: ctl90 Σλ 1.67709 (four binding at 0.41927, G3/2|G3/2 zero), λ_c 0.577, σ_min
  0.0414; N90 Σλ 3.85867 (same five labels, 4 × 0.96467), λ_c 0.827, σ_min 0.0401; N94b binding T1[J2]|E1/2, E1/2|A2,
  A2|T2[J3] 0.41322 each, T2[J3]|E 0.20489, T1|E 0.03813, E|T2[J1] 0.03303 (zero: E|E5/2, A1|G3/2, G3/2|E1/2, E1/2|T2),
  Σλ 1.51571, λ_c −1.506. All prediction arithmetic reproduced (out-of-sample log midpoint 0.9975; N107 R 1.15 ⇔
  −0.13604, R 1.30 ⇔ −0.14058; drift 8.19e−4).
- **Disclosures before launch.** N103 finished and was scored ("power law favoured") after this review was requested
  and before N106/N107 launch; the reviewer had not seen it. Of N99 I have seen only progress lines (norm_rt 1.0058 at
  iteration 54, 1.005 at iteration 83, i.e. dev near 0), not its endpoint, Σλ or KKT state. Earlier I saw N103's log at
  iteration 32 (about −0.43).
- **N106 amendments adopted.**
  1. **Fixed face** = the four labels with λ > 0 at 2e−4, G3/2|G3/2 λ ≥ 0, and no other gap with λ > 1e−6. Otherwise
     "cross-face": L reported, H106 not scored (a new constraint biases L upward, against the pole). Candidates:
     E5/2|G3/2 (0.1120 at D, moving ~0.85 per unit floor drop), T2[J1]|E5/2 0.1229, E1/2|A2 0.1334.
  2. The "5.0" Σλ alternative is dropped; Σλ co-primary compares power 6.10 and pole 8.04 (log midpoint 7.00). Both
     co-primaries mostly measure ρ = Σλ(0.08)/Σλ_D. If L and Σλ disagree: "split", reported, not met.
  3. A pole hit picks the functional form only; σ_min is flat (0.0414 → 0.0401), so it would not show a branch end.
     σ_min at 0.08 reported.
  4. Also report the pin-buffer-corrected L_fc = L − Σλᵢ(gᵢ − 0.08) (up to ≈ 8e−4, one-sided toward "power"); either
     correction flipping a bar gives "graded (c- or buffer-sensitive)".
  5. L > −0.3660: "short of first order (under-converged)".
  6. **N99 out-of-sample: probably not scorable**, stated now: six inactive gaps at ctl90 lie in 0.1535–0.1838 (< 0.20)
     and N99 starts from N8end. "Same face" means exactly the four binding and no other λ > 1e−6. Add "neither" if
     Σλ_C ∉ [0.865, 1.150]. The pole's 1.071 nearly equals N99's own forecast 1.06, so a hit is not independent support.
  7. J0 swap reported against −2.438 and N90 amendment 4's −2.507; e49 with CMIN 0.06 explicitly.
- **N107 amendments adopted.**
  1. **Bars realigned** (R ≈ ρ ln ρ/(ρ − 1); J2 check ρ 1.064 → R 1.031, measured 1.03): **flat** if R ≤ 1.10
     (ρ ≤ 1.22); **power-like growth** if R ∈ [1.18, 1.33]; **pole-like** if R ≥ 1.33; graded otherwise. Σλ bars on the
     same ρ values; disagreement → "split". My prediction "grows" now means R ≥ 1.18.
  2. **DTARGET −0.4** (environment only) to keep c drift −(d − T)·λ_c/1600 under the bar up to λ_c ≈ 6 (≈ 2.4e−4 at
     λ_c 1.5); KKT certification does not depend on T. c-correction (≈ 0.04 in R) reported; c-sensitive label applies.
  3. Face rule by the six binding labels above; a zero-λ gap turning positive or a new gap is "face change", reported,
     with R still scored. Pin buffer ≈ 9e−5 (0.003 in R).
  4. "Like J0/J1" refers only to the numeric bars.
- **Launched** after these amendments.

## N108 (verification of N103 by an independent path): J1 − at gap 0.08 started from N77's floor-B minimum
- **Why.** N103 is a prospective hit for the power-law Σλ model (L −0.4287 at N77's c, Σλ 6.57). It started from N89,
  itself reached from N77 via N86. A descent from N77 directly at gap 0.08 (skipping 0.10) tests that the gap-0.08
  minimum on this face does not depend on the path.
- **Run.** `N56_GAP=0.08 N36_OBJ=devc N36_DTARGET=-1.0 N36_START=n8_n36_1+_B_devcm_14.json N36_SUFFIX=_G08_devcm108
  N36_MAXIT=400 e56 1 +` → `n36_1+_G08_devcm108.json`. c₀ = N77's endpoint c (0.1130428), which is also the common c.
- **H108 (path-independent):** a KKT minimum on N103's 8-gap face (same labels, no other λ > 1e−6) with c-corrected
  L within **2e−3** of −0.42871 and Σλ within 5% of 6.572: **replicated**. A KKT minimum on another face: "second
  minimum" (reported; N103 stands but is not unique). |ΔL| > 2e−3 on the same face: "not replicated" (would indicate a
  c-correction or convergence problem in N103).
- **Rules (as N103 with its amendments).** Void if max|c − c₀| > 1e−3 (N77 → N89 drift was 4.9e−4; the larger move here
  may approach the bar: a void is "uncertified (void)", and a rerun with DTARGET −0.6 is pre-registered for that case),
  tracking failures, preflight or "cone count changed". Non-KKT collapse: uncertified. Maxit while still falling:
  inconclusive. c-corrected L with λ_c from the labelled printing copy; e49 at GAP 0.08 (CMIN 0.06, serialised,
  n42.json restored). J1 swap against −0.437 and N103's J1 ω (0.1029).
- **Prediction (mine):** replicated.
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79ac5e9d03f158f7626809cec4b085efa9f5eba02a8d6be0b2550824131.
- **Review of N108 (fresh reviewer): go with amendments.** Shas match (N77 endpoint 56928aa9…, N103 a8d589f3…).
  Reproduced: N77 at 0.15, 9 active, Σλ 1.86491, λ_c 0.2312 (groups 3 × 0.21432, 4 × 0.16815, T2[J3]|E 0.16384,
  T1|E 0.38549); N103 at 0.08, Σλ 6.57222, λ_c 1.69785, groups 0.53421 / 0.88286 / 1.43818. The start is feasible
  (min gap 0.150); N103's 8 labels are 8 of N77's 9 binding gaps. Risks: E|T2[J1] (0.276 → 0.136 on the old path),
  G3/2|G3/2, T2[J3]|E.
- **Limitation stated:** N108 checks that N103's endpoint is path-independent, not the power-law prediction itself
  (same driver, objective, e54; N103's result is known to me). Only a different or lower minimum would change H103.
  A real second test of the power law needs a new floor (e.g. 0.07, extrapolation ≈ −0.50): to be registered after N106.
- **Amendments adopted (before the run).**
  1. c₀ (pin) = **0.1130388** (N77's endpoint c); common c = 0.1130428 (N8end), as in N103's scoring.
  2. **DTARGET −0.7** (primary; expected end drift ≈ 2.9e−4, peak ≈ 5–6e−4; a different target makes the path more
     independent). At most one rerun, only on a void, and it replaces the primary.
  3. **Tolerance:** replicated if |ΔL| ≤ 5e−4 (c-corrected, common c); graded 5e−4–2e−3; not replicated > 2e−3.
     λ_c at N108's end reported; both the linear and the trapezoid ½(λ_c,108 + λ_c,103)·Δc corrections computed;
     if either flips a label: "c-sensitive". L_fc (pin buffer) reported for both runs.
  4. **Same face** also requires the multiplier groups within 5% of 0.534 / 0.883 / 1.438 and Σλ within 5%. If the KKT
     point is on another face with L < −0.4373, the level is path-dependent and "power law favoured" holds only for
     N103's branch.
  5. Outcome order as N103 amendment 7. Maxit 400 while still falling: inconclusive if best > −0.4292; if already
     below, "lower than N103 (one-sided)". J1 adjacency to an active gap reported.
- **Launched** after these amendments.

## N107 result (`n36_3+_G08_devcm107.json`): **void** (max|c − c₀| 1.13e−3 > 1e−3, a transient at iteration 9). Descriptive only: a KKT minimum at −0.1366 (c-corrected), R ≈ 1.17
- **Void:** c − c₀ peaked at +1.13e−3 at iteration 9 (+8.7e−4 at iteration 10), then settled at +2.8e−4 from
  iteration 20. The drift model −(d − T)·λ_c/1600 (≈ 2.8e−4) matches the settled value but not the early transient
  (4× larger). Per the registered rule: **uncertified (void)**; no rerun was registered for −0.4.
- **Descriptive (not scored):** dev −0.101175 → −0.137091 (best = end, iteration 54); collapse at iteration 56 (path
  1.22; last rejects empty); best-so-far moved 1.05e−3 over the last 40 iterations (a short run); no tracking failures.
  KKT (labelled copy, GAP 0.08, 2e−4): 7 active, projected gradient 1.5e−7; T1[J2]|E1/2, E1/2|A2, A2|T2[J3] 0.48583
  each, E|T2[J1] 0.38713, T1|E 0.02207, E|E5/2 and E1/2|T2 zero: a KKT minimum. Σλ 1.867 (ρ 1.23); λ_c −1.680;
  σ_min 0.0221. Face change: T2[J3]|E (0.205 at D) released to 0.0887; E|T2[J1] grew 0.033 → 0.387.
  c-corrected L = −0.137091 + (−1.680)(0.113964 − 0.114240) = −0.13663; R = 1.17 (raw 1.18): between "flat" and
  "power-like".

## N107b (registered rerun of N107 after its void): the same test with DTARGET −0.25
- **Why.** N107 voided on an early c transient; its descriptive R (1.17–1.18) sits on the flat/power-like boundary, so
  a valid run is needed to score it. I have seen N107's void descriptive values above; the bars are unchanged from
  N107's amendments, so the rerun cannot be tuned to them.
- **Run.** `N56_GAP=0.08 N36_OBJ=devc N36_DTARGET=-0.25 N36_START=n8_n36_3+_D_devcm94_14.json
  N36_SUFFIX=_G08_devcm107b N36_MAXIT=300 e56 3 +` → `n36_3+_G08_devcm107b.json`. c₀ = 0.113964.
- **Bars (N107 amendment 1, unchanged):** flat R ≤ 1.10; power-like R ∈ [1.18, 1.33]; pole-like ≥ 1.33; graded
  otherwise; Σλ on the same ρ values; disagreement → split. Face rule, c-correction and outcome order as N107.
- **Drift:** start d − T = 0.149, settled model drift ≈ 1.6e−4; with N107's 4× transient ≈ 6e−4 (under the bar).
  A second void ends the J3 0.08 test (no further rerun).
- **Prediction (mine):** the same KKT point as N107 (L within 5e−4 after c-correction), so "graded" (R ≈ 1.17).
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79ac5e9d03f158f7626809cec4b085efa9f5eba02a8d6be0b2550824131.
- **Review of N107b (fresh reviewer): go with amendments.** Shas match. Cause of N107's transient: at iteration 9 the
  trust region was at its 0.2 cap while the iterate arrived at the 0.08 floor (8 gaps pinned); dev moved −0.006 while c
  moved +8.7e−4. The c-pin weight is not the cause; DTARGET acts only through acceptance (a step is accepted while
  800[(c_new − c₀)² − (c_old − c₀)²] < (d − T)·|Δd|), so the peak is bounded by ≈ √((d − T)·|Δd|/800), not linear in
  d − T. At T −0.25 the bound at iteration 9 is ≈ 1.0e−3 (a coin flip). No env var caps the step or WC.
- **Amendments adopted (before the run).**
  1. **DTARGET −0.18** (bound ≈ 6.4e−4; settled drift < 1e−4; c-correction ≈ 0.003 in R). T was chosen using N107's
     descriptive minimum (disclosed). The "4× ≈ 6e−4" sentence above is withdrawn.
  2. If any accepted iterate has d ≤ T + 1e−6 ("bar met"): report L ≤ −0.18 and score pole-like one-sided, uncertified
     as a minimum.
  3. The prediction is a **replication check**, not prospective; it is not counted as a hit.
  4. Distances of each co-primary to its nearest bar reported (R vs 1.10/1.18, ρ vs 1.22/1.40); "graded (c- or
     buffer-sensitive)" whenever raw, c-corrected or buffer-corrected values fall on different sides of a bar.
  5. **Path dependence:** if N107b ends > 5e−4 (corrected L) from N107 or on a different active set: "path-dependent",
     scored as registered. N107 stays void either way.
  6. The void bar is max|c − c₀| over accepted iterates; the iteration of floor arrival, the step there and the excess
     over the drift model are reported.
  7. Shas registered: `e32_n8_family.py` = 47f02d674fd668a9d0c5371b4df940401800480606430e851a7924538f942bd0; start file = c32dca0289ba5893e422d3fd38da270bb028eee2c6859a8a30067a8748e18f4b.
- **Launched** after these amendments.

## N106 result (`n36_0+_G08_devcm106.json`): L(0.08) = **−0.38610** (c-corrected; raw −0.38650), Σλ = **6.088**. **"Power law favoured" on both co-primaries** (predicted −0.38626 and 6.10); H106 (pole) **refuted**; my prediction ("power law favoured") **correct**
- **Run:** −0.289177 → −0.386503 at the end (iteration 61; trust-region collapse, path 6.79, last rejects "no decrease"
  ×4); best −0.386545 at iteration 44 (|best − end| 4.2e−5, the soft c-pin trading c against dev). No tracking
  failures. max|c − c₀| 8.6e−4 at iteration 11 (valid).
- **KKT (labelled read-only copy of e54, GAP 0.08):** at 2e−4, 5 active, projected gradient 3.1e−7; the four labels
  T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 at **1.52195 each**, G3/2|G3/2 zero: a **KKT minimum**. Σλ **6.0878**; rank 6,
  σ_min 0.0393 (flat: 0.0414 → 0.0401 → 0.0393); λ_c +1.020. At 1e−4 the same (projected gradient 3.1e−7; no pin
  buffer: gaps at 0.0800000).
- **Face (amendment 1):** fixed. The four binding labels and G3/2|G3/2 (λ 0) as at ctl90 and N90; no other gap with
  λ > 1e−6. E5/2|G3/2 arrived at 0.08038, just above the 2e−4 band (as the review anticipated), inactive.
- **c-corrected:** L = −0.386503 + 1.020·(0.1126596 − 0.1122686) = **−0.38610**. Raw and corrected both in
  (−0.3922, −0.3763): **"power law favoured"**, not c-sensitive; L_fc = L (no buffer). Distance to the power-law
  prediction −0.38626: 1.6e−4 (corrected), 2.4e−4 (raw). Pole −0.39814 is 0.012 away; first order −0.36635 is 0.020.
- **Σλ co-primary:** 6.088 against power 6.10 (0.2% off) and pole 8.04; log midpoint 7.00: **power law**. Both
  co-primaries agree (no split).
- **Per-gap growth on the fixed face:** 0.41927 (0.15) → 0.96467 (0.10) → 1.52195 (0.08); power-law prediction from the
  first two: 0.96467·(0.8)^−2.055 = 1.5259 (0.3% off).
- **Identity:** matched ω (−2.761, 0.8042, 1.6405, 2.1835); J0 0.0018 from N90's −2.7628; 0.32 from −2.438 and 0.25
  from −2.507; comparator J2 far: no swap.
- **Checks:** e49 (`n106_verify.json`, GAP 0.08, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 4e−11, fit dev −0.3865031, eig vs e38 c3 1.6e−9, min gap 0.08000000.
- **Reading:** second prospective hit for the two-point power law (after N103 on J1, which I had not favoured): on a
  fixed face the gap multipliers follow Σλ ∝ f^−k with k fitted from two floors, and the integrated envelope predicts
  the level at a new floor to ≤ 2.4e−4. Per the protocol this is a significance claim: an adversarial review and an
  independent check follow before it enters FINDINGS as more than "two prospective hits".

## Adversarial review of the power-law claim (N103 + N106): **not supported as stated; weakly supported on J0 only**
- **Alternatives (two-point fits integrated from L_D, against the c-corrected observations).** J0: power law −1.6e−4,
  a + b/f² +1.2e−4, fixed k = 2 +4.6e−4 all hit; a + b/f (+4.6e−3), exp (+5.3e−3), linear (+1.1e−2) and pole
  (−1.2e−2) miss. J0 excludes exp, 1/f, linear and pole forms but cannot separate a power law from ~1/f² + const. J1:
  with the natural two-point fit (0.15/0.10) the power law misses by −3.5e−3, the worst of five near models; only the
  registered three-point log fit (k 1.90, which includes the cross-face 0.20 point) hit (−1.4e−3). J1's local
  exponents wander (1.60, 2.10, 1.83). J2: all models within 9e−4.
- **Bars and forking.** The registered "power law favoured" bands were ±~0.008 wide; on N103 and N106, 5 of 9 smooth
  interpolants land inside them, so the registered category only rejected the pole. "≤ 2.4e−4" is J0's raw error,
  a post-hoc number; J1's error was 1.4e−3. My N106 prediction followed sight of N103's log (disclosed).
- **Faces.** The J1 fit crossed a face change (9 gaps at 0.20/0.15, 8 at 0.10/0.08).
- **Systematics.** J0's c-correction (4.0e−4) exceeds its 1.6e−4 hit; J1's (1.86e−3) exceeds its 1.4e−3 miss, and its
  pin buffer (≈ −3.2e−4) widens the miss.
- **Independence.** J0's four binding labels are a subset of J1's (and J2's) 8-gap face; the same group has local
  exponent 2.04 under the J0 objective, 2.49 under J1 and 0.27 under J2, so k belongs to the objective, not the face.
  J1's Σλ mixes groups with k 0.80, 1.62, 2.49, so an aggregate power law must drift. k is not universal (J2 ≈ 0.55).
- **Analytic reading.** f²Σλ is nearly constant (J0 0.0377 / 0.0386 / 0.0390; J1 0.047 / 0.042 / 0.044 / 0.042), i.e.
  L ≈ C − A/f, the envelope of an objective with a gap denominator: dev's T2 term contains K = ½cot(Δ/2) ≈ 1/Δ
  (`e46_n33_axial.py` lines 49–53). Power-law growth is structurally expected; a finite pole never was. The naive
  exponent would be 3 (T2 quadratic in K), so k ≈ 2 is not derived.
- **J0's face is about to end:** E5/2|G3/2 at 0.08038 and falling 1.58 per unit floor, G3/2|G3/2 at 0.08014 with λ 0;
  no fixed-face J0 test below ≈ 0.079.
- **Corrected wording (adopted):** "On J0's fixed four-gap − face, Σλ at f = 0.15, 0.10, 0.08 fits A·f^−k with k ≈ 2.05
  (local 2.055, 2.043), consistent with L ≈ C − A/f; a two-floor fit predicted L(0.08) within 1.6e−4 against a
  c-correction of 4e−4, but A/f² + const or fixed k = 2 do equally well, and exp, 1/f, linear and pole forms are
  excluded (errors 5e−3 to 1.2e−2). On J1 a cross-face three-floor log fit hit to 1.4e−3 (inside its 1.9e−3
  c-correction); the two-floor fit missed by 3.5e−3, no better than exp or 1/f. The exponent is cluster-specific
  (J2 ≈ 0.55)."

## N109 (decisive test designed by the adversarial review): J1 − at gap 0.06 on the 8-gap face
- **Why.** The 8-gap J1 face has two measured floors (0.10, 0.08) and a projected margin of ≈ +0.05 at 0.06
  (E|T2[J1] 0.136; T2[J3]|E 0.138 and rising). At 0.06 the smooth models finally separate (at 0.07 power and exp
  differ by only 1.3e−3).
- **Run.** `N56_GAP=0.06 N36_OBJ=devc N36_DTARGET=-0.62 N36_START=n8_n36_1+_G08_devcm103_14.json N36_SUFFIX=_G06_devcm109
  N36_MAXIT=300 e56 1 +` → `n36_1+_G06_devcm109.json`. c₀ = N103's end c (0.1119482). DTARGET near the expected level
  to keep the c transient small (λ_c ≈ 2.5 expected).
- **Predictions** (ΔL = L(0.06) − L(0.08) at common c; Σλ(0.06)): aggregate power (k 1.835) −0.1710 / 11.14;
  three-point k 1.90 −0.1714 / 11.28; a + b/f² −0.1723 / 11.34; per-group power −0.1736 / 11.55 (per-gap λ: J2 group
  0.672, J0 group 1.809, T1|E 2.292); k = 2 −0.1753 / 11.68; a + b/f −0.1647 / 10.25; exp −0.1624 / 9.90; pole
  (f₀ 0.0405) −0.1832 / 13.30; first order −0.1314 / 6.57.
- **H109 (primary on Σλ at 2e−4):** aggregate power law if Σλ ∈ [10.9, 11.4]; "steepening" (per-group / 1/f²) if
  [11.45, 12.2]; power law refuted (exp / 1/f) if ≤ 10.6; pole if ≥ 12.5; graded in the gaps between. **Secondary:**
  per-group λ within 3% of the per-group power prediction; ΔL against the table (c-corrected, pin-buffer corrected).
- **Rules (as N103 with amendments).** Fixed face = N103's 8 labels with λ > 0 and no other gap with λ > 1e−6; a new
  binding gap scores "cross-face" (reported, not scored). Void if max|c − c₀| > 1e−3 over accepted iterates. Any
  KKT-certified endpoint scored whatever its status; non-KKT collapse uncertified; maxit still falling inconclusive.
  "Bar met" (d ≤ T + 1e−6) → L ≤ −0.62, one-sided. c-correction linear and trapezoid; "c-sensitive" if either flips
  a label. e49 at GAP 0.06 (CMIN 0.06, serialised, n42.json restored). J1 swap against N103's J1 ω (0.1029) and −0.437.
- **Prediction (mine):** "steepening" (per-group power), because J1's Σλ mixes groups with different exponents.
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79ac5e9d03f158f7626809cec4b085efa9f5eba02a8d6be0b2550824131.
- **Review of N109 (fresh reviewer): go with amendments.** Shas match. Reproduced: N89 groups 0.44662 / 0.50562 /
  1.00192, Σλ 4.36423, λ_c 1.1485; N103 groups 0.53421 / 0.88286 / 1.43818, Σλ 6.57222, λ_c 1.6978; the whole
  prediction table (per-group per-gap 0.673 / 1.811 / 2.292). Bars contiguous (log midpoints 10.69, 11.34, 12.46).
  Driver: nothing assumes gap ≥ 0.08 (all gap logic reads E17.GAP live; preflight is gap-independent); e49's
  `__main__` hardcodes 0.15, so the wrapper is used. c transient: expected peak ≈ 5–8e−4 (void risk ≈ 10–20%). Face:
  projected inactive gaps at 0.06 stay ≥ 0.110 (E|T2[J1]); low face-change risk.
- **Amendments adopted (before the run).**
  1. "Bar met" (only if ΔL ≤ −0.1894, beyond the pole): "pole or beyond, one-sided; Σλ unscored". T −0.62 kept.
  2. **Void is final:** descriptive results only, no rerun.
  3. **Bands relabelled:** [10.9, 11.4] = "k ≈ 1.8–1.9 or a + b/f² (not separable)"; [11.45, 12.2] = "steepening
     (per-group / k = 2)".
  4. **Σλ systematics reported:** the fit points are at different c (∂Σλ/∂c ≈ −27; N89's Σλ at N103's c ≈ 4.380, moving
     the aggregate prediction to ≈ 11.10); pin buffer ≈ −0.3%. "c/buffer-sensitive" if either flips a bar.
  5. **Per-group λ is a scored co-primary:** per-group power predicts 0.673 / 1.811 / 2.292; aggregate scaling predicts
     0.906 / 1.497 / 2.438 (6–35% apart). Nearest (summed squared log error) wins; local exponents reported against
     0.803 / 2.498 / 1.620.
  6. **Face rule:** any of the 8 labels with λ ≤ 1e−6 or gap > 0.0602 → cross-face. Σλ at 2e−4 and 1e−4 reported;
     J1 adjacency reported (E|T2[J1] is J1's neighbour).
  7. Shas: `e32_n8_family.py` 47f02d674fd668a9d0c5371b4df940401800480606430e851a7924538f942bd0; start (N103 endpoint) a8d589f3e924796b0c7e8c7faad944be94ecd7af33e5967701349c0923faa9e0; N89 endpoint 872b4ab739c42019b50628452e07b5584b5287c9c4d2b871e9915124b8526106. e49 via the wrapper
     `verify(f, 1, 0.06)` with E17.GAP 0.06, CMIN 0.06.
  8. If N108 finds a different or lower 0.08 minimum, N109 speaks only for N103's branch.
  9. **MAXIT 400.** Outcome order: void → other wall → non-KKT collapse → maxit (inconclusive) → bar met → cross-face →
     H109.
- **Launched** after these amendments.

## N99 result (`n36_0+_C_devcm99.json`): a KKT minimum at **dev +0.00579** on a different face. **Cross-branch: not an envelope test** (amendment 5); H99, H99b and the N106 out-of-sample check **not scored**
- **Run:** 0.017714 → **0.005785** (min = end, iteration 298); status maxit 300 (path 5.37; last rejects empty); the
  best-so-far moved 1.8e−8 over the last 40 iterations (settled from about iteration 50: 0.00582 → 0.00578). No
  tracking failures; max|c − c₀| 2.5e−4 (valid).
- **KKT (labelled read-only copy of e54, GAP 0.20):** at 2e−4, 8 active, projected gradient 7.3e−7 (< 1e−6); binding
  T1|E 0.02686, E|T2[J1] 0.02387, T2|G3/2 and G3/2|T1 0.0023 each; four zero-λ gaps (E5/2|G3/2, G3/2|G3/2, G3/2|T1[J2],
  A1|G3/2). A **KKT minimum** (certified at maxit, scored per the later "any certified endpoint" convention). Σλ_C =
  **0.0553**; rank 9, σ_min 0.049; λ_c +0.069. At 1e−4: 5 active, projected gradient 7.6e−4.
- **c-corrected (to N8end's c):** +0.00579 (shift 3e−6).
- **Branch (amendment 5):** ctl90's binding four (T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2) are not binding here (only
  A1|G3/2 is active, at λ 0); the 4-equal pattern is absent. So **cross-branch: not an envelope test**. H99's number
  would read "refuted" (L ≥ −0.060), but under the registered branch rule it is not an envelope result.
- **N106 out-of-sample check:** not on J0's four-gap face, so **not scored** (as the N106 review expected).
- **Registered follow-up (C → B release of this endpoint):** deferred, and disclosed as such; the strategic review
  killed release-to-known-level runs.
- **Identity:** matched ω (−2.4557, −0.2732, 0.8877, 2.7093); J0 is 0.018 from −2.438; comparator J2 far: no swap.
- **Checks:** e49 (`n99_verify.json`, GAP 0.20, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 2.5e−10, fit dev 0.0057847, eig vs e38 c3 1.3e−9.
- **Reading (descriptive):** from N8end at gap 0.20, J0's − descent stops almost at once (Δ −0.012) in a KKT minimum
  with tiny multipliers (Σλ 0.055), far above the B-branch level (−0.162). The − side's level is strongly
  path-dependent at gap 0.20; N97 (J2) and N92 (J1) found the deep branch from N8end, J0 does not.
- **Prediction (mine, H99 met):** not scorable.

## N110 (own idea; from the adversarial review's face projection): where J0's four-gap face ends. J0 − at gap 0.07
- **Why.** The adversarial review projected that J0's fixed − face (four binding labels, G3/2|G3/2 at λ 0) ends near
  f ≈ 0.079: E5/2|G3/2 sat at 0.08038 at N106 and falls ≈ 1.58 per unit of floor. This registers the face change as a
  prediction, with the fixed-face power law as the alternative.
- **Run.** `N56_GAP=0.07 N36_OBJ=devc N36_DTARGET=-0.55 N36_START=n8_n36_0+_G08_devcm106_14.json
  N36_SUFFIX=_G07_devcm110 N36_MAXIT=400 e56 0 +` → `n36_0+_G07_devcm110.json`. c₀ = N106's end c (0.1122686).
  DTARGET near the expected level (raw ≈ −0.46) to limit the c transient (N107b mechanism).
- **Predictions.**
  - **Face change (mine, from the projection):** at the endpoint E5/2|G3/2 (or G3/2|G3/2) binds with λ > 1e−6.
  - Fixed-face power law (Σλ ∝ f^−2.05 from 0.15/0.10/0.08) if no face change: L(0.07) = **−0.4560** (c-corrected to
    N106's c basis), Σλ(0.07) = 8.03.
- **H110 (face change):** met if any label outside the four (plus G3/2|G3/2 at λ 0) binds with λ > 1e−6 at 2e−4 at a
  KKT minimum. Refuted if the endpoint stays on the four-gap face; then the power-law level is scored as a third test
  (|L + 0.4560| ≤ 2e−3 "power law holds", else reported with the signed error).
- **Secondary (if met):** L − (−0.4560) (a new constraint should make L higher than the fixed-face value; registered
  sign: positive), the new binding gap's λ and Σλ.
- **Rules (as N106/N109).** Void if max|c − c₀| > 1e−3 over accepted iterates (void is final; descriptive only).
  Any KKT-certified endpoint scored; non-KKT collapse uncertified; maxit still falling inconclusive. "Bar met"
  (d ≤ T + 1e−6) → reported one-sided. c-correction linear and trapezoid; pin buffer reported. e49 via the wrapper at
  GAP 0.07. J0 swap against N106's J0 ω (−2.761).
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79ac5e9d03f158f7626809cec4b085efa9f5eba02a8d6be0b2550824131.

## N107b result (`n36_3+_G08_devcm107b.json`): valid. L(0.08) = **−0.13664** (c-corrected), **R = 1.170**, **ρ = 1.229**: **graded** on both co-primaries (between "flat" and "power-like"); a replication check, not a hit
- **Run:** −0.101175 → −0.136718 at the end (iteration 68, collapse, path 1.33, last rejects empty); min −0.136725 at
  iteration 36. max|c − c₀| **3.8e−4** at iteration 10 (valid; the acceptance-bound estimate 6.4e−4 held). No tracking
  failures.
- **KKT (labelled copy, GAP 0.08):** 7 active at 2e−4, projected gradient 7.2e−8; binding T1[J2]|E1/2, E1/2|A2,
  A2|T2[J3] 0.48475 each, E|T2[J1] 0.38568, T1|E 0.02225; E|E5/2 and G3/2|E1/2 at λ 0: a **KKT minimum**. Σλ 1.8622
  (ρ = 1.229); λ_c −1.678; σ_min 0.0242.
- **c-corrected:** L = −0.136718 + (−1.678)(0.113964 − 0.1140096) = **−0.13664**; R = 1.170 (raw 1.1725; pin-buffer
  corrected 1.171). No correction crosses a bar. Distances to the nearest bars: R 0.010 below 1.18; ρ 0.009 above 1.22.
- **Score (N107 amendment 1):** R ∈ (1.10, 1.18) and ρ ∈ (1.22, 1.40): **graded** on both; no split.
- **Path dependence (amendment 5):** corrected L within 1e−5 of N107's descriptive −0.13663 and the same binding set;
  the zero-λ members differ (N107: E1/2|T2; N107b: G3/2|E1/2). By the registered wording ("different active set") this
  is labelled **path-dependent (degenerate zero-λ members only)**; the level and multipliers agree.
- **Face (vs N94b):** T2[J3]|E (binding at 0.10) released to 0.0884; E|T2[J1] grew 0.033 → 0.386; a face change, as in
  N107; R still scored (amendment 3).
- **Checks:** e49 (`n107b_verify.json`, GAP 0.08, serialised; n42.json restored): checks_ok True, retract_move 6e−14,
  fit dev −0.1367179, eig vs e38 c3 1.4e−8.
- **Reading:** J3's − level grows moderately below gap 0.10 (R 1.17), between J2 (1.03) and J0/J1 (1.22–1.26), across a
  face change. My prediction (grows, R ≥ 1.18) **failed narrowly**.
- **Review of N110 (fresh reviewer): go with amendments.** Shas match (start file ca166909…e49). Reproduced ctl90 /
  N90 / N106: Σλ 1.67709 / 3.85867 / 6.08780; λ_c 0.577 / 0.827 / 1.020; per-gap 0.41927 / 0.96467 / 1.52195;
  σ_min 0.0414 / 0.0401 / 0.0393. E5/2|G3/2 margins 0.00456 / 0.01195 / 0.00038 (non-monotone): floor crossing at
  f ≈ 0.0793 (linear) / 0.0795 (quadratic); margin at 0.07 −0.0054 / −0.0085. So H110 is close to certain if the trend
  holds (**low information, stated**). G3/2|G3/2 is weakly active with λ ≈ 0 at all three floors.
- **Amendments adopted (before the run).**
  1. Fixed-face prediction re-registered on N106's c basis (c₀ = 0.1122686): **L = −0.4564 ± 0.0002**, Σλ 8.00 ± 0.03
     (a + b/f² −0.4562; first order −0.4474). The earlier −0.4560 was on N90's c basis.
  2. **"Binding"** requires: gap ≤ floor + 1e−5; unrounded λ ≥ 0.01; active at both 2e−4 and 1e−4; and dropping it
     raises the projected gradient above 1e−6. λ in (1e−6, 0.01): "weakly active", not a face change. λ printed
     unrounded (scratch copy of the labelled e54 with more digits).
  3. **Outcomes split:** H110 met only if E5/2|G3/2 binds; "face change, other label" if G3/2|G3/2 or any other gap
     binds; "face change (release)" if one of the four has λ < 0.01 or gap > 0.0702; "graded" if the 2e−4 and 1e−4
     bands disagree.
  4. The secondary's sign is scored only if |L − L_pred| > 1e−3 (c-corrected); otherwise "indistinguishable".
  5. **DTARGET −0.50** (late-arrival bound ≈ 6e−4). "Bar met" = L ≤ −0.50, one-sided. Floor-arrival iterations and the
     trust-region size there reported.
  6. Per-gap λ of the four (equal so far), rank and σ_min reported; degeneracy between E5/2|G3/2 and G3/2|G3/2 watched.
  7. Shas: e32 47f02d67…bd0; start ca16690967d0cc016467c8611ccca9305aad53b8be2455745500fcdf8bda1e49. e49 via the wrapper
     at GAP 0.07, CMIN 0.06, serialised, n42.json restored.
  8. A fixed-face pass at the 2e−3 band would only show consistency; it does not separate the power law from
     a + b/f² or k = 2.
- **Launched** after these amendments.

## N108 result (`n36_1+_G08_devcm108.json`): **void** (max|c − c₀| 1.039e−3 > 1e−3 at iteration 18). Descriptive: the same face and level as N103 (ΔL 3e−6 after c-correction)
- **Void:** c − c₀ (c₀ = 0.1130388) peaked at 1.039e−3 at iteration 18, 3.9e−5 over the bar. Per amendment 2, one
  rerun is allowed and replaces the primary (N108r below).
- **Descriptive (not scored):** −0.172485 → −0.429204 (iteration 232, collapse, path 3.81); best-so-far moved 9e−7 over
  the last 40 iterations; no tracking failures. KKT (labelled copy, GAP 0.08): 8 active, projected gradient 2.1e−7;
  groups 0.52923 × 3, 0.88231 × 4, T1|E 1.42806 (within 1% of N103's 0.534 / 0.883 / 1.438); Σλ 6.545 (0.4% from
  6.572); λ_c 1.695; σ_min 0.0468. Same 8 labels, all at 0.0800–0.0801; next gaps E|T2[J1] 0.136, T2[J3]|E 0.139.
  c-corrected to N8end's c: −0.429204 + 1.6948·(0.1130428 − 0.1127520) = −0.428711, against N103's −0.428708.

## N108r (the one registered rerun of N108; replaces it): DTARGET −0.46
- **Run.** As N108 but `N36_DTARGET=-0.46 N36_SUFFIX=_G08_devcm108r`. The acceptance bound scales as √(d − T): from
  T −0.7 (d − T ≈ 0.53 at the transient) to −0.46 (≈ 0.29) it shrinks by ≈ 0.74, so the expected peak ≈ 7.7e−4.
  "Bar met" (d ≤ −0.46 + 1e−6) would mean L below N103 by > 0.03: reported one-sided.
- All N108 bars and rules unchanged (replicated if |ΔL| ≤ 5e−4 at common c, same face with groups within 5%). The
  descriptive N108 values are known to me; this is a replication, not a prediction. A void here is final.

## Analysis (no run; one subagent, read-only): why the J0 multipliers grow as f^−2, not f^−3
Scripts committed as `experiments/k2/dec.py` (per-cluster decomposition of dev, checks c2 and T2 against e46),
`experiments/k2/kktterms.py` (per-term KKT attribution for J0) and `experiments/k2/kktJ.py` (J1/J2 group attribution).
- **Only one cluster carries the gap denominator on J0's face:** the unmatched T2 at Δ = 4f (the four binding gaps are
  T2's spacers through A1, G3/2, E1/2). A1 has w = ‖P_A1 D_z b‖² = 0 for the + band by selection rule; G3/2 and E1/2 are
  spinor and do not couple to J0 through D. Hence the four λ are exactly equal: raising any one gap moves T2 away from J0
  by the same amount.
- **Mechanism.** T2's diagonal piece is −κ²w = −κq with q = κw. The family enforces c2 = ⟨u|K|u⟩ = Σ_c κ_c w_c = 0
  (checked: c2 = 0 at all three endpoints), so q_T2 = −Σ_others κ_c w_c = O(0.1), set by distant clusters (mainly
  T2[J3]). So w_T2 = q/κ ≈ |q|·Δ (measured w/Δ 0.091, 0.101, 0.107): the coupling weight shrinks with the gap, diag ≈
  −|q|/Δ (not 1/Δ²), λ ≈ |q|·|κ′| ≈ |q|/Δ², and Σλ ≈ 4|q|/(4f)² = |q|/(4f²): **exponent 2**. With w fixed the exponent
  would be 3 (and λ at 0.15 would be 2.02, not 1.68).
- **Numbers (f = 0.15 / 0.10 / 0.08):** T2 total −0.295 / −0.424 / −0.521; T2-cluster diag −0.143 / −0.247 / −0.329;
  q_T2 −0.088 / −0.100 / −0.106; κ_T2 −1.62 / −2.47 / −3.10; T1 ≈ 0.132 flat. KKT attribution of Σλ (1.677 / 3.859 /
  6.088): diag 76% / 81% / 83%, cross 0.42 / 0.77 / 1.06. The slow growth of |q| (∝ Δ^−0.3) lifts diag's local
  exponent to 2.2; the cross term (∝ κ√w, local exponent 1.45) dilutes; together 2.05.
- **Elsewhere the mechanism predicts no universal 2:** k ≈ 2·(d ln Δ_N/d ln f) + q drift − cross dilution, for the
  nearest D-coupled tensor cluster N. **J1:** N is the unmatched T1 at Δ_N = f + 0.136 (not ∝ f), predicting k ≈ 1.7
  for the T1|E group (measured 1.62; aggregate 1.83); the J0- and J2-group exponents (2.49, 0.80) are lever-arm effects
  of the face geometry (the gaps sum to 2π), so an aggregate power law must drift. **J2:** T2[J3] at Δ = 3f, but its
  diag (+0.75) is cancelled by the cross term with T2[J1] (−1.79); Σλ is carried by the J0-group gaps acting indirectly,
  giving the near-flat k ≈ 0.3–0.55.
- **Caveat:** for J1 and J2 the binding sets exist only at the 2e−4 threshold (pin buffer); at 1e−4 the KKT fit fails.
- **Bearing on N109 (registered, running; nothing changed):** the mechanism expects J1's aggregate exponent to drift
  rather than follow one power law, consistent with my registered "steepening (per-group)" prediction, but it was
  derived after N109's registration and is not used for scoring.

## N111 (own idea; mechanism test): J2 − at gap 0.06. Does the cancellation that keeps J2 flat persist?
- **Why.** The k = 2 analysis says J2's Σλ stays near-flat because T2[J3]'s diagonal term (+0.75) is cancelled by its
  cross term with T2[J1] (−1.79). If the cancellation persists to 0.06, J2 keeps k ≈ 0.3 while J1 (N109) grows; if it
  breaks (or the face changes), J2's Σλ will jump. Registered blind to N109's outcome (running).
- **Run.** `N56_GAP=0.06 N36_OBJ=devc N36_DTARGET=-0.20 N36_START=n8_n36_2+_G08_devcm104_14.json
  N36_SUFFIX=_G06_devcm111 N36_MAXIT=400 e56 2 +` → `n36_2+_G06_devcm111.json`. c₀ = N104's end c (0.1137964); start
  sha 75850451bd7c7e534de9686c61638291c4f8c8e89bf2975f4308138b326800f5. DTARGET near the expected raw level (≈ −0.176) to limit the c transient.
- **Predictions** (ΔL = L(0.06) − L(0.08), at N104's c): aggregate power (k 0.278) ΔL −0.01577, Σλ(0.06) 0.822;
  per-group power ΔL −0.01583, Σλ 0.831 (T1|E 0.0715, J2-group 0.0419 each, J0-group 0.1584 each); first order
  −0.01518 (Σλ 0.759, a lower bound under rising Σλ).
- **H111 (cancellation persists):** met if, on N104's 8-label face, Σλ(0.06) ∈ [0.76, 0.92] (ρ = Σλ/0.7588 ≤ 1.21).
  "Growth" if Σλ ≥ 1.0 (ρ ≥ 1.32); graded between. Face change (any other label binding with λ ≥ 0.01, or one of the
  8 with λ < 0.01 or gap > 0.0602): "cross-face", reported with Σλ, not scored. Secondary: ΔL within 1e−3 of −0.0158.
- **Rules (as N109/N110).** Binding = gap ≤ floor + 1e−5, unrounded λ ≥ 0.01, active at 2e−4 and 1e−4 (the J2 face
  showed a pin-buffer pattern at 1e−4 in N104: if the 1e−4 band disagrees, score on 2e−4 and label "graded (buffer)").
  Void if max|c − c₀| > 1e−3 over accepted iterates (final; descriptive only). Any KKT-certified endpoint scored;
  non-KKT collapse uncertified; maxit still falling inconclusive; "bar met" (d ≤ −0.20) one-sided. c-correction linear
  and trapezoid. e49 via the wrapper at GAP 0.06. J2 swap against N104's J2 ω (1.4419).
- **Prediction (mine):** met (Σλ ≈ 0.82–0.83).
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79a…4131; e32 47f02d67…bd0.
- **Review of N111 (fresh reviewer): go with amendments.** Shas match (start 75850451…00f5; N95 f9694abe…26a8).
  Reproduced: N104 Σλ 0.758813 (groups 0.043603 / 0.042958 × 3 / 0.146584 × 4), λ_c −0.79192; N95 Σλ 0.713148;
  aggregate k 0.2781 → Σλ 0.8220, ΔL −0.015770; per-group (k 1.727 / −0.084 / 0.269) → 0.0717 / 0.0419 / 0.1584,
  Σλ 0.8310, ΔL −0.015834; first order −0.015176. c basis: ∂Σλ/∂c ≈ +9.4 (Maxwell relation); moving N95 to N104's c
  shifts Σλ(0.06) by 0.7%. **Low information:** the local exponent is already falling (0.54 → 0.28); all no-growth
  models give 0.76–0.83, so "met" is near certain a priori (stated).
- **Pre-launch mechanism baseline (`k2/kktJ.py`, JJ 2, NEAR T2[J3], on N104 at 0.08):** J2 group (gaps T1[J2]|E1/2,
  E1/2|A2, A2|T2[J3]; λ 0.0430 each) has per-group responses diagN +0.7510, crossN −1.7891 (crossN/diagN = −2.38),
  restT2 +0.8612, T1 +0.3058; the J0 group (λ 0.1470 each) carries 0.586 of Σλ 0.759 with diagN +0.784.
- **Amendments adopted (before the run).**
  1. **Binding rule for the 8 known labels:** gap ≤ floor + 1.5e−4, λ ≥ 0.01 at 2e−4, projected gradient ≤ 1e−6, and
     N110's drop test. The 1e−4 band is reported descriptively only (7 of 8 sit at floor + 1.00e−4 by the pin buffer).
  2. **Bands:** met (no growth) if Σλ ≤ 0.92 (ρ ≤ 1.21); "falling" if Σλ < 0.70 (still no growth); growth if
     Σλ ≥ 1.0 (ρ ≥ 1.32); graded between. Σλ = the sum over the 8 labels at 2e−4; weakly active gaps (1e−6 < λ < 0.01)
     reported separately, not a face change.
  3. The scored content is binary (growth vs no growth); the aggregate / per-group 1% difference is descriptive.
  4. **Registered co-primary (mechanism):** J2-group per-gap λ, predicted 0.0419; "**cancellation breaks**" if ≥ 0.055
     (k ≥ 0.86). "Cancellation persists" also requires crossN/diagN ≤ −1 for the J2 group at 0.06 (baseline −2.38).
     H111 is renamed "no Σλ growth"; Σλ growth via the J0 group alone (per-gap ≈ 0.20) would be J0-like indirect
     growth, not a cancellation break.
  5. **A void is impossible by construction:** the residual norm only decreases from (d − T, 0) = (0.0396, 0), so
     |c − c₀| < 0.0396/40 = 9.9e−4. DTARGET stays −0.20. Σλ corrected to c₀ with ∂Σλ/∂c ≈ 9.4; "c-sensitive" if it flips
     a bar. "Bar met" needs ΔL ≤ −0.040: "growth (one-sided, uncertified)".
  6. ΔL secondary is report-only (the pin buffer cancels in ΔL).
  7. Face risk low (G3/2|G3/2 0.1398, E5/2|G3/2 0.1513, T2[J1]|E5/2 0.1772 projected at 0.06; release unlikely).
  8. Outcome order: void → other wall → non-KKT collapse → maxit → bar met → cross-face → H111. e32 and start shas
     registered (match).
- **Launched** after these amendments.

## N110 result (`n36_0+_G07_devcm110.json`): valid. **H110 refuted**: the four-gap face did not end before 0.07 (E5/2|G3/2 at 0.0816, not binding). Fixed-face level L(0.07) = **−0.45624** (c-corrected), within the power-law band (consistency only)
- **Run:** −0.386503 → −0.456280 (iteration 80, trust region collapsed, path 2.97, last rejects "no decrease" ×4); min
  −0.456283 at iteration 44; best-so-far moved 8.8e−4 over the last 40 iterations. Floor reached at iteration 12 (min
  gap 0.0702 at 10, 0.0700 from 12). The trust-region radius is not stored in the output (not reported). max|c − c₀|
  **1.73e−4** at iteration 10: valid. No tracking failures.
- **KKT (unrounded labelled copy, GAP 0.07):** 5 active at 2e−4 and at 1e−4 (bands agree), projected gradient 2.3e−7;
  T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 at λ **1.99709** each (equal, as the k = 2 analysis requires); G3/2|G3/2 at
  0.0700915 with λ −3.5e−9 (weakly active, not binding); Σλ **7.98838**; λ_c 1.15795; σ_min 0.0390; rank 6. A **KKT
  minimum** on the same four-gap face. Next gaps: **E5/2|G3/2 0.0815822**, E1/2|A2 0.1092, T2[J1]|E5/2 0.1193.
- **Score (amendment 3):** E5/2|G3/2 does not bind and no other label binds or releases: **H110 refuted**. The
  reviewer's projection (crossing at f ≈ 0.079, margin −0.005 to −0.009 at 0.07) failed: the margin went from 0.00038
  at 0.08 to **+0.0116** at 0.07, i.e. E5/2|G3/2 moved away from the floor. Its margin is non-monotone
  (0.00456 / 0.01195 / 0.00038 / 0.01158 at 0.15 / 0.10 / 0.08 / 0.07), so the linear projection was not justified.
- **Third test (fixed-face level, amendment 1):** c-corrected to N106's c: L = −0.456280 + 1.15795·(0.1122686 −
  0.1122369) = **−0.45624** (trapezoid with N106's λ_c 1.020: −0.45625). Against −0.4564 ± 0.0002: error +1.6e−4,
  inside ±2e−3: **"power law holds"**. Σλ 7.988 against 8.00 ± 0.03: inside. Secondary sign: |L − L_pred| < 1e−3,
  **indistinguishable** (amendment 4). Per amendment 8 this is consistency only: a + b/f² predicted −0.4562 (error
  4e−5, closer than the power law). Per-gap λ 1.52195 → 1.99709, local exponent ln(1.3122)/ln(8/7) = **2.04**,
  matching the mechanism's ≈ 2.05.
- **Checks:** e49 (`n110_verify.json`, GAP 0.07, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 2e−11, min_gap 0.0700000, fit dev −0.4562805, eig vs e38 c3 5.6e−9. Identity: matched ω (−2.7579,
  0.8206, 1.6682, 2.1875); J0 0.0031 from N106's −2.761; no swap.
- **Reading:** J0's − face persists to 0.07 with four equal multipliers growing as f^−2.04; the level follows the
  registered fixed-face extrapolation to 1.6e−4. My face-change prediction failed.

## N112 (own idea): how fast J3's − multipliers grow below 0.08. J3 − at gap 0.06
- **Why.** J0 and J1 multiplier sums grow with local exponents ≈ 2 (J0 per-gap 2.04 at 0.07, mechanism: an unmatched
  T2 at Δ = 4f); J2 is near-flat (cancellation). J3 sits between: ρ = Σλ(0.08)/Σλ(0.10) = 1.229, local exponent
  k = ln 1.229/ln 1.25 = **0.92**, across a face change. No mechanism exists for J3 yet. This asks whether J3's growth
  continues at k ≈ 0.9, flattens (J2-like) or steepens toward J0/J1's 2.
- **Data (N107b, gap 0.08):** L −0.136718 raw at c 0.1140096; Σλ 1.8622; λ_c −1.678; binding T1[J2]|E1/2, E1/2|A2,
  A2|T2[J3] 0.48475 each, E|T2[J1] 0.38568, T1|E 0.02225.
- **Run.** `N56_GAP=0.06 N36_OBJ=devc N36_DTARGET=-0.22 N36_START=n8_n36_3+_G08_devcm107b_14.json
  N36_SUFFIX=_G06_devcm112 N36_MAXIT=400 e56 3 +` → `n36_3+_G06_devcm112.json`. c₀ = 0.1140096 (N107b's end c, the
  common c). DTARGET near the expected level (d − T at the start 0.083, as N107b's 0.079, where the peak was 3.8e−4).
- **Predictions (power law Σλ ∝ f^−k from 0.08, step ratio 4/3):** ρ₆ = Σλ(0.06)/1.8622 and
  R₆ = (L(0.08) − L(0.06))/(0.02·1.8622), both at c 0.1140096.
  - flat (k = 0): ρ₆ 1.00, Σλ 1.86, L −0.1739, R₆ 1.00.
  - continues (k = 0.92): ρ₆ 1.30, Σλ 2.43, L **−0.1790**, R₆ 1.14.
  - steepens (k = 2): ρ₆ 1.78, Σλ 3.31, L −0.1863, R₆ 1.33.
- **H112 (primary, ρ₆):** "flat" if ρ₆ ≤ 1.12; **"continues"** if ρ₆ ∈ [1.20, 1.42] (k 0.63–1.22); "steepens" if
  ρ₆ ≥ 1.54 (k ≥ 1.5); graded otherwise. Co-primary R₆ on the bands R₆ ≤ 1.05 / [1.08, 1.19] / ≥ 1.25; disagreement
  with ρ₆ → "split". **My prediction: continues.**
- **Rules (as N107b).** Void if max|c − c₀| > 1e−3 over accepted iterates (a void is final; descriptive only).
  KKT-certified endpoint scored at 2e−4 (λ ≥ 0, projected gradient < 1e−6), 1e−4 reported; non-KKT collapse
  uncertified; maxit still falling inconclusive; "bar met" (d ≤ T + 1e−6) one-sided. c-correction L + λ_c(c₀ − c),
  linear and trapezoid. Face by labels against N107b's five binding labels; a face change is reported and ρ₆ still
  scored (as N107 amendment 3). e49 via the wrapper at GAP 0.06, CMIN 0.06, serialised, n42.json restored. J3 swap by
  matched labels against N107b's J3 ω.
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79a…4131; start file
  5c76ec20824d6905abe825b7ce8a2f88c26d3de5a4972e1a547795a486b44cd8.
- **Review of N112 (one fresh reviewer): go with amendments.** Shas match (e32 47f02d67…bd0; N94b file c32dca02…8f4b).
  Arithmetic reproduced (ρ₆ 1.000 / 1.303 / 1.778; R₆ 1.000 / 1.1376 / 1.3333). Bands separated by ≫ noise; exact ρ→R
  edges 1.056 / 1.092 / 1.188 / 1.238. Void risk low (siblings at gap 0.06 peaked 2.3e−4 and 1.1e−4); a face change is
  likely (gaps 15, 16, 12, 10, 6 at 0.0801–0.0884; T1|E λ only 0.022). **Mechanism found by the reviewer:** J3's gap
  denominator is carried by T1[J2] at Δ = 3f exactly (0.3001 at 0.10, 0.2400 at 0.08), q nearly constant
  (0.01574 → 0.01587), w/Δ constant 0.0159, as J0's T2 at 4f; the fixed-q diagonal-term derivative of the three-gap
  group grows 1.056 → 1.661 (local k 2.03), matching 2q·3·κ′(Δ) to 1%. The aggregate 0.92 is a face-change artefact
  (q-response term 0.474 → 0.053), not a one-face exponent.
- **Amendments adopted (before the run).**
  1. "No mechanism exists for J3" is withdrawn. The T1[J2] (Δ = 3f) mechanism is registered as a **second, reviewer-
     derived prediction**: ρ₆ ∈ [1.55, 1.80], R₆ ≈ 1.29 ("steepens"). **My own registered prediction stays
     "continues"**; the two now disagree and the run decides between them.
  2. Secondary tests: per-gap λ of the T1[J2]|E1/2, E1/2|A2, A2|T2[J3] group (mechanism ≈ 0.90; k = 0.92 ≈ 0.63;
     nearest by log error); and the fixed-q diagonal-term derivative 2q·3·κ′(Δ_N) ≈ 2.95 ± 5% if the three spacers stay
     at the floor. Tools frozen: k2/kktJ.py c22ad6a3…1993, k2/dec.py ca3134a6…e311, e32 47f02d67…bd0.
  3. R₆ uses the raw L(0.08) = −0.136718 at c 0.1140096; L predictions on that basis: −0.1740 / −0.1791 / −0.1864.
  4. "Binding" as N110 amendment 2 (unrounded λ ≥ 0.01, active at 2e−4 and 1e−4; dropping it raises the projected
     gradient above 1e−6). A release of T1|E or new binding by T2[J3]|E, E|E5/2, G3/2|E1/2 or E1/2|T2 is reported as a
     face change with per-group λ; ρ₆ still scored.
  5. R₆ bands kept as registered (≤ 1.05 / [1.08, 1.19] / ≥ 1.25); the ≈ 0.01 asymmetry to the exact mapping noted.
  6. Reported: Σλ corrected to c₀ (if c moves), the c peak with its iteration, and the trust-region size there if stored.
- **Launched** after these amendments.

## N109 result (`n36_1+_G06_devcm109.json`): valid, KKT minimum on the same 8-gap face. Σλ(0.06) = **10.82**: **graded** between "power law refuted" (≤ 10.6) and "k ≈ 1.8–1.9" ([10.9, 11.4]). My prediction ("steepening") **failed**; per-group co-primary: **per-group power nearest**, but the J2 group is flat
- **Run:** −0.430567 → −0.599185 (iteration 284, trust region collapsed, path 0.81, last rejects empty); min = end
  (2.7e−7 moved over the last 40 iterations). Floor reached at iteration 7. max|c − c₀| **2.33e−4** at iteration 11
  (valid). No tracking failures. Not "bar met" (ΔL far above −0.1894).
- **KKT (unrounded labelled copy, GAP 0.06):** at 2e−4, 8 active, projected gradient 3.1e−7, all λ > 0: T1[J2]|E1/2,
  E1/2|A2, A2|T2[J3] **0.52929** each; T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 **1.78847** each; T1|E **2.07585**.
  Σλ **10.8176**; λ_c 2.555; σ_min 0.0466; rank 9. At 1e−4 the fit fails (6 active, projected gradient 0.75; pin
  buffer, as for N103). A **KKT minimum**.
- **Face (amendment 6):** the same 8 labels, all at 0.0600–0.0601 (< 0.0602), all λ > 1e−6; next gap E|T2[J1]
  0.1134 (J1's neighbour; projected ≥ 0.110). **Same face.**
- **H109 (Σλ):** 10.818 raw; at c₀ (∂Σλ/∂c ≈ −27, Δc −3.3e−5) 10.817; pin-buffer corrected (+0.3%) 10.85. All in the
  gap (10.6, 10.9): **graded**, not c/buffer-sensitive. Against the c-adjusted aggregate prediction 11.10: 2.5% low.
  Local aggregate exponent 0.08 → 0.06: ln(10.818/6.572)/ln(4/3) = **1.73** (registered aggregate 1.835).
- **Co-primary (per-group λ, amendment 5):** measured 0.5293 / 1.7885 / 2.0758 against per-group power
  0.673 / 1.811 / 2.292 (summed squared log error 0.068) and aggregate scaling 0.906 / 1.497 / 2.438 (0.347):
  **per-group power nearest**. Local exponents 0.08 → 0.06: J2 group **−0.03** (registered 0.80), J0 group **2.45**
  (2.50), T1|E **1.28** (1.62). The J0 group follows its power law to 1%; the J2 group stopped growing; T1|E slowed.
- **ΔL (secondary):** at N103's c (0.1119482): L = −0.599185 + 2.555·3.33e−5 = **−0.59910** (trapezoid −0.59911);
  ΔL = **−0.16853**, between a + b/f (−0.1647) and the aggregate power law (−0.1710); exp −0.1624, k = 2 −0.1753,
  pole −0.1832. Consistent with the Σλ grade.
- **Checks:** e49 (`n109_verify.json`, GAP 0.06, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 0, min_gap 0.0600000, fit dev −0.5991845, eig vs e38 c3 4.0e−9. Identity: J1 ω 0.0900 (0.013 from N103's
  0.1029); comparator J3 at 2.438: no swap.
- **Reading:** the J1 − face persists to gap 0.06. Its multiplier sum grows more slowly than any single power law
  fitted above 0.08 (local exponent 1.83 → 1.73), because the groups diverge: the J0-coupled group keeps k ≈ 2.5 while
  the J2 group goes flat and T1|E slows. **Post hoc (not scored):** this is qualitatively what the k = 2 mechanism
  analysis expected for J1 (T1|E's denominator Δ_N = f + 0.136 is not ∝ f, so its exponent falls as f falls; the
  aggregate "must drift"). The registered smooth-model test did not decide: graded.

## N113 (own idea): does J0's four-equal face survive to gap 0.05, and do its multipliers keep k ≈ 2?
- **Why.** J0's − face (T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 with four exactly equal λ; G3/2|G3/2 weakly active at
  λ ≈ 0) held from 0.15 to 0.07 (N110 refuted the projected face change). The mechanism (unmatched T2 at Δ = 4f, w ∝ Δ,
  q ≈ const) predicts four equal λ ∝ f^−2 with a slight q-drift steepening (local 2.04–2.05). N109 showed that J1's
  groups diverge below 0.08; J0 is the cluster where the mechanism is cleanest, so a departure here would be
  informative. The weakly active G3/2|G3/2 (0.0700915 at 0.07) is the most likely face breaker.
- **Run.** `N56_GAP=0.05 N36_OBJ=devc N36_DTARGET=-0.72 N36_START=n8_n36_0+_G07_devcm110_14.json
  N36_SUFFIX=_G05_devcm113 N36_MAXIT=400 e56 0 +` → `n36_0+_G05_devcm113.json`. c₀ = N110's end c (0.11223692).
- **Predictions (from N110: per-gap 1.99709, Σλ 7.98838, raw L −0.456280 at c₀; step 0.07 → 0.05, ratio 1.4):**
  per-gap λ: k = 2.04 → **3.966**; k = 2 → 3.914; k = 1.8 → 3.659; k = 2.2 → 4.188. L(0.05) at c₀: k = 2.04 −0.68155;
  k = 2 −0.67994 (L secondary; models separate by < 2e−3).
- **H113a (face):** "persists" if exactly the four labels bind (N110 amendment 2 definition: unrounded λ ≥ 0.01, active
  at 2e−4 and 1e−4, dropping raises the projected gradient above 1e−6) with λ equal to 1e−4 relative; "face change"
  if any other label binds (named: G3/2|G3/2, E5/2|G3/2, other) or one of the four releases. **My prediction:
  persists.**
- **H113b (primary, if the face persists):** mean per-gap λ: "k ≈ 2" if ∈ [3.75, 4.15] (k 1.87–2.17); "slowing" if
  ≤ 3.66 (k ≤ 1.80); "steepening" if ≥ 4.30 (k ≥ 2.28); graded between. **My prediction: k ≈ 2.** If the face
  changes, per-group λ is reported and H113b is not scored.
- **Rules (as N110).** Void if max|c − c₀| > 1e−3 (final). KKT-certified endpoint scored; non-KKT collapse
  uncertified; maxit still falling inconclusive; "bar met" (d ≤ −0.72 + 1e−6) one-sided. c-correction linear and
  trapezoid; c peak and iteration reported; floor-arrival iteration reported. e49 via the wrapper at GAP 0.05,
  CMIN 0.06, serialised, n42.json restored. J0 swap against N110's J0 ω (−2.7579). Mechanism diagnostics (dec.py
  q_T2, w/Δ, κ_T2) reported descriptively.
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79a…4131; e32 47f02d67…bd0;
  k2/dec.py ca3134a6…e311; start file (N110 endpoint) sha below.
  start 731e03385eb7e08a48dbf785956687a1eb759567c718195d9d5c4b9cae9c95b4
- **Review of N113 (one fresh reviewer): go with amendments.** Shas match (start c = c₀ 0.1122369217). Arithmetic
  reproduced (3.9673 / 3.9143 / 3.6596 / 4.1868; L −0.68155 / −0.67995). At 0.07 the four λ are equal to 4e−8 relative.
  Face: G3/2|G3/2 on the floor with λ ≈ 0 at all four floors; E5/2|G3/2 wanders (+0.0046 / +0.0120 / +0.0004 / +0.0116)
  and may reach 0.05; both are spinor|spinor gaps with structurally zero λ; every tensor-adjacent gap keeps ≥ +0.039.
  **H113a "persists" is near certain (low information).** c peak projected ≈ 3.5e−4 (2.7–8e−4; void risk ≈ 10%),
  end drift ≈ 4e−5 (balance model (d − T)·λ_c/1600 matched N109 and N110). Mechanism numbers (dec.py, f 0.15 / 0.10 /
  0.08 / 0.07): q_T2 −0.0883 / −0.1001 / −0.1063 / −0.1098; w/Δ 0.0910 / 0.1014 / 0.1072 / 0.1105; κ_T2 −1.616 /
  −2.467 / −3.098 / −3.548; local k drifting 2.055 → 2.043 → 2.035. Extrapolated per-gap λ(0.05): drifting-q mechanism
  3.968–3.981; λf² in ln f 3.950–3.968; quadratic log λ 3.945–3.949; a + b/f² 3.943; k = 2 3.914. Mechanism point
  **3.96 ± 0.02**.
- **Amendments adopted (before the run).**
  1. Misprints: k = 2.04 → 3.967; k = 2.2 → 4.187.
  2. H113a and H113b are declared **low-information** (every model lands ≈ 0.2 inside the "k ≈ 2" band).
  3. **Sharp co-primary H113c** (nearest of three, on the c-corrected mean per-gap λ): k = 2 exact **3.914**;
     a + b/f² **3.943**; constant k 2.04 / drifting-q mechanism **3.97**. Midpoints 3.929 and 3.956; a value within
     2e−3 of a midpoint is "graded". **My prediction: 3.97 (mechanism).**
  4. "Graded" (not "persists") if a gap outside the four has λ in (1e−6, 0.01) with gap at the floor in a way that
     changes the rank, or the four are unequal by more than 1e−4 relative. E5/2|G3/2 reaching the floor is reported
     (weakly active) with the rank.
  5. Projected c peak ≈ 3.5e−4 and end drift ≈ 4e−5 registered. **One rerun pre-declared on void** (DTARGET −0.70,
     suffix `_G05_devcm113r`); a void of the rerun is final.
  6. kktterms.py frozen at 899d3b5c…a1fe if used (its .npy output stays under runs/); λ_c at 0.05 reported (≈ 1.5
     expected).
- **Launched** after these amendments.

## N111 result (`n36_2+_G06_devcm111.json`): valid, KKT minimum on N104's 8-label face. Σλ(0.06) = **0.833**: **H111 met (no growth)**, as predicted; the cancellation **persists** (crossN/diagN −2.35), but the J2-group per-gap λ (0.0493) is 18% above the mechanism's 0.0419
- **Run:** −0.160390 → −0.176164 (iteration 116, trust region collapsed, path 1.18, last rejects "no decrease" ×1);
  min −0.1761644 at iteration 98 (1.1e−6 moved over the last 40). All gaps at the floor by iteration 29. max|c − c₀|
  1.14e−4 at iteration 7 (void impossible by construction). No tracking failures.
- **KKT (unrounded labelled copy, GAP 0.06):** at 2e−4, 8 active, projected gradient 1.8e−8: T1|E **0.06577**;
  T1[J2]|E1/2, E1/2|A2, A2|T2[J3] **0.049343** each; T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 **0.154927** each. Σλ
  **0.83351**; λ_c −1.032; σ_min 0.0191; rank 9. All 8 gaps ≤ 0.0601 (≤ floor + 1.5e−4), all λ ≥ 0.01: same face (next
  gap G3/2|G3/2 0.141, as projected 0.1398). The drop test was not run separately (all λ ≫ 1e−6 with pg 1.8e−8). The
  1e−4 band (descriptive only, amendment 1): 4 active, pg 0.034 (pin buffer, as in N104).
- **H111:** Σλ corrected to c₀ (∂Σλ/∂c ≈ 9.4; c₀ − c = −1.54e−5) = **0.8334**, ρ = 1.098: in [0.70, 0.92]: **met (no
  growth)**; not c-sensitive. Predictions: aggregate 0.822, per-group 0.831.
- **Co-primary (amendment 4):** J2-group per-gap **0.04934** (predicted 0.0419; break bar 0.055): below the bar; and
  crossN/diagN = −1.9333/0.8230 = **−2.35** (baseline −2.38; ≤ −1): **cancellation persists**. But the J2 group's local
  exponent is **+0.48** (0.04296 → 0.04934), not the registered −0.084; T1|E 0.0658 (predicted 0.0717), J0 group 0.1549
  (0.1584). Contrast with N109: in J1 the J2-coupled group went flat (−0.03); in J2 it grows slowly.
- **ΔL (report-only):** L at c₀ = −0.176164 + (−1.032)(c₀ − c) = −0.176148; ΔL = **−0.015758** against −0.01577
  (aggregate) / −0.01583 (per-group): 1.2e−5 from the aggregate prediction.
- **Checks:** e49 (`n111_verify.json`, GAP 0.06, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 1.6e−14, min_gap 0.0600017, fit dev −0.1761644, eig vs e38 c3 2.3e−9. Identity: J2 ω 1.4443 (0.0024
  from N104's 1.4419); nearest other, J3, at 1.6246 (0.18 away): no swap.
- **Reading:** J2's − level stays nearly flat to gap 0.06 (Σλ 0.76 → 0.83, local exponent 0.33) and its level change
  was predicted to 1.2e−5. The T2[J3] cancellation identified by the mechanism analysis holds at the same ratio. A
  pre-declared low-information test (stated by the review): it confirms, it does not discriminate.

## N114 (own idea; mechanism test): does J1's T1|E exponent keep falling? J1 − at gap 0.05
- **Why.** In N109 J1's three groups diverged. The mechanism analysis says T1|E's denominator is Δ_N = f + 0.136 (an
  unmatched T1 not ∝ f), so its local exponent should keep falling as f falls; the J0-coupled group should keep
  k ≈ 2.45 and the J2-coupled group stay flat. A constant-exponent extrapolation of N109 is the competitor.
- **Data (per-gap λ at 0.10 / 0.08 / 0.06):** J2 group 0.44662 / 0.53421 / 0.52929; J0 group 0.50562 / 0.88286 /
  1.78847; T1|E 1.00192 / 1.43818 / 2.07585. T1|E local k 1.62 (geometric midpoint 0.0894), 1.28 (0.0693).
- **Run.** `N56_GAP=0.05 N36_OBJ=devc N36_DTARGET=-0.80 N36_START=n8_n36_1+_G06_devcm109_14.json
  N36_SUFFIX=_G05_devcm114 N36_MAXIT=400 e56 1 +` → `n36_1+_G05_devcm114.json`. c₀ = N109's end c (0.11191494).
  Expected L ≈ −0.73 (start d − T ≈ 0.20, as N109's 0.19 with peak 2.3e−4).
- **Predictions for T1|E λ(0.05)** (step ratio 1.2): constant k 1.28 → **2.622**; k linear in f_mid (→ 1.035 at
  0.0548) → **2.507**; k linear in x = f/(f + 0.136) (→ 0.99) → **2.486**; k = 2 → 2.989.
- **H114 (primary, T1|E λ at 2e−4, c-corrected to c₀ if λ's c-slope can be estimated, else raw with the shift
  reported):** "declining exponent" if ∈ [2.44, 2.56] (k 0.88–1.15); "constant" if ∈ [2.58, 2.68] (k 1.20–1.39);
  "steeper" if ≥ 2.75 (k ≥ 1.54); "collapse" if ≤ 2.35 (k ≤ 0.68); graded between. **My prediction: declining.**
- **Secondary:** J0-group per-gap 2.795 (k 2.45) and J2-group per-gap 0.53 ± 0.03 (flat); Σλ ≈ 15.3; ΔL reported.
- **Rules (as N109).** Fixed face = N109's 8 labels (gap ≤ floor + 1.5e−4, λ ≥ 0.01 at 2e−4); any other binding gap
  or a release → "cross-face", per-group λ reported, H114 not scored. Void if max|c − c₀| > 1e−3 (one rerun with
  DTARGET −0.76 pre-declared; its void is final). KKT-certified endpoint scored; non-KKT collapse uncertified; maxit
  still falling inconclusive; "bar met" (L ≤ −0.80) one-sided. e49 via the wrapper at GAP 0.05, serialised,
  n42.json restored. J1 swap against N109's J1 ω (0.0900).
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79a…4131; e32 47f02d67…bd0; start e05c821dbe32a2fd563ede693b95a321b752cc05e8dc751a31e267b5e6c88b09.
- **Review of N114 (one fresh reviewer): go with amendments; the stated mechanism premise is wrong.** Shas match
  (start e05c821d…6c88b09). Arithmetic reproduced (2.622 / 2.507 / 2.486 / 2.989; unrounded 2.619 / 2.504 / 2.483; J0
  group 2.798; Σλ ≈ 15.26). **Δ_N is not f + 0.136:** with `dec.py`/`kktJ.py` (JJ 1, NEAR T1) at 0.10 / 0.08 / 0.06,
  Δ_N = T1|E + E|T2[J1] = 0.2623 / 0.2160 / 0.1735 (E|T2[J1] shrinks 0.1622 / 0.1359 / 0.1134), i.e. ≈ 2.2f + 0.04;
  q_N 0.0673 / 0.0674 / 0.0694; κ_N 3.79 / 4.61 / 5.75; |κ′| 14.6 / 21.5 / 33.3; |q|·|κ′| 0.983 / 1.451 / 2.313 vs λ
  1.002 / 1.438 / 2.076. Raising T1|E moves Δ_N by a lever 0.645 / 0.577 / 0.493; λ/|dκ_N/dg| 0.106 / 0.116 / 0.126;
  λ is half diag, half cross (1.03 / 1.08 at 0.06). The 0.08 → 0.06 exponent decomposes as κ′ 1.52 + lever −0.55 +
  ratio +0.30 = 1.28: the decline comes from the falling lever. The literal "f + 0.136" mechanism predicts λ(0.05)
  2.304 ("collapse"); the reviewer's quadratic extrapolation of Δ_N, lever and ratio gives 2.49–2.50 ("declining"), in
  ln f 2.39–2.73: the mechanism does not separate the bands a priori. Plain 3-point fits also land in "declining"
  (ln–ln quadratic 2.472; exponential in f 2.494), so a "declining" hit carries little news. c effect ≲ 0.002;
  pin buffer ≈ 0.005 per 1e−4; face risk low (E|T2[J1] projected ≈ 0.102); void risk < 10% (peak ≈ 3e−4).
- **Correction to the k = 2 analysis (recorded here and in FINDINGS):** its J1 statement "Δ_N = f + 0.136 (not ∝ f)"
  was a single-floor snapshot and is wrong; Δ_N ≈ 2.2f + 0.04 along the family. Its "k ≈ 1.7 for T1|E" was therefore
  not derived from a correct Δ_N; the N109 post-hoc remark citing it is withdrawn as support.
- **Amendments adopted (before the run).**
  1. "Why" corrected as above; the x = f/(f + 0.136) model is kept only as a trend fit; the literal mechanism's 2.30
     (collapse) is recorded.
  2. H114 renamed **"trend test (declining vs constant local exponent)"**; a "declining" hit is also the default of
     plain 3-point fits (2.47, 2.49). My prediction stays "declining" and is declared low-news.
  3. **Registered mechanism predictions (descriptive scoring, nearest/within):** Δ_N(0.05) ∈ **[0.150, 0.157]**,
     lever 0.44–0.45, λ/|dκ_N/dg| ≈ 0.132, E|T2[J1] ≈ 0.102. Reported with kktJ.py (JJ 1, NEAR T1, gap 0.05), plus
     q_N, κ_N and the diag/cross split. (A λ prediction built from all measured factors is an identity and is not
     scored.)
  4. Raw λ primary; c/buffer bound = 5·|Δc| + 44·(gap − 0.05); "c/buffer-sensitive" if either flips a band.
  5. Band asymmetry stated (declining spans Δk 0.27, constant 0.19); bands not changed.
- **Launched** after these amendments.

## N108r result (`n36_1+_G08_devcm108r.json`): valid. **N103 replicated** by an independent path (N77 → 0.08 directly): |ΔL| = 9e−5 at common c, same 8-gap face, groups within 1.2%
- **Run:** −0.172485 → −0.428861 (iteration 252, trust region collapsed, path 3.82); min at iteration 232 (2.9e−7
  moved over the last 40). max|c − c₀| **8.30e−4** at iteration 18 (valid; the registered estimate was 7.7e−4). No
  tracking failures.
- **KKT (unrounded labelled copy, GAP 0.08):** at 2e−4, 8 active, projected gradient 2.2e−7; T1[J2]|E1/2, E1/2|A2,
  A2|T2[J3] 0.527827 each; T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 0.882549 each; T1|E 1.425452; Σλ 6.5391; λ_c 1.694;
  σ_min 0.0468; rank 9. A **KKT minimum** on N103's 8 labels (all at 0.0800–0.0801; next E|T2[J1] 0.1364). At 1e−4 the
  fit fails (pin buffer, as N103).
- **Score:** L at the common c 0.1130428 = −0.428861 + 1.694·(0.1130428 − 0.1130059) = **−0.428799** against N103's
  −0.42871: |ΔL| = **8.9e−5 ≤ 5e−4**; groups 0.5278 / 0.8825 / 1.4255 against 0.534 / 0.883 / 1.438 (−1.2% / −0.05% /
  −0.9%, within 5%): **replicated**.
- **Checks:** e49 (`n108r_verify.json`, GAP 0.08, serialised; n42.json restored): checks_ok True, retract_move 2e−14,
  min_gap 0.0800000, fit dev −0.4288615, eig vs e38 c3 3.5e−8. J1 ω 0.1019 (N103 0.1029): no swap.
- **Reading:** the J1 − minimum at gap 0.08 does not depend on the path through gap 0.10; N103 and N109 (built on it)
  stand. A replication, not a prediction (the void N108's descriptive values were known).

## N115 (own idea; risky extrapolation): is J0's − level unbounded as the gap closes? J0 − at gap 0.04 (blind to N113)
- **Why.** On J0's fixed face the four equal multipliers grow as f^−2.04 (0.15 → 0.07), so L(f) ≈ L∞ − b/f with no
  floor: the axial value would be drivable arbitrarily far below 1/6 as the spectral gap closes. A large step (0.07 →
  0.04, T2 spacing 4f 0.28 → 0.16) tests whether the f^−2 law holds far outside the fitted range or saturates.
  Registered while N113 (0.05) is running and unseen.
- **Face margins (labelled e54 copy, J0 − endpoints at 0.15 / 0.10 / 0.08 / 0.07):** E1/2|A2 +0.0035 / +0.0334 /
  +0.0332 / +0.0392; T2[J1]|E5/2 +0.0159 / +0.0229 / +0.0533 / +0.0493; E5/2|G3/2 +0.0046 / +0.0120 / +0.0004 / +0.0116
  (spinor|spinor, structurally λ ≈ 0); G3/2|G3/2 on the floor with λ ≈ 0. Tensor-adjacent margins are not shrinking.
- **Run.** `N56_GAP=0.04 N36_OBJ=devc N36_DTARGET=-0.95 N36_START=n8_n36_0+_G07_devcm110_14.json
  N36_SUFFIX=_G04_devcm115 N36_MAXIT=400 e56 0 +` → `n36_0+_G04_devcm115.json`. c₀ = 0.11223692. Start d − T ≈ 0.49:
  c peak projected ≈ 6e−4 (void risk ≈ 20%); **one rerun pre-declared on void** (DTARGET −0.92, suffix
  `_G04_devcm115r`), its void final.
- **Predictions (from N110: per-gap 1.99709, Σλ 7.98838, raw L −0.456280 at c₀; ratio 1.75):** per-gap λ(0.04):
  k = 2 → 6.116; k = 2.02 → 6.185; k = 2.04 → 6.252. L(0.04): k = 2 −0.8756; k = 2.04 −0.8808.
- **H115a (face, low information, stated):** "persists" if exactly the four bind (N110 amendment 2 definition), equal to
  1e−4 relative; a tensor-adjacent label binding = "face change". **Prediction: persists.**
- **H115b (primary, mean per-gap λ at 2e−4, c-corrected if λ's c-slope is estimable, else raw with bound):**
  "f^−2 continues" if ∈ [5.80, 6.60] (k 1.90–2.10); "slowing / saturating" if ≤ 5.50 (k ≤ 1.81); "steeper" if ≥ 7.00
  (k ≥ 2.24); graded between. **Prediction: f^−2 continues, 6.20 ± 0.05 (slowly drifting local k ≈ 2.02).**
- **H115c (sharp, nearest of three):** k = 2 (6.116), k = 2.02 (6.185), k = 2.04 (6.252); midpoints 6.150 / 6.218.
- **Rules (as N113).** Void if max|c − c₀| > 1e−3. KKT-certified endpoint scored; non-KKT collapse uncertified; maxit
  still falling inconclusive; "bar met" (d ≤ −0.95 + 1e−6) → "beyond −0.95, one-sided" (H115b then "steeper or
  unbounded, uncertified"). e49 via the wrapper at GAP 0.04, CMIN 0.06, serialised, n42.json restored. J0 swap against
  N110's J0 ω (−2.7579). Mechanism diagnostics (dec.py: q_T2, w/Δ, κ_T2) reported.
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79a…4131; e32 47f02d67…bd0; dec.py
  ca3134a6…e311; start 731e0338…95b4.
- **Review of N115 (one fresh reviewer, blind to N113): go with amendments.** Shas match (start c = c₀). Arithmetic:
  6.1161 / 6.1849 / **6.2545** (registered 6.252 is a misprint; upper midpoint 6.220); L −0.87567 / −0.88084. Driver: no
  hard-coded floor ≥ 0.05 on the e56 → e48 → e32 path; thresholds absolute; preflight passes; finite-difference error at
  Δ = 0.16 ≈ 1e−6. c dip is a plateau: peak ≈ 2.1·(d − T at floor arrival)·λ_c/1600 (fits N106 and N110) → ≈ 5–6e−4
  (4–8e−4; void ≈ 15–20%); keep DTARGET −0.95 ("bar met" needs k ≳ 2.5). Face: tensor-adjacent margins at 0.04
  projected ≥ +0.034 (E1/2|A2) and ≥ +0.037 (T2[J1]|E5/2); T2 stays at exactly 4f; "persists" near certain. Mechanism
  (dec.py rerun): q_T2 → −0.125, w/Δ → 0.125, κ_T2 −6.24; λf²/|q| 0.1068 / 0.0964 / 0.0916 / 0.0891 → per-gap 6.07–6.28;
  direct fits 6.157–6.25. **Reviewer's point: 6.18 ± 0.05 (k = 2.02 bin; ≈ 25 / 50 / 25 %).** Errors: c-correction
  (Maxwell ∂λ_gap/∂c = ¼·∂λ_c/∂f ≈ −12) ≈ 1e−3; KKT 1e−5; pin buffer: one face gap 2e−4 high shifts λ by ≈ 0.016.
  Side note: the n8 history rows store `delta` (trust-region radius), so N110's "not stored" was wrong (correction).
- **Amendments adopted (before the run).**
  1. Misprints fixed: k = 2.04 → 6.254, midpoint 6.220. H115b band [5.80, 6.60] relabelled k 1.906–2.136.
  2. H115a and H115b declared low-information. A single point cannot test "unbounded": the claim is restricted to the
     local exponent over 0.07 → 0.04.
  3. H115c: "graded" within 2e−3 of a midpoint (6.150, 6.220). The middle bin means "smooth continuation" (a + b/f²,
     quadratic-log and drifting k all land there); those models reported descriptively.
  4. Scored only if the four face gaps are within 1e−6 of 0.04; otherwise λ rescaled by ((Σ face gaps)/0.16)² and the
     correction reported.
  5. λ c-corrected by the Maxwell relation (∂λ_gap/∂c ≈ ¼·∂λ_c/∂f, from λ_c at 0.07 and 0.04); raw vs corrected
     reported (expected to agree within 2e−3).
  6. c peak 4–8e−4 registered; DTARGET −0.95; the −0.92 rerun on void.
  7. After N113 is unblinded, local exponents over 0.07 → 0.05 → 0.04 reported descriptively without rescoring; a face
     difference between N113 and N115 flagged as path dependence.
- **Launched** after these amendments.

## N113 result (`n36_0+_G05_devcm113.json`): valid; the four-equal face **persists** (H113a); per-gap λ **3.952**: "k ≈ 2" (H113b); sharp H113c: **a + b/f² nearest** (3.943). My prediction (3.97, mechanism/constant k) **failed**
- **Run:** −0.456280 → −0.681197 (iteration 72, trust region collapsed, path 5.97, last rejects "no decrease" ×2);
  min −0.6811981 at iteration 42 (end within 8e−7). Floor reached at iteration 13 (trust radius 0.2, the cap, there).
  max|c − c₀| **6.71e−4** at iteration 12 (valid; projected ≈ 3.5e−4, range up to 8e−4). No tracking failures.
- **KKT (unrounded labelled copy, GAP 0.05):** 5 active at 2e−4 and 1e−4 (bands agree), projected gradient 4.4e−7;
  T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 at **3.952152** each (equal to 4e−8 relative); G3/2|G3/2 at 0.050003 with λ
  −1.0e−8 (weakly active as before, not in (1e−6, 0.01)); Σλ 15.8086; λ_c 1.6044 (expected ≈ 1.5); σ_min 0.0387; rank 6.
  A KKT minimum. Next gaps E5/2|G3/2 0.0758 (margin 0.026), E1/2|A2 0.0829, T2[J1]|E5/2 0.1056.
- **H113a:** exactly the four bind, equal: **persists** (low information, as declared).
- **H113b:** per-gap 3.95215 raw; Maxwell c-correction (∂λ_gap/∂c ≈ ¼·∂λ_c/∂f ≈ ¼·(1.158 − 1.604)/0.02 ≈ −5.6;
  |c₀ − c| 3.9e−5) shifts it by ≤ 2.2e−4 (either sign): 3.9519–3.9524. In [3.75, 4.15]: **"k ≈ 2"**. Local exponent
  0.07 → 0.05: ln(3.95215/1.99709)/ln 1.4 = **2.029**.
- **H113c (nearest of three):** k = 2 3.914 (0.038 away); **a + b/f² 3.943 (0.009)**; k 2.04 / mechanism 3.97
  (0.018). 3.6e−3 from the 3.956 midpoint (> 2e−3, not graded), robust to the c-correction: **a + b/f² nearest**. My
  registered 3.97 failed; the reviewer's mechanism point 3.96 ± 0.02 contains it.
- **L (secondary):** c-corrected −0.681197 + 1.604·3.89e−5 = **−0.68114** (trapezoid −0.68114); k = 2.04 −0.68155, k = 2
  −0.67995.
- **Mechanism (dec.py, descriptive):** q_T2 **−0.1184** (reviewer's projection −0.125 to −0.127: |q| grew less than
  projected), w/Δ 0.119 (projected 0.125), κ_T2 −4.983 (−4.98), T2 total −0.816, T1 0.133, c2 0. The slower |q| drift is
  why the exponent fell below the constant-k value.
- **Checks:** e49 (`n113_verify.json`, GAP 0.05, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 1.4e−11, min_gap 0.0500000, fit dev −0.6811973, eig vs e38 c3 1.8e−8. J0 ω −2.7563 (N110 −2.7579): no
  swap.
- **Reading:** J0's four-equal face holds to 0.05; the per-gap multiplier grows with a slowly falling local exponent
  (2.055 → 2.043 → 2.035 → 2.029), best matched by a + b/f² among the three registered forms. N115 (0.04, registered
  blind to this) is running.

## N116 (own idea; path test at small gap): is J0's gap-0.05 minimum path-independent? J0 − from ctl90 (gap 0.15) directly to 0.05
- **Why.** J0's deep − level at 0.05 (N113) was reached through a chain 0.15 → 0.10 → 0.08 → 0.07 → 0.05. At gap 0.20,
  J0's − descent was strongly path-dependent (N99 stopped at +0.006 on another face). J1 at 0.08 was path-independent
  (N108r). If J0's small-gap level depends on the chain, the "f^−2 growth" statements are branch-specific.
- **Run.** `N56_GAP=0.05 N36_OBJ=devc N36_DTARGET=-0.72 N36_START=n8_n36_0+_B_devcm_ctl90_14.json
  N36_SUFFIX=_G05_devcm116 N36_MAXIT=400 e56 0 +` → `n36_0+_G05_devcm116.json`. c₀ = ctl90's c (0.11272477), 4.9e−4
  above N113's c₀ (0.11223692). Start dev −0.16174 (d − T 0.56): c peak projected ≈ 6–9e−4 (void risk ≈ 30%); **one
  rerun pre-declared on void** (DTARGET −0.70, suffix `_G05_devcm116r`), its void final.
- **Comparison basis:** N113 endpoint L −0.6811973 at c 0.11219801, λ_c 1.6044, per-gap 3.952152. Common c = N113's
  c₀ 0.11223692 (N116's L corrected with its own λ_c; N113's −0.68114).
- **H116 (path-independent):** a KKT minimum with the same four binding labels (N110 amendment 2 definition), L at the
  common c within **1e−3** of −0.68114, and per-gap λ within **2%** of 3.952 (after the Maxwell c-correction, ≈ −5.6 per
  unit c): **replicated**. A KKT minimum on another face: **"second minimum" (path-dependent)**, with level and face
  reported. Same face but |ΔL| > 1e−3: "not replicated" (a c-correction or convergence issue, investigated).
- **Prediction (mine):** replicated (J0's four-gap face is the only face seen below 0.15 on this branch; N108r's
  precedent).
- **Rules (as N113).** Void if max|c − c₀| > 1e−3. Any KKT-certified endpoint scored; non-KKT collapse uncertified;
  maxit still falling inconclusive; "bar met" (d ≤ −0.72 + 1e−6) one-sided. e49 via the wrapper at GAP 0.05, CMIN
  0.06, serialised, n42.json restored. J0 swap against N113's J0 ω (−2.7563).
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79a…4131; e32 47f02d67…bd0; start
  (ctl90) da4b3859e5681cb41bfad306179e9351f3aea8067887e43abfeca77723f809a7; N113 endpoint
  46a5dba67d9c66370f68b2965560c0d83b3ab7f76a8c86614071ae16ecc2b740.
- **Review of N116 (one fresh reviewer, blind to N115): go with amendments; low information.** Shas match; Δc₀ 4.8785e−4;
  N113 L at the common c −0.681135. Feasible (largest jump yet, ratio 3; precedents N90, N108/N108r). Void: the
  2.1·(d − T) plateau model failed on N113 and N108r (peak/balance ratios ≈ 6); peaks are set by cap-radius steps at
  floor arrival: fit peak ≈ 6.3e−4 + 3.0e−4·(d − T at arrival)·λ_c (sd 0.9e−4) → **≈ 7.5e−4 (6.5–10e−4), void ≈ 15%**;
  lowering |T| barely helps (N108 → N108r). ctl90 shares only the N83 ancestor with N113's chain (N90 would be on it):
  keep ctl90. ctl90 already has the same five active labels and four equal multipliers: P(second minimum) ≈ 10%.
  E1/2|A2 is ≈ 0.10 above the new floor. λ_c ≈ 0.0581 + 0.0772/f → Maxwell coefficient −7.7 at 0.05 (−5.6 is the
  secant). Tolerances too loose against replication precision ≈ 1e−4.
- **Amendments adopted (before the run).**
  1. H116 declared a **low-information robustness check**, not a test across different basins.
  2. "Bar met" (d ≤ −0.72 + 1e−6) = "not replicated: deeper level, path-dependent, uncertified".
  3. Bars tightened: L **replicated ≤ 3e−4**, graded 3e−4–1e−3, not replicated > 1e−3; per-gap λ **replicated ≤ 0.5%**,
     graded to 2%. Raw ΔL also reported.
  4. Maxwell coefficient −7.7 (bracket −5.6); L corrected by the trapezoid ½(λ_c,116 + λ_c,113); both λ_c reported.
  5. Void projection replaced by the reviewer's (≈ 7.5e−4, void ≈ 15%).
  6. The pre-declared −0.70 rerun is **dropped** as ineffective (deterministic run, peak insensitive to T); the
     standard void rule (transient peak > 1e−3) stays and a void is final (descriptive only).
  7. Floor-arrival iteration, dev at arrival, trust radius there, and the margin trajectories of E1/2|A2 and
     T2[J1]|E5/2 reported.
- **Launched** after these amendments.

## N112 result (`n36_3+_G06_devcm112.json`): valid. ρ₆ = **1.720**, R₆ = **1.307**: **"steepens"** on both co-primaries. My prediction ("continues") **failed**; the reviewer's registered T1[J2] (Δ = 3f) mechanism prediction (ρ₆ ∈ [1.55, 1.80], R₆ ≈ 1.29) **met**
- **Run:** −0.136718 → −0.185508 (iteration 233, trust region collapsed, path 0.90, last rejects "no decrease" ×2);
  min at iteration 208 (8e−8 moved over the last 40). Floor reached at iteration 10. max|c − c₀| **4.44e−4** at
  iteration 7 (trust radius 0.128 there); valid. No tracking failures.
- **KKT (unrounded labelled copy, GAP 0.06):** at 2e−4, 5 active, projected gradient 6.0e−7: T1[J2]|E1/2, E1/2|A2,
  A2|T2[J3] **0.831158** each; E|T2[J1] **0.710203**; E|E5/2 at the floor with λ 8e−10 (weakly active). Σλ **3.20368**;
  λ_c −2.251; σ_min 0.0241; rank 6. A **KKT minimum**. At 1e−4: 4 active, projected gradient 0.024 (pin buffer: E|T2[J1]
  sits at floor + 1e−4).
- **Face (amendment 4):** **face change by release**: T1|E (λ 0.022 at 0.08) released to 0.0765; E1/2|T2 and
  G3/2|E1/2 sit at 0.0610 (inactive). ρ₆ still scored (registered); per group: J2 group 3 × 0.83116, E|T2[J1] 0.7102.
- **ρ₆:** 3.20368/1.8622 = **1.720**; Maxwell c-correction (∂Σλ/∂c = ∂λ_c/∂f ≈ (−1.678 + 2.251)/0.02 = 28.6; c₀ − c =
  −4.85e−5) −1.4e−3 → 1.720. ≥ 1.54: **steepens**.
- **R₆ (amendment 3, raw L(0.08) −0.136718):** L(0.06) at c₀ = −0.185508 + (−2.251)(−4.85e−5) = **−0.185399**
  (trapezoid −0.185413); R₆ = 0.048681/0.037244 = **1.307** (trapezoid 1.308). ≥ 1.25: **steepens**. No split.
- **Secondary (amendment 2):** J2-group per-gap 0.83116 vs mechanism ≈ 0.90 and k 0.92 ≈ 0.63 (log errors 0.080 /
  0.277): **mechanism nearest**; group local exponent 0.08 → 0.06 = **1.87**. Fixed-q diagonal-term check: Δ_N(T1[J2])
  = **0.18000 = 3f** exactly; q_N 0.01557; κ′ = −¼csc²(0.09) = −30.95; 2q·3·|κ′| = **2.891** against 2.95 ± 5% (−2.0%):
  **within**; kktJ's group diagN response +2.817.
- **Checks:** e49 (`n112_verify.json`, GAP 0.06, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 7e−12, min_gap 0.0600000, fit dev −0.1855079, eig vs e38 c3 2.1e−8. Identity: J3 ω 2.7678 (N107b
  2.7351, 0.033); J2 at 2.588 (0.18 away): no swap.
- **Reading:** J3's − multipliers steepen below 0.08 (aggregate local exponent 1.89), as predicted by the reviewer's
  mechanism (T1[J2] at exactly 3f: the same q·κ′(Δ) structure as J0's T2 at 4f); the earlier aggregate exponent 0.92
  was a face-change artefact. A clean prospective hit for the mechanism, a failure for my trend extrapolation. The
  mechanism now accounts for J0 (T2 at 4f) and J3 (T1[J2] at 3f); J1's T1|E (lever) and J2 (cancellation) are
  cluster-specific variants.

## N117 (own idea; mechanism follow-up): J3 − at gap 0.05. Is the factor λ/(q·|κ′(3f)|) invariant, and do the near-floor J0-group gaps bind?
- **Why.** N112 met the T1[J2] (Δ = 3f) mechanism prediction. With κ′(Δ) = ¼csc²(Δ/2), the J2-group factor
  F = λ/(q_N·|κ′(3f)|) is 2.345 / **1.751 / 1.725** at 0.10 / 0.08 / 0.06 (0.10 on another face). If the mechanism is
  structural, F stays ≈ 1.71–1.73 at 0.05 on the same face. At 0.06 two J0-group gaps (E1/2|T2 0.06097, G3/2|E1/2
  0.06103) and E|E5/2 (weakly active at the floor) sit at the edge: a face change at 0.05 is a real possibility, and the
  factor may shift if it happens.
- **Run.** `N56_GAP=0.05 N36_OBJ=devc N36_DTARGET=-0.26 N36_START=n8_n36_3+_G06_devcm112_14.json
  N36_SUFFIX=_G05_devcm117 N36_MAXIT=400 e56 3 +` → `n36_3+_G05_devcm117.json`. c₀ = N112's end c (0.11405808).
  Expected L ≈ −0.224.
- **H117a (face):** "J0-group gap binds" if E1/2|T2 or G3/2|E1/2 binds (N110 amendment 2 definition, at 2e−4; 1e−4
  reported, pin-buffer caveat); "J2 face holds" if the binding set is N112's (J2 group + E|T2[J1], E|E5/2 weakly
  active or binding) only. **My prediction: a J0-group gap binds.**
- **H117b (mechanism invariant, primary):** F(0.05) = λ_J2-group/(q_N·|κ′(Δ_N)|), with q_N and Δ_N measured by
  `k2/dec.py` (row T1[J2]) at the endpoint: "invariant" if F ∈ [1.68, 1.76] and Δ_N = 3f to 1e−4; "drifts" otherwise
  (value reported). **Prediction: invariant (F ≈ 1.71).**
- **H117c (level of the J2-group λ, declared low-discrimination):** mechanism with q 0.0154–0.0156: λ ≈ 1.17–1.19;
  constant k 1.87 trend: 1.169. Reported, not scored.
- **Rules (as N112).** Void if max|c − c₀| > 1e−3 (final; descriptive only). KKT-certified endpoint scored at 2e−4;
  non-KKT collapse uncertified; maxit still falling inconclusive; "bar met" (d ≤ −0.26 + 1e−6) one-sided. ρ, R and
  Σλ reported (Maxwell c-correction). e49 via the wrapper at GAP 0.05, serialised, n42.json restored. J3 swap against
  N112's J3 ω (2.7678).
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79a…4131; e32 47f02d67…bd0; dec.py
  ca3134a6…e311; kktJ.py c22ad6a3…1993; start ed75618001c28838ca3f41030a912163da747676f3e9135ab6cb725d42acf951.

## Adversarial review of the mechanism claim (after N112; fresh reviewer, blind to N114–N116): **partly supported**
- **Prospective:** yes (review commit 19:35:49; N112 log from 19:35:51; numbers from N94b/N107b only). It beat my trend
  extrapolation (group per-gap 0.596 vs measured 0.831) but **not a naive "k = 2 like J0" model** (k = 2 on every λ
  from 0.08: ρ₆ 1.757; the prereg's k = 2 line 1.78); the mechanism band [1.55, 1.80] nearly equals the registered
  "steepens" band. The aggregate hit relied on **compensating errors**: the group came in 7.6% below the mechanism's
  0.90 (local k 1.87 vs ≈ 2.03), and the unmodelled E|T2[J1] grew 0.386 → 0.710 (k 2.12); with the group at 0.90 ρ₆
  would be 1.83 (outside); with E|T2[J1] flat 1.546 (below). The T1|E release mattered ≈ −1.2% only.
- **Tautology:** Δ_N = n·f is forced by the binding face (Δ = sum of the binding spacer gaps; dec.py dw −0.600 /
  −0.400 / −0.320 / −0.280 / −0.200 for J0, 0.180 for J3); the "2q·3·|κ′| = 2.89 vs 2.95" check tests q only (−1.9%).
  Non-trivial content: which cluster carries the denominator (spinor/A1 decoupling), w ∝ Δ (slow q → exponent 2 not 3),
  and face persistence.
- **Factor F = λ/(q·|κ′(Δ)|)** (κ = ½cot(Δ/2) confirmed): J0 1.66 / 1.52 / 1.45 / 1.42 / 1.33 (0.15 → 0.05; q rises 34%,
  F falls 20%; with q held at its 0.10 value: 1.46 / 1.52 / 1.54 / 1.55 / 1.57); J3 2.35 (other face) / 1.75 / 1.72.
  Amplitudes are fitted, cluster-specific, not derived.
- **Hits vs misses:** hits N112 (prospective, vs trend), N110 (consistency), N111 (low information). Misses N113 (3.97
  lost to a + b/f²; q projection −0.125 vs −0.118), N111 group (18% off; exponent +0.48 vs −0.084), J1 Δ_N premise (N114
  correction), N109 steepening. Direction and rough exponent right; amplitudes and q drift off by 5–20%.
- **Corrected wording adopted (FINDINGS):** see the F98 entry "Mechanism (adversarially reviewed)". Weakest point: no a
  priori amplitude or q-drift prediction; where made quantitative it missed by 5–20%.
- **Bearing on N117 (registered, review pending):** H117b's J3 factor is a two-point empirical invariant, not a
  derived one; J0's analogous factor drifts 20% over a similar range. Noted before launch.
- **Review of N117 (one fresh reviewer, blind to N114–N116): go with amendments; low-to-moderate information.** Shas
  match (tools under `experiments/k2/`). dec.py uses κ = ½cot(Δ/2); F reproduced 2.3454 / 1.7510 / 1.7249 (0.10 on
  another face). Since the diagonal term is exactly −2κq, F/2 is the share of the group multiplier carried by the
  fixed-q κ′ term (0.875 / 0.862). Face: E1/2|T2 and G3/2|E1/2 projected ≈ f + 2e−4 at 0.05 (G3/2→T2 span − 2f: 0 /
  0.0051 / 0.0020); whenever at the floor their λ was ≈ 0; P(bind λ ≥ 0.01) ≈ 15–20%, touch ≈ 35%, clear ≈ 45%: my
  "binds" is the less likely outcome. F calibration: the group's q-response term flipped sign (+0.053 → −0.074), crossN
  stays ≈ −0.16 while κ′ grows: nuisance ±0.05–0.09 in F, wider than the band; "invariant" is not separable from a
  k ≈ 2 law (¼csc² ≈ 1/Δ² + 1/12). Void ≈ 4e−4 (P ≈ 5%; the J0/J1 cap fit over-predicts J3). **Reviewer's prediction:
  per-gap 1.21 ± 0.03, F 1.74 ± 0.05** (fixed-q term 4.16, crossN −0.16, restT2 −0.22, q-response −0.1 ± 0.1);
  P(F ∈ [1.68, 1.76]) ≈ 55%.
- **Amendments adopted (before the run).**
  1. H117b scored only if the J2 group stays intact (three binding, λ equal to 1e−3 relative, no new binding gap
     adjacent to J3); otherwise F̄ = Σ_group λ/(3q|κ′|) reported as "cross-face", unscored.
  2. Band widened: **"invariant" F̄ ∈ [1.64, 1.84]** (G = F/2 ∈ [0.82, 0.92]); "drifts" outside; the narrow
     [1.68, 1.76] reported as secondary. Declared not separable from a k ≈ 2 law.
  3. kktJ group decomposition reported (fixed-q, q-response, crossN, restT2); reviewer's predictions crossN −0.16 ± 0.03,
     restT2 −0.22 ± 0.05 registered.
  4. Δ_N = 3f within 3e−4 (pin buffer); Δ_N − 3f reported.
  5. H117a three-way: **binds** (λ ≥ 0.01) / **touches** (at the floor, λ < 0.01) / **clear**; plus "other face
     change" (T1|E, A1|G3/2 or T2[J3]|E binding). G3/2→T2 span − 2f reported. Declared low-information. My registered
     "binds" stands; the reviewer's is "touches or clear".
  6. Void estimate ≈ 4e−4 (P ≈ 5%).
  7. H117c unscored (mechanism 1.18–1.22 vs trend 1.169).
  8. Invocations: `JJ=3 experiments/k2/dec.py`-style percluster on the endpoint; `JJ=3 NEAR='T1[J2]' experiments/k2/kktJ.py
     <file> 0.05`.
- **Launched** after these amendments.

## N115 result (`n36_0+_G04_devcm115.json`): valid but **uncertified by a hair** (projected gradient 1.03e−6 > 1e−6). Not scored. Descriptively: same four-equal face, per-gap λ **6.207**, in the k = 2.02 bin (my prediction 6.20 ± 0.05)
- **Run:** −0.456280 → −0.879433 (iteration 84, trust region collapsed, path 6.33, last rejects "no decrease" ×3); the
  dev path reached −0.879809 at iteration 39 (the objective trades dev against the c pin). Floor reached at iteration 11
  (dev −0.7083 there). max|c − c₀| **8.50e−4** at iteration 13 (trust radius 0.2, the cap): valid, above the reviewer's
  central 5–6e−4 and inside the 4–8e−4… range edge. No tracking failures.
- **KKT (unrounded labelled copy, GAP 0.04):** 5 active at 2e−4 and 1e−4 (agree); T1[J0]|A1, A1|G3/2, G3/2|E1/2,
  E1/2|T2 **6.206821** each (equal to 6e−8 relative); G3/2|G3/2 at 0.0400537, λ 5e−9; Σλ 24.8273; λ_c 2.000; σ_min 0.0388;
  rank 6. **Projected gradient 1.028e−6: 3% above the 1e−6 certificate bar → "non-KKT collapse, uncertified"** under
  the registered outcome order; H115a–c not scored. (Every other run in this series certified at 1e−7–6e−7; this one
  is marginal, and the active set, signs and equalities are those of a minimum.)
- **Descriptive (not scored):** face as registered "persists" (tensor-adjacent margins: E1/2|A2 +0.033, T2[J1]|E5/2
  +0.055). Per-gap 6.20682 raw; Maxwell c-correction (¼·∂λ_c/∂f ≈ ¼·(1.604 − 2.000)/0.01 ≈ −9.9; |c₀ − c| 8.8e−5) ≤ 9e−4:
  6.206–6.208. H115c bins: k = 2 6.116 (0.091), **k = 2.02 6.185 (0.022)**, k = 2.04 6.254 (0.047); 0.013 from the 6.220
  midpoint. Would read **"k = 2.02 / smooth continuation"**, matching my 6.20 ± 0.05 and the reviewer's 6.18 ± 0.05,
  had it certified. Local exponents (amendment 7, N113 now unblinded): 0.07 → 0.05 **2.029**, 0.05 → 0.04 **2.023**,
  0.07 → 0.04 2.026: slowly falling. No face difference between N113 and N115 (no path dependence seen).
- **L:** c-corrected −0.879433 + 2.000·8.82e−5 = **−0.87926** (trapezoid with N110's λ_c −0.87929); k = 2 −0.87567,
  k = 2.04 −0.88084.
- **Mechanism (dec.py):** Δ_T2 −0.1600 (= 4f), q_T2 **−0.12376** (reviewer projected −0.125), w/Δ 0.124 (0.125),
  κ_T2 −6.237 (−6.24). T2 total −1.015; T1 0.133; c2 0.
- **Checks:** e49 (`n115_verify.json`, GAP 0.04, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 3.7e−11, min_gap 0.0400000, fit dev −0.8794330, eig vs e38 c3 9.6e−9. J0 ω −2.7563: no swap.
- **Reading:** J0's four-equal face continues to gap 0.04 with per-gap λ ∝ f^−2.02 (L −0.879 at c₀, down from the
  1/6-locked value by 0.88). Formally uncertified (marginal projected gradient); no rerun was pre-declared for this
  case, so none is made and the result stays descriptive.

## N118 (own idea; asymmetry): does J0's + level stay pinned while its − level falls? J0 + at gap 0.04
- **Why.** Between gaps 0.08 and 0.04 J0's − level fell by ≈ 0.42 (N106 → N115, descriptive). J0's + maximum at 0.08
  (N105, U 0.087919) is limited by one gap, T1|E, with an almost constant multiplier (−0.0343 → −0.0334 from 0.10 to
  0.08). If that persists, the + side moves only ≈ 0.0013 over the same range: the floor dependence is one-sided.
- **Run.** `N56_GAP=0.04 N36_OBJ=devc N36_START=n8_n36_0+_G08_devc105_14.json N36_SUFFIX=_G04_devc118 N36_MAXIT=300
  e56 0 +` → `n36_0+_G04_devc118.json` (DTARGET default +1/6, as N105). c₀ = N105's end c.
- **Predictions:** linear-λ continuation (λ_T1E −0.0316 at 0.04): U(0.04) = 0.087919 + 0.04·0.0325 = **0.08922**;
  constant λ: 0.08926; first order from N105: same.
- **H118 (primary):** "one-gap + limit persists" if a KKT maximum with T1|E the only binding gap, |λ_T1E| ∈
  [0.025, 0.040], and c-corrected U ∈ [0.0890, 0.0895]. "Release (interior maximum)" if T1|E unbinds (λ → 0 or gap
  > floor + 1e−5) with a KKT interior maximum; "other face" if another gap binds. **Prediction: persists (U 0.0892).**
  Declared low-information on the level; the contrast with the − side is the point.
- **Rules (as N105).** Void if max|c − c₀| > 1e−3. KKT certificate (projected gradient < 1e−6, λ ≤ 0 for a maximum);
  non-KKT collapse uncertified; maxit still rising inconclusive. c-correction U + λ_c(c₀ − c). e49 via the wrapper at
  GAP 0.04, serialised, n42.json restored. J0 swap against N105's J0 ω.
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79a…4131; e32 47f02d67…bd0; start f311f1fd95185ca8ca14e12cb0cd7dafe52ae33f0396f091efc4c75b39f21790.
- **Review of N118 (one fresh reviewer): go with amendments; prior on "persists" ≳ 95%.** Shas match; `devc` with the
  default DTARGET 1/6 maximizes (residual [d − 1/6, 40(c − C0)]); "bar met" is impossible (needs +0.078), e48's own
  class labels are not H118. C0 = N105's end c 0.11302161; expected c offset ≈ 9e−6 (N105 9.3e−6); void risk very low.
  N105 endpoint face: only T1|E active (λ −0.03342, pg 1.6e−8, λ_c −0.1826); next gaps 0.10011, 0.10019, 0.1105, 0.1368;
  none projects near 0.04. Release implausible (|λ| → 0 only near f ≈ −0.7); T1|E (cluster 16) is not adjacent to
  T1[J0] (cluster 10), so it lacks the w²/Δ coupling behind the − side's f^−2.
- **Amendments adopted (before the run).**
  1. **Release test:** λ_T1E ≥ −1e−6 at 2e−4 with projected gradient < 1e−6 at 1e−4, or gap > floor + 2e−4 (active
     gaps sit at floor + 1e−4 by the e32 buffer).
  2. **Correction:** the − side fell by **0.493** from 0.08 to 0.04 (N106 → N115), not 0.42 (that was 0.07 → 0.04);
     N115 is uncertified, so the contrast rests on a descriptive value. Expected ratio ≈ 0.0013 : 0.49.
  3. **Co-primary λ_T1E(0.04)** (raw, at 2e−4), bins: ≤ 0.0312 (steeper decay; slope 0.068 → 0.0307, U 0.08920) /
     **0.0312–0.0330** (linear 0.0316, U 0.08922; quadratic 0.0325, weak) / ≥ 0.0330 (constant 0.0334, U 0.08926).
     U models spread 6e−5 vs noise ≈ 5e−6. **My prediction: middle bin (0.0316).**
  4. Outcomes in order (as N105 amendment 2): void → non-KKT/marginal → release (interior) → other face → persists
     (in band) / **persists, off-band** (T1|E only binding but U or λ outside the H118 bands).
  5. **Marginal certificate** (projected gradient 1e−6–1e−5): descriptive, no rerun.
  6. Reference: N105's raw 0.0879210 at the new C0; prediction 0.08922.
  7. Claim narrowed: "J0's + maximum is limited by a gap not adjacent to J0", not a general one-sided law.
  8. J0 swap reference: N105's J0 ω −2.30408 (nearest other 0.603).
- **Launched** after these amendments.

## N114 result (`n36_1+_G05_devcm114.json`): valid, KKT minimum on N109's 8-gap face. T1|E λ = **2.539**: **"declining"** (as predicted; declared low-news). All registered mechanism quantities (Δ_N, lever, ratio, E|T2[J1]) **within**; the J2-coupled group **fell** (0.529 → 0.420), outside its flat band
- **Run:** −0.599185 → −0.725981 (iteration 298, trust region collapsed, path 0.58); min at iteration 292 (8e−7 over
  the last 40). Floor at iteration 7. max|c − c₀| **4.27e−4** at iteration 7 (valid). No tracking failures.
- **KKT (unrounded labelled copy, GAP 0.05):** at 2e−4, 8 active, projected gradient 2.4e−7: J2 group 3 × **0.420319**;
  J0 group 4 × **2.777474**; T1|E **2.538677**. Σλ 14.9095; λ_c 3.1415; σ_min 0.0466; rank 9. A KKT minimum. At 1e−4
  the fit fails (pin buffer, as N103/N109). Face: the same 8 labels at 0.0500–0.0501; next E|T2[J1] **0.1033**
  (registered ≈ 0.102), G3/2|G3/2 0.148.
- **H114 (trend test):** T1|E 2.53868 raw; c/buffer bound 5·|Δc| (|c₀ − c| 1.45e−4) + 44·1e−4 ≤ 0.005 → 2.534–2.544:
  in [2.44, 2.56], **"declining"**, not c/buffer-sensitive. Local exponent 0.06 → 0.05 **1.10** (1.62 → 1.28 → 1.10).
  My prediction met; it was declared low-news (plain 3-point fits also land here: 2.47–2.49).
- **Mechanism checks (amendment 3, `kktJ.py` JJ 1 NEAR T1 and dec.py):** Δ_N = **0.15344** (registered [0.150, 0.157]:
  **within**); |dκ_N/dg| for the T1|E group 18.94 and κ′(Δ_N) = −42.58 → lever **0.445** (registered 0.44–0.45:
  **within**); λ/|dκ_N/dg| **0.134** (registered ≈ 0.132: within 2%); q_N 0.0718 (0.0694 at 0.06); κ_N 6.504; diag/cross
  split of the T1|E group 1.246 / 1.332 (as at 0.06: half and half).
- **Secondary:** J0 group 2.7775 (predicted 2.795, −0.6%; local exponent **2.41**); J2 group **0.4203** against
  0.53 ± 0.03: **outside** (local exponent **−1.26**: the J2-coupled multipliers now fall); Σλ 14.91 (≈ 15.3 predicted).
- **ΔL:** L at c₀ = −0.725981 + 3.1415·1.45e−4 = **−0.72552** (trapezoid −0.72557); ΔL from N109 −0.1263.
- **Checks:** e49 (`n114_verify.json`, GAP 0.05, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 5e−14, min_gap 0.0500000, fit dev −0.7259814, eig vs e38 c3 9.6e−9. J1 ω 0.0867 (N109 0.0900): no swap.
- **Reading:** J1's face persists to 0.05. The T1|E multiplier's exponent keeps falling, and the reviewer's lever
  decomposition (Δ_N ≈ 2.2f + 0.04, lever 0.445, ratio 0.134) predicted all its components to ≤ 2%: a quantitative
  prospective hit for the corrected (lever) mechanism, made by the reviewer, not by me. The J2-coupled group, flat
  from 0.08 to 0.06, now falls: unpredicted.

## N119 (own idea; from N114's unpredicted fall): does J1's J2-coupled group keep falling toward release? J1 − at gap 0.04
- **Why.** J1's J2-coupled group (T1[J2]|E1/2, E1/2|A2, A2|T2[J3]) went 0.44662 / 0.53421 / 0.52929 / **0.42032** at
  0.10 / 0.08 / 0.06 / 0.05: up, flat, then a sharp fall, while the J0 group (k ≈ 2.4) and T1|E grow. If the fall
  accelerates the group heads for release (λ → 0, a face change) not far below 0.04; if it was a one-step dip it slows.
- **Run.** `N56_GAP=0.04 N36_OBJ=devc N36_DTARGET=-0.98 N36_START=n8_n36_1+_G05_devcm114_14.json
  N36_SUFFIX=_G04_devcm119 N36_MAXIT=400 e56 1 +` → `n36_1+_G04_devcm119.json`. c₀ = N114's end c (0.11176961).
  Expected L ≈ −0.915 (start d − T ≈ 0.25).
- **Models for the J2-group per-gap λ at 0.04:** linear (0.06, 0.05) 0.311 (release at 0.011); quadratic through
  0.08 / 0.06 / 0.05 **0.240** (release at 0.030); quadratic least squares on four points 0.319 (release 0.021); cubic
  0.202.
- **H119 (primary, mean J2-group λ at 2e−4, raw):** "slows / rebounds" if ≥ 0.36; "linear" if ∈ [0.28, 0.34];
  **"accelerating"** if ∈ [0.17, 0.26]; "near release" if < 0.12; graded between; **"released"** (face change) if any
  of the three has λ < 0.01 or gap > floor + 2e−4. **My prediction: accelerating (≈ 0.24).**
- **Secondary:** T1|E (exponent trend 1.62 / 1.28 / 1.10 → ≈ 0.95: 3.14); J0 group (k 2.4: 4.75); Σλ; the kktJ group
  decomposition of the J2 group (JJ 1, NEAR T1: diagN, crossN, restT2; at 0.05 crossN +1.198 dominates) and of T1|E
  (Δ_N, lever, λ/|dκ/dg|); E|T2[J1] (≈ 0.093 projected).
- **Rules (as N114).** Face: N109's 8 labels; gap ≤ floor + 1.5e−4 and λ ≥ 0.01 at 2e−4 = binding; another binding gap
  → "cross-face" (H119 still reported). Void if max|c − c₀| > 1e−3 (final). KKT certificate pg < 1e−6 (marginal
  1e−6–1e−5: descriptive, no rerun); non-KKT collapse uncertified; maxit still falling inconclusive; "bar met"
  (d ≤ −0.98) one-sided. e49 via the wrapper at GAP 0.04, serialised, n42.json restored. J1 swap against N114's J1 ω
  (0.0867).
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79a…4131; e32 47f02d67…bd0; kktJ.py
  c22ad6a3…1993; dec.py ca3134a6…e311; start 129235d09d47c1236b81c1bd5ea00709d029a0cc882789a6e67d287aaec8b68d.
- **Review of N119 (one fresh reviewer, blind to N116–N118): go with amendments.** Shas match (start 129235d0…b68d);
  models reproduced (0.3114 / 0.2403 / 0.3193 / 0.2020; cubic release 0.0338; ln f fits 0.175 quadratic, 0.287 linear).
  **Why the J2 group fell** (kktJ JJ 1 NEAR T1, per 3 gaps at 0.10 / 0.08 / 0.06 / 0.05): group 1.340 / 1.603 / 1.588 /
  1.261; the fall is diagN −0.290 plus crossN −0.037. diagN ≈ −q·dκ − κ·dq; −κ·dq stays positive (0.12 → 0.32), −q·dκ
  flips (+0.38 / +0.33 / +0.10 / −0.21) because the J2 group's lever on Δ_N changes sign (+0.130 / +0.077 / +0.014 /
  −0.023 per gap; zero near f ≈ 0.056), amplified by κ′ (−14.6 → −42.6). A 2π-sum effect: all 8 gaps move Δ_N by ≈ 2
  while 4·(J0 lever) + (T1|E lever) grows 1.66 → 2.23, so the J2 group gets the negative remainder. Not a cross term
  with the J0 group (+0.13 → +0.28). **Gauge caveat:** the split uses the pinv (minimum-norm) direction; only total λ is
  invariant; lever and diag/cross are descriptive. **Reviewer's mechanism prediction at 0.04:** lever −0.060 to −0.064,
  Δ_N 0.133–0.134, κ′ ≈ −56, diagN −0.41 to −0.49, crossN ≈ 0.96 → per-gap λ **0.18 ± 0.05** (0.14–0.24); P(near release
  < 0.12) ≈ 15%, released ≈ 5–10% (zero crossing projected 0.030–0.034). Face risk low (E|T2[J1] → 0.093). Void risk
  ≈ 20–30% (peaks ran 1.16–1.34× the balance model; N116 fit 8.7e−4). The 1e−4 KKT failure is a strict-`<` threshold
  artefact at gaps sitting at exactly +1.000e−4 (λ bias ≤ 0.003). Error budget ≈ ±0.01 (c, buffer, path).
- **Amendments adopted (before the run).**
  1. **Reviewer's mechanism prediction registered** (gauge disclosed): λ 0.18 (0.14–0.24), lever ∈ [−0.075, −0.05],
     Δ_N ∈ [0.131, 0.136], diagN < 0, crossN ≈ 0.96, E|T2[J1] ≈ 0.093. **Co-primary, nearest wins** among: linear
     0.311, quadratic-3pt 0.240 (mine), quadratic-4pt 0.319, cubic 0.202, mechanism 0.18 (on log error).
  2. "Edge-sensitive" label if within 0.01 of a bin edge.
  3. One threshold: binding / released at gap ≤ / > floor + 2e−4 (face rule changed from 1.5e−4); KKT also run at
     1.5e−4 (should agree to 1e−3); per-gap offsets reported.
  4. **One rerun pre-declared on void** with DTARGET −0.93 (d − T ≈ 0.20, as N114), its void final. −0.98 kept as the
     one-sided "bar met".
  5. Cubic release point 0.034 and ln f fits (0.175 / 0.287) stated.
  6. If the group releases: T1|E, J0 group, L and the first released gap reported (the three λ are equal to 1e−6).
- **Launched** after these amendments.

## N116 result (`n36_0+_G05_devcm116.json`): valid but **uncertified**: the endpoint holds a fifth active gap, T2[J3]|E, with a **wrong-sign multiplier** (λ −0.313). Descriptively the J0 four-group multipliers match N113 (−0.3%) but the level is **0.0096 higher**
- **Run:** −0.161735 → −0.670842 (iteration 103, trust region collapsed, last rejects "no decrease" ×1, path 5.98);
  min = end. Floor reached at iteration 14 (dev −0.5212, trust radius 0.2). max|c − c₀| **6.55e−4** at iteration 28
  (reviewer's projection ≈ 7.5e−4): valid. No tracking failures.
- **KKT (unrounded labelled copy, GAP 0.05):** at 2e−4, 5 active, projected gradient 2.9e−8: T1[J0]|A1, A1|G3/2,
  G3/2|E1/2, E1/2|T2 **3.938594** each; **T2[J3]|E at 0.0500, λ −0.31315**; λ_c 1.592; σ_min 0.0337; rank 6. A negative
  multiplier at a minimum fails the certificate (dev decreases if T2[J3]|E is raised). At 1e−4 (E1/2|T2 at 0.0501
  drops out) the fit fails (pg 0.47; λ T2[J3]|E +5.01, the four ≈ 0): the active set is ill-identified.
  G3/2|G3/2 is **not** on the floor here (0.0967; it sat on the floor with λ ≈ 0 along N113's chain); T2[J1]|E5/2
  0.0796.
- **Outcome (registered order):** non-KKT collapse → **uncertified**; H116 not scored.
- **Descriptive comparison at the common c 0.11223692:** L = −0.670842 + ½(1.592 + 1.604)·(0.11223692 − 0.11267586)
  = **−0.67154** against N113's −0.68114: **ΔL = +0.0096** (shallower). Per-gap λ 3.93859 vs 3.95215 (Maxwell
  correction ≈ −7.7·(−4.39e−4) = +3.4e−3 → 3.942; −0.26%).
- **Checks:** e49 (`n116_verify.json`, GAP 0.05, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 1.6e−13, min_gap 0.0500000, fit dev −0.6708417, eig vs e38 c3 8.3e−9. J0 ω −2.7205 (N113 −2.7563, 0.036
  away); nearest other 0.836: no swap.
- **Reading (descriptive):** the direct 0.15 → 0.05 path ends on a non-KKT point with T2[J3]|E stuck at the floor
  (wrong-sign multiplier) and a level 0.0096 above N113's. The e32 trial step re-forms its active set each iteration
  (it pins only gaps the linear step would push below floor + 1e−4), so a pure "cannot release" artefact is not
  obvious; a nonsmooth point (a label crossing at T2[J3]|E) is possible. Whether this is a stall or a separate
  point is not decided: N120 tests it.

## N120 (own idea; follow-up to N116's stall): restart from N116's endpoint, same floor
- **Run.** `N56_GAP=0.05 N36_OBJ=devc N36_DTARGET=-0.72 N36_START=n8_n36_0+_G05_devcm116_14.json
  N36_SUFFIX=_G05_devcm120 N36_MAXIT=400 e56 0 +` → `n36_0+_G05_devcm120.json`. A restart resets the trust radius
  (1e−3) and the c pin to N116's end c (0.11267586).
- **H120:** "**stall escaped**" if the run moves T2[J3]|E off the floor (gap > floor + 2e−4) and ends at a certified
  KKT minimum on N113's four-gap face with L at the common c within **3e−4** of N113's −0.68114; "**stuck**" if it ends
  where N116 did (ΔL < 1e−4 from −0.670842 raw, same wrong-sign multiplier); "**other**" otherwise (reported). **My
  prediction: stall escaped** (the four-group multipliers already match N113, so N116 looks like a stall).
- **Rules (as N116).** Void if max|c − c₀| > 1e−3 (c₀ 0.11267586; final). KKT certificate pg < 1e−6 with correct signs.
  e49 at GAP 0.05. Frozen: e48 b38ab0f6…4255; e54 b160011e…0e81; e56 76f4c79a…4131; e32 47f02d67…bd0; start cc2783ca0abba41ef628aefe89b914c60954fc1b377df0472f95771d1e2e5ed4.

## Review of N120 / diagnosis of N116 (fresh reviewer): **implementation error in e32 `trial()`**; N116 is not a minimum; N120 as registered would re-stall
- **Diagnosis (read-only; scripts in the session scratchpad):** the gap function is smooth at N116's endpoint (no
  label crossing; Jacobian stable to 2e−7). The wrong-sign λ (−0.3131) is robust to the KKT threshold (1.5e−4–3e−4);
  no subset of the near-floor gaps with λ ≥ 0 is stationary (best residual 2.3e−2). A feasible descent exists and was
  checked through the retraction: holding c and the four J0-face gaps, dev falls at slope −0.0232 while T2[J3]|E rises
  (0.0507 at t = 1e−2). **Cause:** `trial()` pins, in round 1, every gap that the *unconstrained* step pushes below
  floor + 1e−4 and lowers, and never releases a pin; the unconstrained step lowers T2[J3]|E at every radius, so it can
  never leave. Pins also freeze gaps at their current value (E1/2|T2 sat at floor + 1.000e−4 exactly, held by the pin
  threshold, not the floor). My N116 reading ("a pure cannot-release artefact is not obvious") was **wrong**; the
  "four multipliers match N113" comparison is partly an artefact of the 2e−4 band. Replaying `trial()` at N116's
  endpoint with C0 offsets 0, ±2e−4, ±5e−4 and radii 1e−3 / 1e−5 pins the same five gaps: **N120 would re-stall**.
- **Logged as an implementation error (our code, e32 `trial()`).** N116 relabelled **"uncertified: optimizer artefact,
  not a minimum"**. Past certified runs are not affected in sign (their pinned gaps have λ > 0), but gaps frozen at
  floor + 1e−4 bias levels by ≈ λ·1e−4 (the known "pin buffer"; N113's offsets ≤ 3e−6).
- **N120 as registered is withdrawn (not run).** It is replaced by a rerun with a reviewed pin-release fix (below).
- **Fix written (pending review):** `experiments/e57_floor_release.py` = e56 plus a wrapper around `e32.trial` (e32
  stays frozen): after e32's pin loop, each pin is tentatively dropped and the drop kept if the step without it leaves
  that gap's linearized value ≥ its current value, pushes no other unpinned gap below floor + 1e−4 while lowering it,
  and predicts at least the same decrease; repeated until no pin drops. Release events are counted and printed.

## N117 / N119 interrupted (not our code): the container restarted at ≈ 00:35Z on 2026-12-18 and killed both runs mid-way
- Partial logs kept as `*_killed.log` (not read for results). Both relaunched at 00:35:41Z with the registered
  commands unchanged (deterministic restarts from the same start files); predictions and amendments unchanged.

## N118 result (`n36_0+_G04_devc118.json`): valid; KKT maximum with T1|E the only binding gap. **H118 "persists"** (U 0.089221) and co-primary λ_T1E **0.03159**, the **middle bin** as predicted (linear continuation 0.0316)
- **Run:** 0.087921 → 0.089223 (iteration 167, trust region collapsed, path 0.225, last rejects "no decrease" ×2); max =
  end. max|c − c₀| 1.1e−5 (valid). No tracking failures.
- **KKT (unrounded labelled copy, GAP 0.04):** at 2e−4, 1 active, **T1|E at 0.0401 (floor + 1e−4), λ −0.031588**;
  projected gradient 8.9e−9; λ_c −0.1890; a KKT maximum (λ ≤ 0). At 1e−4: 0 active, pg 0.012 (pin buffer: T1|E at
  floor + 1.000e−4; level uncertainty λ·1e−4 ≈ 3e−6). Next gaps 0.1001 (G3/2|T1[J2]), 0.1005 (T2[J1]|E5/2), 0.1237.
- **Score:** U c-corrected = 0.0892229 + (−0.18901)(0.11302161 − 0.11301246) = **0.089221** (prediction 0.08922);
  in [0.0890, 0.0895] with |λ| ∈ [0.025, 0.040] and T1|E the only binding gap: **persists (in band)**. Co-primary
  |λ_T1E| 0.03159 ∈ [0.0312, 0.0330]: **middle bin** (linear 0.0316); my prediction met (declared low-information).
- **Contrast:** from 0.08 to 0.04 the + maximum rose by **0.0013** while the − level fell by **0.493** (N115,
  descriptive/uncertified): ratio ≈ 1 : 380. Claim as narrowed: J0's + maximum is limited by a gap not adjacent to J0
  (T1|E), whose multiplier decays linearly.
- **Checks:** e49 pending (run after the active jobs, serialised). J0 ω −2.3032 (N105 −2.30408): no swap.

## N120r (replaces N120; to run only after the e57 fix is approved): J0 − direct 0.15 → 0.05 with the pin-release fix
- **Why.** The path-independence question of N116 is still open: N116 stalled on our optimizer bug. With e57's release
  loop the same direct path either reaches N113's minimum or finds a genuinely different one.
- **Run.** `N56_GAP=0.05 N36_OBJ=devc N36_DTARGET=-0.72 N36_START=n8_n36_0+_B_devcm_ctl90_14.json
  N36_SUFFIX=_G05_devcm120r N36_MAXIT=400 python e57_floor_release.py 0 +` (start ctl90, sha da4b3859e5681cb41bfad306179e9351f3aea8067887e43abfeca77723f809a7; c₀ 0.11272477).
  Same start as N116, so the run is also a direct test of the fix (N116's endpoint sha cc2783ca0abba41ef628aefe89b914c60954fc1b377df0472f95771d1e2e5ed4 for comparison).
- **H120r:** "**replicates N113**" if a certified KKT minimum (pg < 1e−6, all gap λ ≥ 0) on N113's face (the four
  binding labels; G3/2|G3/2 weakly active or clear), with L at the common c 0.11223692 (trapezoid c-correction with
  the endpoint's λ_c and N113's 1.604) within **3e−4** of −0.68114 and per-gap λ within 0.5% (Maxwell −7.7);
  "**second minimum**" if certified on another face or |ΔL| > 1e−3; graded between; "**still stuck**" if a wrong-sign
  active gap remains (fix ineffective). Release count reported. **My prediction: replicates N113.**
- **Rules (as N116, its amendments).** Void if max|c − c₀| > 1e−3 (final). e49 at GAP 0.05.
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e32 47f02d67…bd0; e57 (sha at approval).

## N121 (own idea; adjacency test on the + side): J1 + at gap 0.05. Does the J1-adjacent gap's multiplier grow while the non-adjacent ones stay flat?
- **Why.** On the − side the multipliers that grow as f^−2 belong to the spacer gaps of a D-coupled cluster near J. On
  the + side, J0's maximum is held by the non-adjacent T1|E with an almost constant, linearly decaying multiplier
  (N105, N118). J1's + maximum (N100, gap 0.15; KKT max, Σλ −0.06746) has 7 active gaps: J2 group T1[J2]|E1/2,
  E1/2|A2, A2|T2[J3] (−0.007058 each), E|E5/2 and E5/2|T1[J0] (−0.022536 each), G3/2|T1 (λ 0), and **E|T2[J1]**
  (−0.001216), the only active gap adjacent to J1's own cluster T2[J1]. If adjacency is what makes multipliers grow,
  E|T2[J1]'s multiplier should grow strongly as the floor falls while the others change little.
- **Run (with the approved e57).** `N56_GAP=0.05 N36_OBJ=devc N36_START=n8_n36_1+_B_devc100_14.json
  N36_SUFFIX=_G05_devc121 N36_MAXIT=400 python e57_floor_release.py 1 +` → `n36_1+_G05_devc121.json` (DTARGET
  default +1/6, maximize; c₀ = N100's end c 0.11303907).
- **Predictions.** Constant Σλ: U(0.05) = 0.056625 + 0.0675·0.10 = **0.0634**.
- **H121a (adjacency, primary):** |λ_E|T2[J1]|(0.05) raw at 2e−4: "**flat**" if ≤ 0.0018 (≤ ×1.5); "**grows ~1/f**"
  if ∈ [0.0025, 0.006] (×2–5); "**grows ~1/f²**" if ≥ 0.008 (≥ ×6.6); graded between; "**released**" if it no longer
  binds (λ > −1e−6 or gap > floor + 2e−4). Co-condition for "adjacency explains growth": the non-adjacent binding
  multipliers (J2 group, E|E5/2, E5/2|T1[J0]) change by less than ×1.5 each. **My prediction: grows (~1/f or more)
  with the non-adjacent ones flat.**
- **H121b (level, secondary):** U at c₀ in [0.061, 0.066] "flat Σλ"; < 0.061 "decaying"; > 0.066 "growing".
- **Rules (as N118).** Release test: λ ≥ −1e−6 at 2e−4 with pg < 1e−6 at 1e−4, or gap > floor + 2e−4. Face change
  (a new binding gap) reported with per-gap λ; H121a still scored if E|T2[J1] binds. Void if max|c − c₀| > 1e−3.
  KKT certificate pg < 1e−6, λ ≤ 0 (maximum); marginal 1e−6–1e−5 descriptive. e49 at GAP 0.05.
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e32 47f02d67…bd0; e57 (sha at approval); start
  bc707bbf5b874b99ed362c0e05e16f2f2061acaacc0299419573af43aa94de1f.
- **Review of N120r and N121 (one fresh reviewer, blind to N117/N119).**
  - **N120r: go with amendments.** Bars right (N113 at common c −0.681135; c shift ≈ 7.8e−4; trapezoid error ≈ 3e−6);
    the 0.5% λ bar does not discriminate (N116, a non-minimum, was −0.26%); L is the real test. **Hole:** e57 releases a
    pin only if the step does not lower that gap, so a binding gap held at floor + 1e−4 stays there, biasing L by
    λ·1e−4 ≈ 3.95e−4 per gap (> the 3e−4 bar). Void ≈ 20%. "Still stuck" underdefined. A certified landing elsewhere is
    plausible (face high-dimensional; G3/2|G3/2 degenerate) and would be a finding if identified by identity.
  - **N121: rework.** 'J1' is T2[J1]; E|T2[J1] is its only active neighbour, but dec.py (J 1) gives **w = 0 for both E
    clusters**, A1, A2 and all spinors: E|T2[J1] is a spacer to an *uncoupled* cluster; the nearest coupled cluster (T1)
    sits behind the free gap T1|E with Δ_T1 not shrinking (0.344 → 0.359), so the − side's f^−2 condition fails.
    **Undisclosed prior data:** N68 (`n8_n36_1+_D_devc_14.json`, gap 0.10, from N67/N100's maximum): E|T2[J1] −0.00207
    (×1.70 from 0.15, local exponent 1.31); E|E5/2 pair −0.02767 (×1.23); the J2 group already released; G3/2|T1
    released. "Flat" was essentially excluded. The 1e−4 release test cannot pass (gaps at floor + 1.000e−4).
    Reviewer's prediction: E|T2[J1] ≈ −0.0042 (−0.0030 to −0.0055; local k 1.0–1.3: "~1/f"); E|E5/2 pair ≈ −0.034
    (×1.4–1.8); J2 group stays released; Σλ ≈ 0.072; U(0.05) ≈ 0.0629: **growth not specific to the adjacent gap**.
- **Amendments adopted (before either run).**
  1. (N120r) Each binding gap's offset reported; **L_corr = L_raw − Σλ_i(g_i − 0.05)** is the scored level.
  2. (N120r) Sign test λ ≥ −1e−6 (N113's G3/2|G3/2 has λ −1e−8).
  3. (N120r) "Still stuck": any gap within floor + 2e−4 with λ < −1e−3, robust at 1.5e−4 and 3e−4; plus classes
     "uncertified" (pg ≥ 1e−6, signs right) and "fix inactive" (zero releases).
  4. (N120r) "Replicates" also requires identity: |p − p_N113| (and |p − p_N116|) reported, J0 ω vs −2.7563, axial a + b
     of all four clusters within 1e−4 of N113's.
  5. (N120r) On void: descriptive; then the original N120 restart from N116's endpoint, run with e57, is pre-declared
     as the low-void validation of the fix.
  6. (code) Releases logged per accepted iteration with labels (passed to the e57 code reviewer).
  7. (N121) N68's data and the dec.py w table disclosed above; the mechanism prediction registered (E uncoupled →
     growth no faster than 1/f). **My original "adjacency" rationale is withdrawn as mislabelled.**
  8. (N121) **Restated:** "spacer to a coupled cluster vs leverage". Primary contrast: the growth factor of E|T2[J1]
     divided by that of the E|E5/2 pair, 0.10 → 0.05 (1.38 for 0.15 → 0.10).
  9. (N121) **Start changed to N68** (gap 0.10, same branch, halves the jump): `N36_START=n8_n36_1+_D_devc_14.json`
     (sha c78059d8ab0d02d98f86ab9bac7e41984ab7e13f59f623daec95193b162576ec), c₀ = 0.11303506, U₀ 0.059706. Bins on
     k = log₂(|λ_E|T2[J1]|/0.00207): **flat k < 0.6; ~1/f 0.6–1.5; ~1/f² ≥ 1.75**; graded between.
  10. (N121) Co-condition two-sided: each non-adjacent binding multiplier's factor in [1/1.5, 1.5]; released gaps
      counted separately (neither pass nor fail).
  11. (N121) Release test: refit at 2e−4 with E|T2[J1] excluded (pg < 1e−6 → released), or a 1.5e−4 band; not 1e−4.
  12. (N121) |p − p_N68| and the endpoint axial vectors reported.
  - **My N121 prediction (revised before the run, after seeing N68 via the review):** "~1/f" for E|T2[J1] with the
    growth-factor ratio ≤ 1.5, i.e. growth not specific to the adjacent gap (agreeing with the reviewer).
- **Launch** of both waits for the e57 code review.

## e57 code review (fresh reviewer): **approved** at sha fd63fdbf0f699cd445d1f06c055a5d0fab1d740a2941f68dd317379460537c1f
- Rule correct (final step leaves no unpinned gap pushed below floor + 1e−4 while lowered; a released gap is not
  lowered); pred check is only a guard (dropping a pin enlarges the feasible set); terminates; `N8.trial` patch takes
  effect (e32's `run()` looks it up in module globals). The floor stays enforced by e32's `accept_ok`
  (g.min < GAP − 1e−10 rejected, radius ÷ 4).
- **Replay at N116's endpoint** (with e32's retraction and accept_ok): original trial ρ −5231 / −733 / −73 / −5.7 at radii
  1e−2 … 1e−5 (the stall reproduced); trial_release releases T2[J3]|E at every radius, ρ 1.044 / 1.005 / 1.000 / 1.000,
  dev −2.3e−4 at 1e−2, T2[J3]|E +7.5e−4; with c0 = end c, releases at δ 0.2 … 1e−4 (ρ 0.85 at 0.2 vs −22 originally);
  none at δ ≤ 1e−5 (correct: there the step really lowers it). Every released step passed accept_ok.
- **No regression:** at N113 (J 0) and N114 (J 1) endpoints, zero releases at 1e−2 … 1e−5; pins, pred and step identical.
- Notes: the printed "E57 releases" counts releases in every trial call (including rejected trials), not accepted
  steps only (per-iteration logging, amendment 6, not added, to keep the approved sha; the count is described this way).
  The pin buffer (gaps held at floor + 1e−4) is untouched (bias ≈ λ·1e−4, handled by N120r amendment 1).
- **N120r and N121 launched** with e57 at this sha.

## N121 result (`n36_1+_G05_devc121.json`, e57): valid; KKT maximum. **H121a: "released"**: E|T2[J1] unbinds (gap 0.0951). Both my revised prediction and the reviewer's ("~1/f growth") **failed**. The maximum is held only by the non-adjacent E|E5/2 pair, whose multiplier barely moves (×1.10)
- **Run (e57):** 0.059706 → 0.062557 (iteration 96, trust region collapsed, path 0.83, last rejects "no decrease" ×1);
  max = end. max|c − c₀| 1.0e−4 (valid). No tracking failures. "E57 releases 1 [3]" (T1[J2]|E1/2; counted over all
  trial calls). |p − p_N68| 0.541.
- **KKT (unrounded labelled copy, GAP 0.05):** at 2e−4, 2 active: **E|E5/2 and E5/2|T1[J0] −0.0303135 each** (both at
  floor + 1e−4); projected gradient 1.8e−8; λ_c −0.0497; σ_min 0.050; rank 3. A KKT maximum. Not binding:
  T1[J2]|E1/2 0.050222 (outside the band), E1/2|A2 0.0898, A2|T2[J3] 0.0921, **E|T2[J1] 0.0951**, G3/2|T1 0.1003.
  N68 at 0.10 (same tool): E|E5/2 pair −0.0276666, E|T2[J1] −0.0020748, T1[J2]|E1/2 λ −5e−9.
- **H121a:** E|T2[J1] at 0.0951 > floor + 2e−4: **released** (registered class; the bins and the growth ratio are not
  scored). Co-condition: the E|E5/2 pair's factor 0.10 → 0.05 is **1.096** (in [1/1.5, 1.5]: flat).
- **H121b:** U at c₀ = 0.0625567 + (−0.0497)(0.11303506 − 0.11303183) = **0.062557**; in [0.061, 0.066] (the
  "flat Σλ" band; Σλ −0.0574 → −0.0606). The reviewer's U prediction 0.0629 (0.0625–0.0635): within range.
- **Checks:** e49 (`n121_verify.json`, GAP 0.05, CMIN 0.06, serialised; n42.json restored): checks_ok True,
  retract_move 0, min_gap 0.0501, fit dev 0.0625567, eig vs e38 c3 1.5e−8. J1 ω −0.6485 (N100 −0.6325): no swap.
- **Reading:** on J1's + side, as the floor falls from 0.10 to 0.05 the J1-adjacent spacer E|T2[J1] *releases* rather
  than grows, and the maximum ends up held by one non-adjacent pair (around the uncoupled E5/2) with an almost
  constant multiplier, the same pattern as J0's + side (T1|E, N105/N118). The + maxima of J0 and J1 now both rise only
  slowly (J1: +0.0029 from 0.10 to 0.05). Prediction of growth failed (both mine and the reviewer's).
- **N118 e49 (pending item):** `n118_verify.json`, GAP 0.04: checks_ok True, retract_move 1e−14, min_gap 0.0401, fit dev
  0.0892229, eig vs e38 c3 2.2e−8.

## N122 (own idea; does the n·f spacer mechanism act on a + maximum?): J3 + at gap 0.05 from N69b (gap 0.15), with e57
- **Why.** On the − side, a group of spacer gaps spanning to a D-coupled cluster at n·f carries multipliers ∝ |κ′(n·f)|
  ~ f^−2. On the + side, J0's and J1's maxima are held by non-adjacent gaps with nearly flat multipliers, and spacer
  groups released (J1's J2 group by 0.10, its E|T2[J1] by 0.05). J3's + maximum at 0.15 (N69b, KKT max U 0.018292,
  Σλ −0.05912) contains a **four-gap spinor chain** T2[J1]|E5/2, E5/2|G3/2, G3/2|G3/2, G3/2|T1[J2] at **−0.0082521
  each** (a 4f spacing between the tensor clusters T2[J1] and T1[J2]), plus T2|G3/2 and G3/2|T1 (−0.0066226 each) and
  T1|E (−0.0128642); T1[J0]|A1 at λ ≈ 0.
- **Run.** `N56_GAP=0.05 N36_OBJ=devc N36_START=n8_n36_3+_B_devc_b_14.json N36_SUFFIX=_G05_devc122 N36_MAXIT=400
  python e57_floor_release.py 3 +` → `n36_3+_G05_devc122.json` (maximize, DTARGET default; c₀ = 0.11302978).
- **Predictions (chain per-gap |λ| at 0.05):** flat ≈ 0.0083; f^−1 ×3 → 0.025; f^−2 ×9 → 0.074. U(0.05): flat Σλ
  0.0183 + 0.0591·0.10 = **0.0242**.
- **H122 (primary):** chain per-gap |λ| (mean of the binding chain members, raw, 2e−4): "**flat**" ∈ [0.0055, 0.0124]
  (×0.67–1.5); "**grows ~1/f**" ∈ [0.015, 0.035]; "**grows ~f^−2**" ≥ 0.045; graded between; "**released**" if ≥ 3 of the 4
  chain gaps unbind (gap > floor + 2e−4 or refit without them pg < 1e−6). **My prediction: released or flat (not
  growth)**, from the J0/J1 + pattern.
- **Secondary:** U at c₀ (flat band [0.021, 0.028]); T1|E and the T2|G3/2–G3/2|T1 pair factors; dec.py w of T2[J1] and
  T1[J2] for J = 3 (are they D-coupled to J3's + band?); |p − p_N69b|.
- **Rules (as N118/N121).** Void if max|c − c₀| > 1e−3. KKT max certificate (pg < 1e−6, λ ≤ 1e−6); marginal descriptive.
  e49 at GAP 0.05. J3 swap against N69b's J3 ω (2.6645).
- **Frozen (pending review):** e48 b38ab0f6…4255; e54 b160011e…0e81; e32 47f02d67…bd0; e57 fd63fdbf…c1f; start 717771cd958ac1caa614d118b08917f599f881364ab5cb9c30a5f1ec20993ceb.
- **Review (fresh reviewer, read-only, before launch).** Verdict: go only with amendments, low information. All five frozen shas match. Arithmetic is correct (Σλ 0.0591178; U 0.024204). Start reproduced: 8 active at 2e−4, pg 1.27e−8, λ_c −0.1103, σ_min 0.033.
  - **Premise mis-stated.** J3's + band couples only to tensor clusters: T2[J1] (w 0.151), T1[J2] (0.114), T1[J0] (0.120), T2 (0.079), T1 (0.008). Spinors, A1 and E have w = 0. The 4f is the spacing between T2[J1] and T1[J2], which sit 2.12 and 1.52 from J3. No active gap is adjacent to J3. So the mechanism's n·f condition is not met, and the f^−2 bin is a strawman. Where J1 and J2 land, the mechanism expects a factor of about 0.8–1.7 (|κ′| at Δ ≈ 1.1–2.1).
  - **Other findings.**
    - 2e−4 is the only workable threshold: two chain gaps sit at 0.15000 and 0.15002, and at 1e−4 the fit fails (pg 4.5e−3).
    - The outcome space has a hole: a chain that binds with |λ| < 0.0055 falls in no bin.
    - No + file for J3 exists at 0.10 or 0.08. The direct ×3 jump is the largest + step so far.
  - **Reviewer's priors:** flat 55%, released or touching 15%, graded up or ~1/f 15%, declining 10%, f^−2 ≤ 3%. Prediction: flat, per-gap 0.0095 ± 0.002, U 0.0250 ± 0.0015. Void risk about 2–3%.
- **Amendments adopted (all six).**
  1. **Reframe.** N122 is a third replication of the + pattern (a non-adjacent spacer between two coupled clusters), not a test of the n·f pole. The mechanism's ratio expectation is 0.8–1.7 (0.10 → 0.05 and 0.15 → 0.05 alike). The f^−2 bin stays only as a registered, low-prior class. The test is declared low-information.
  2. **New classes.** "**Declining**": binding with |λ| < 0.0055 at 0.05. "**Touches**": at the floor with |λ| < 5e−4.
  3. **"Released" redefined.** Released if Δ(T2[J1] → T1[J2]) − 4·floor > 4e−4. H122 is scored only if the four chain λ are equal to within 1e−3 relative. Otherwise the result is cross-face, reported and unscored. An "other face" outcome is pre-declared, and the full active set is reported in every case.
  4. **Staged design** (replaces the direct jump), both stages with e57 and the same pin, `N36_C0=0.11302977878784821` (the N69b start c):
     - Stage A: `N56_GAP=0.10 … N36_START=n8_n36_3+_B_devc_b_14.json N36_SUFFIX=_G10_devc122a python e57_floor_release.py 3 +`.
     - Stage B: `N56_GAP=0.05 … N36_START=n8_n36_3+_G10_devc122a_14.json N36_SUFFIX=_G05_devc122 python e57_floor_release.py 3 +`.
     - H122 is scored on stage B. The 0.10 → 0.05 chain factor is reported against N121's 1.096 (descriptive). Stage A's bins are the same classes, with the ratio taken over 0.15 → 0.10 (×1.5 for 1/f, ×2.25 for f^−2); descriptive only.
     - A void at stage A is final for N122 (stage B is not run).
  5. **U is descriptive,** c-corrected: U + λ_c(c₀ − c) with the endpoint λ_c.
  6. **Frozen additionally:** labelled KKT copy (scratchpad e54_lab.py) b03280a456e4e308ceac3d292957ce14266185837b628020d3f37d8f968414fd; dec.py ca3134a6f72adbb3b8b17738330664b4ab0e2ce89d2aba6afcff902c4314e311. The endpoint dec.py w values of T2[J1] and T1[J2] are reported. e49 stays serialised with the n42.json backup.
- **My prediction (unchanged):** released or flat. I accept the reframing.
- **Amendment 7 (my error, before any evolution).** Stage A at 0.10 was refused by e57's frozen guard (`assert 0 < g < 0.10`), with no state produced. I am not editing the frozen code. Stage A becomes **gap 0.08**: `N56_GAP=0.08 … N36_SUFFIX=_G08_devc122a`. Stage B starts from `n8_n36_3+_G08_devc122a_14.json`, with the same pin. Stage A ratios are over 0.15 → 0.08 (×1.875 for 1/f, ×3.52 for f^−2; descriptive). The stage B factor is 0.08 → 0.05, and the comparison with N121's 1.096 (0.10 → 0.05) is approximate only. H122 is unchanged (stage B, 0.15 → 0.05 bins).

## N120r result (`n36_0+_G05_devcm120r.json`, e57): valid, certified KKT minimum on N113's face. L at common c matches N113 to 1e−7, but the registered identity check fails on raw a+b, so the strict class is "**graded**", not "replicates". The fix is effective (14 releases, no wrong-sign gap).
- **Run:** −0.161735 → −0.680417 (iteration 99, trust region collapsed, path 8.67, last rejects "no decrease" ×2). First pin at iteration 9. max|c − c₀| **6.60e−4** at iteration 50 (valid; reviewer's void risk ≈ 20%). "E57 releases 14 [1, 8]" (T2[J1]|E5/2 and **T2[J3]|E**, the N116 wrong-sign gap).
- **KKT (unrounded labelled copy, GAP 0.05; thresholds 3e−4, 2e−4, 1.5e−4 and 1e−4 all agree):** 4 active: T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 at **3.9483297** each. pg 2.8e−8; λ_c 1.5989; Σλ 15.79332; σ_min 0.0392; rank 5. A KKT minimum, all signs right. Gap offsets < 5e−8 (min_gap 0.05000000025), so L_corr = L_raw to < 1e−6 (no pin buffer at this endpoint). G3/2|G3/2 is clear at 0.0884; it was weakly active in N113, which is allowed. Next gaps: T2[J1]|E5/2 0.0725, E5/2|G3/2 0.0870.
- **Level:** trapezoid λ̄_c = (1.5989 + 1.6044)/2 = 1.60166; L(0.11223692) = −0.6804170 + 1.60166·(0.11223692 − 0.11268522) = **−0.6811350**. N113 at the same c: **−0.6811349**. |ΔL| 1e−7 (bar 3e−4).
- **Per-gap:** 3.948330 vs 3.952152 (−0.097%, bar 0.5%). Maxwell-shifted to N120r's c (−7.7 × 4.87e−4): N113 → 3.948401, difference 2e−5 relative.
- **Identity (amendment 4):**
  - |p − p_N113| 0.382 and |p − p_N116| 0.952 (29-dim kernel).
  - J0 ω −2.74846 vs −2.75631 (Δ 7.8e−3).
  - Axial a+b by cluster (N120r vs N113): J0 −0.847084 vs −0.847864 (Δ 7.8e−4; this is dev − 1/6, i.e. the raw c-offset of L, which the common-c comparison removes); J1 −0.306066 vs −0.306188 (1.22e−4); J2 −0.307185 vs −0.307063 (1.22e−4); J3 −0.306572 vs −0.306521 (5.1e−5).
  - The bar is "within 1e−4" on raw values with no c-correction registered: **fails** (J0, J1, J2). The endpoints differ in c by 4.87e−4 (each run pins its own start c). I register no post-hoc c-correction of a+b.
- **Classification:** certified, same face, L and per-gap pass, identity fails → "**graded**" (between "replicates" and "second minimum"; |ΔL| ≪ 1e−3, same face). Not "still stuck" (no gap in band with λ < −1e−3 at any threshold), not "fix inactive" (14 releases), not "uncertified".
- **Checks:** e49 (`n120r_verify.json`, GAP 0.05, CMIN 0.06, serialised; n42.json restored): checks_ok True, retract_move 1.5e−14, min_gap 0.05000000025, dev −0.6804170, eig vs e38 c3 1.2e−8, track_ok and band_ok True.
- **Reading:**
  - With the pin-release fix, the direct path 0.15 → 0.05 reaches the same face and the same level as N113's five-step chain: L agrees to 1e−7 at common c, and the multipliers agree after the Maxwell shift.
  - The two endpoints are different points (|Δp| 0.38) on what looks like a degenerate minimum set. They differ at about 1e−4 in the other clusters' axial a+b, partly from their different pin c.
  - The J0 − level at 0.05 is path-independent in L (N116's apparent path dependence was our optimizer bug). Point identity is not shown.
  - My prediction ("replicates") is met in substance but fails the registered identity bar, so it is scored graded.

## N123 (own idea; prospective): does J2's J2-coupled group keep accelerating? J2 − at gap 0.05, with e57
- **Why.**
  - On J2's − face (8 labels), the three groups move differently as the floor falls 0.10 → 0.08 → 0.06:
    - T1|E: 0.0297 / 0.043603 / 0.06577 (local k 1.72 → 1.43, falling).
    - J2 group (T1[J2]|E1/2, E1/2|A2, A2|T2[J3]; a 3f span to T2[J3]): 0.0438 / 0.042958 / 0.049343 (k −0.09 → **+0.48**, rising).
    - J0 group: 0.1380 / 0.146584 / 0.154927 (k 0.27 → 0.19, falling).
  - The J2 group is the only one whose exponent is rising. It is held near flat by the T2[J3] diag/cross cancellation (crossN/diagN −2.38 → −2.35). Does the rise continue (cancellation eroding), stall, or jump to the f^−2 behaviour of an uncancelled n·f spacer?
  - Not a reproduction: no J2 run below 0.06 exists.
- **Run.** `N56_GAP=0.05 N36_OBJ=devc N36_DTARGET=-0.19 N36_START=n8_n36_2+_G06_devcm111_14.json N36_SUFFIX=_G05_devcm123 N36_MAXIT=400 python e57_floor_release.py 2 +` → `n36_2+_G05_devcm123.json`.
  - c₀ = N111's end c, 0.11381180334056562. Start sha bb85ffe477b63981b00db991171d3f097c3b8e9eb8d71f2f2db68b3136c2f774.
  - Expected L(0.05) ≈ −0.1848. The start residual is (−0.1761 + 0.19, 0), so |c − c₀| < 0.014/40 = 3.5e−4: a void is impossible by construction.
- **Predictions (J2-group per-gap λ at 0.05, step ratio 1.2):**
  - Constant k 0.48 → **0.0539**.
  - k linear in ln f_mid (→ 1.005) → **0.0593**.
  - Cancellation fully broken (~f^−2, ×1.44) → **0.0711**.
  - Σλ under the first two: 0.888 and 0.892. Σλ is not discriminating, so it is reported only.
- **H123 (primary), on the mean J2-group λ (raw, 2e−4; c-corrected per group if |c − c₀| > 1e−4):**
  - "**slowing**" < 0.0510 (k < 0.18).
  - "**constant k**" [0.0510, 0.0565).
  - "**accelerating**" [0.0565, 0.0648).
  - "**cancellation breaks**" ≥ 0.0648.
  - "Edge-sensitive" if within 0.001 of an edge.
  - Scored only on N111's 8-label face (binding: gap ≤ floor + 1.5e−4, λ ≥ 0.01 at 2e−4, pg < 1e−6), with the three J2-group λ equal to 1e−4 relative. Otherwise "cross-face", reported with the full active set and per-group λ, and not scored.
- **Secondary (descriptive):** T1|E and J0-group λ against their constant-k (0.0853, 0.1605) and linear-k (0.0813, 0.1584) values; Σλ; kktJ.py (JJ 2, NEAR T2[J3]) crossN/diagN for the J2 group; e57 releases.
- **My prediction: accelerating (≈ 0.059).**
- **Rules (as N111/N121).** KKT minimum certificate (pg < 1e−6, all λ ≥ −1e−6); a marginal result is descriptive. Wrong-sign active gap → "stuck" (report). e49 at GAP 0.05, serialised, n42.json backup. J2 swap check against N111's J2 ω (1.4443).
- **Frozen (pending review):** e48 b38ab0f6…4255; e32 47f02d67…bd0; e57 fd63fdbf…c1f; labelled KKT copy b03280a4…14e; dec.py ca3134a6…e311.
- **Review (fresh reviewer, before launch): go with amendments.**
  - Shas match. Output names are free. Arithmetic reproduced: constant k 0.05387, linear k 1.0048 → 0.05927, f^−2 0.07106.
  - Void-impossible bound confirmed: |c − c₀| ≤ 3.46e−4, start c = c₀ exactly. Face risk negligible: next gaps are G3/2|G3/2 0.141 and E5/2|G3/2 0.152, and the smallest λ is 0.049.
  - **Upper edge misprinted** (k = 1.5 → 0.06490). Lower edge 0.0510 has no stated basis.
  - **Mechanism (kktJ, 0.10/0.08/0.06), J2-group response:** T1 0.171 / 0.306 / 0.520; diagN 0.685 / 0.751 / 0.823; crossN −1.531 / −1.789 / −1.933; restT2 0.806 / 0.861 / 0.738.
    - The 0.08 → 0.06 rise came from T1. The diag/cross ratio barely moved. The leading 1/f terms of T1 and total T2 cancel.
    - So the top bin is not specific to "cancellation breaks".
  - e57 vs e56 is not a confound for the endpoint (N120r).
  - **Reviewer's prediction:** 0.057 ± 0.004 (models 0.0533–0.0615). Priors: slowing 0.10, constant k 0.38, accelerating 0.42, top 0.10.
- **Amendments adopted (all eight, before launch).**
  1. **Bins:**
     - "slowing" < **0.0516** (the flat / constant-k midpoint).
     - "constant k" [0.0516, 0.0565).
     - "accelerating" [0.0565, **0.0649**).
     - Top bin ≥ 0.0649.
  2. "Edge-sensitive" if within **3e−4** of an edge.
  3. **No per-group c-correction.** Raw λ are scored. If |c − c₀| at the endpoint implies a shift of ≥ 0.6·|c − c₀| across an edge, flag "c-sensitive". The 0.6/gap split is the reviewer's, unverified.
  4. **New classes:**
     - Same face but J2-group λ unequal (> 1e−4 relative) → "**symmetry-broken**", descriptive.
     - A new weakly active gap (1e−6 < λ < 0.01) is reported and is not a face change.
     - "Cross-face" only for a new binding label or a lost one.
  5. "**Target reached**" (dev ≤ −0.19 + 1e−4) → uncertified. Outcome order: other wall → non-KKT collapse → maxit → target reached → cross-face → symmetry-broken → H123.
  6. Top bin renamed "**f^−2-like (k ≥ 1.5)**". "Cancellation breaks" is stated only if crossN/diagN > −1 as well. The kktJ split (T1, diagN, crossN, restT2) is reported.
  7. kktJ.py frozen at c22ad6a3221af73ffca1525e3ed33c2ff49f92b6a7c6e895b55c94468b591993.
  8. N95's 0.10 point sits 4.2e−4 away in c, which moves the linear-k prediction by about ±4e−4 (noted).
- **My prediction (unchanged):** accelerating (≈ 0.059). Launched with e57 on the free core.
- **N122 stage A result (descriptive, gap 0.08; `n36_3+_G08_devc122a.json`).**
  - **Run:** U 0.018292 → **0.021311** (iteration 74, trust region collapsed, path 2.58). max|c − c₀| 1.23e−4 (valid). "E57 releases 1 [3]" (G3/2|G3/2).
  - **KKT (labelled copy, GAP 0.08, 2e−4):** 4 active, pg 1.2e−8, λ_c −0.1306, σ_min 0.029, rank 5. A KKT maximum. Labels: **T2[J3]|E −0.0048734** (new; J3's own cluster against the uncoupled E); T2|G3/2 and G3/2|T1 −0.0057549 each (pair factor 0.869 from 0.15); T1|E −0.0153189 (×1.19). At 1e−4: 0 active, pg 6e−3 (pin buffer at floor + 1e−4, as noted by the reviewer).
  - **The four-gap chain has already left** at 0.08: T2[J1]|E5/2 0.1125, E5/2|G3/2 0.1526, G3/2|G3/2 0.1421, G3/2|T1[J2] 0.0805. Span − 4·floor = 0.168 ≫ 4e−4 ("released" by amendment 3's definition). The 1-step stage-A ratios are therefore not defined for the chain.
  - Σλ −0.0317; U(0.08) c-corrected by λ_c(c₀ − c) = 0.021311 + (−0.1306)(1.19e−5) = 0.021309.
- **Clarification before stage B (no change of bins).** Amendment 3's order is applied as written: first the span test ("released" if span − 4·floor > 4e−4); the equal-λ condition (1e−3 relative) applies only to the binding classes (flat, ~1/f, f^−2, declining, touches). A released chain with a different active set is scored "released", with the full active set reported. Stage B launched now with the registered command.

## N122 result (`n36_3+_G05_devc122.json`, staged with e57): valid. KKT maximum. The four-gap chain **released** (H122), already by 0.08. My prediction ("released or flat") **met**; the reviewer's ("flat") **failed**
- **Stage B run:** U 0.021311 → **0.022124** (iteration 65, trust region collapsed, path 0.63, last rejects "no decrease" ×3). "E57 releases 0". max|c − c₀| 2.0e−5 (stage A 1.23e−4; valid).
- **KKT (labelled copy, GAP 0.05, 2e−4):** 3 active, pg 1.2e−9, λ_c −0.1390, σ_min 0.039, rank 4. A KKT maximum with all λ ≤ 0. Labels: T2|G3/2 and G3/2|T1 **−0.0051274** each; T1|E **−0.0145658**. Σλ −0.02482. The 1e−4 band has 0 active (pin buffer; gaps at floor + 1e−4), so it is descriptive only.
  - T2[J3]|E (binding at 0.08, λ −0.0049) **released** (0.0736).
- **H122:** chain gaps T2[J1]|E5/2 0.1205, E5/2|G3/2 0.1530, G3/2|G3/2 0.1422, G3/2|T1[J2] 0.0718. Span − 4·floor = **0.288** ≫ 4e−4: "**released**" (amendment 3, applied as clarified before stage B).
- **Secondary (descriptive).**
  - The T2|G3/2–G3/2|T1 pair factor is 0.774 from 0.15 (0.869 at 0.08), **declining**. T1|E factor is ×1.132 from 0.15 (×1.191 at 0.08, so 0.951 from 0.08 to 0.05).
  - U c-corrected: 0.0221240 + (−0.1390)(1.26e−5) = **0.022122**. That is inside my flat band [0.021, 0.028] and below the reviewer's 0.0250 ± 0.0015.
  - dec.py (J 3) endpoint w: T2[J1] **0.1478**, T1[J2] **0.1384** (start 0.1512 and 0.1139). Their separations from J3 grew: T1[J2] 1.520 → 1.703 and T2[J1] 2.120 → 2.190.
  - |p − p_N69b| is not needed for scoring (staged).
- **Checks:** e49 (`n122_verify.json`, GAP 0.05, CMIN 0.06, serialised; n42.json restored): checks_ok True, retract_move 7.5e−15, min_gap 0.0501000, dev 0.0221240, eig vs e38 c3 2.1e−8, track_ok and band_ok True.
  - J3 ω 2.7645 (N69b 2.6645, stage A 2.7576). The nearest other cluster is 1.21 away (cyclic), so no swap.
- **Reading.** On J3's + side the maximum shows the same pattern as J0's and J1's, now three of three:
  - As the floor falls, the spacer chain between the coupled clusters releases.
  - The maximum is held by a few non-adjacent gaps with nearly flat or declining multipliers.
  - U rises only by 0.0038 from 0.15 to 0.05.
  - No + maximum shows f^−2 growth. Declared low-information (the n·f condition was not met here).

## N124 (own idea; prospective extrapolation): does J0's − multiplier law hold to gap 0.03? J0 − staged 0.04 → 0.035 → 0.03, with e57
- **Why.** J0's four-equal face has per-gap λ 0.41927 / 0.96467 / 1.52195 / 1.99709 / 3.95215 / 6.20682 at f = 0.15 / 0.10 / 0.08 / 0.07 / 0.05 / 0.04 (the last is N115, uncertified by pg 1.03e−6). Local k falls slowly: 2.055 → 2.043 → 2.035 → 2.029 → 2.023.
  - A two-parameter fit a + b/f² gives **b = 0.01000** (0.010002 on the last 3 points, 0.009995 on 4, 0.009975 on 6) and a ≈ −0.04.
  - Is the level unbounded with an f^−2 law out to f = 0.03 (T2 spacing 4f = 0.12)? Does the face survive? Does "b = 0.0100" hold out of sample?
  - Not a reproduction: no J0 run below 0.04 exists.
- **Run (staged, both with e57; pin `N36_C0=0.11223692`, the N113/N115 c basis):**
  - Stage A: `N56_GAP=0.035 N36_OBJ=devc N36_DTARGET=-1.06 N36_C0=0.11223692 N36_START=n8_n36_0+_G04_devcm115_14.json N36_SUFFIX=_G035_devcm124a N36_MAXIT=400 python e57_floor_release.py 0 +`.
    Start sha 2f9d032b14ba162f1df9247dec7b693bc472d87200f0604635373cd4335d1adf (start c 0.1121487, 8.8e−5 below the pin).
  - Stage B: `N56_GAP=0.03 N36_OBJ=devc N36_DTARGET=-1.25 N36_C0=0.11223692 N36_START=n8_n36_0+_G035_devcm124a_14.json N36_SUFFIX=_G03_devcm124 N36_MAXIT=400 python e57_floor_release.py 0 +`.
  - Expected L at c₀ (from a + b/f²): −1.0213 (0.035) and **−1.2109** (0.03). DTARGETs are about 0.04 below.
  - The c peak is projected to scale as (d − T)·λ_c, about 4–6e−4 per stage, against N115's 8.5e−4 for a single 0.49 step.
  - **On a void at stage A or B:** one rerun of that stage with DTARGET 0.02 closer (−1.04 or −1.23); a second void is final.
- **Predictions (per-gap λ at 0.03):** mechanism (λf²/|q| and q linear in ln f) **10.97**; k = 2 11.03; a + b/f² **11.05–11.07**; quadratic log-log 11.07–11.09; k linear in ln f_mid 11.088; constant local k 2.023 **11.107**. At 0.035 (descriptive): a + b/f² 8.12.
- **H124a (face):** "persists" if exactly T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 bind (N110 amendment 2 definition), equal to 1e−4 relative. A spinor|spinor gap at the floor with λ ≈ 0 does not count. Any tensor-adjacent label binding is a "face change"; then report and do not score H124b/c. **Prediction: persists.**
- **H124b (primary, f^−2 continues), mean per-gap λ at 0.03 (raw, 2e−4; Maxwell c-correction ∂λ_gap/∂c ≈ ¼·∂λ_c/∂f, reported):**
  - "**continues**" if ∈ [10.40, 11.75] (k 1.80–2.20 over 0.04 → 0.03).
  - "**saturating**" ≤ 10.40.
  - "**steeper**" ≥ 11.75.
- **H124c (sharp co-primary, nearest of three):** mechanism 10.97 / a + b/f² 11.06 / constant k 11.107; midpoints 11.015 and 11.084. "Graded" if within 3e−3 of a midpoint. Also the out-of-sample b: (λ(0.03) − λ(0.04)) / (1/0.03² − 1/0.04²); "b = 0.0100 holds" if ∈ [0.00990, 0.01010].
- **My prediction:** persists; continues; **a + b/f² nearest (11.06 ± 0.02)**; b holds.
- **Rules (as N113/N115).** Void if max|c − c₀| > 1e−3 over accepted iterates (per stage). KKT minimum certificate pg < 1e−6, λ ≥ −1e−6. Scored only if the four face gaps are within 1e−6 of 0.03; otherwise λ is rescaled by ((Σ face gaps)/0.12)² and reported. "Target reached" (dev ≤ DTARGET + 1e−4) → uncertified, "steeper or unbounded" one-sided. e49 at GAP 0.03 (and 0.035, stage A), serialised, n42.json backup. J0 swap against N115's J0 ω (−2.7563). dec.py q_T2, κ_T2, Δ_T2 (= 4f?) reported.
- **Frozen (pending review):** e48 b38ab0f6…4255; e32 47f02d67…bd0; e57 fd63fdbf…c1f; labelled KKT copy b03280a4…14fd; dec.py ca3134a6…e311.

## N119 result (`n36_1+_G04_devcm119.json`): valid, certified KKT minimum on N109's 8-gap face. J2-group per-gap λ **0.0507**: "**near release**" (< 0.12). My prediction (accelerating, 0.24) **failed**; the reviewer's mechanism point (0.18 ± 0.05) **failed**, though it is the nearest of the five registered models
- **Run (relaunched after the container restart):** −0.725981 → −0.911738 (iteration 337, trust region collapsed at δ 3e−8, last rejects none; flat to 5e−10 over the last iterations). max|c − c₀| **5.78e−4** at iteration 7 (valid). No tracking failures.
- **KKT (unrounded labelled copy, GAP 0.04; 2e−4 and 1.5e−4 agree exactly):** 8 active, pg **2.7e−7**, λ_c 3.7148, σ_min 0.0469, rank 9. A KKT minimum, all λ > 0.
  - J2 group T1[J2]|E1/2, E1/2|A2, A2|T2[J3]: **0.0506515** each (equal to 1e−6). Gap offsets +1.0e−4, +1e−7 and +2.5e−5.
  - J0 group: **4.929693** each. T1|E **3.198392** (offset +1.0e−4). Σλ 23.0691.
  - At 1e−4 the fit fails (pg 0.57; the pin buffer, as the reviewer noted).
  - Next gap: E|T2[J1] **0.0942** (registered ≈ 0.093).
- **H119:** all three J2-group gaps are within floor + 2e−4 with λ ≥ 0.01, so not released. Mean 0.05065 < 0.12: "**near release**". Not edge-sensitive.
  - Series: 0.44662 / 0.53421 / 0.52929 / 0.42032 / **0.05065** at 0.10 / 0.08 / 0.06 / 0.05 / 0.04, a fall by ×8.3 in one step.
- **Co-primary (nearest on log error):** mechanism 0.18 (|ln| 1.27), cubic 0.202 (1.38), quad-3pt 0.240 (1.56), linear 0.311 (1.81), quad-4pt 0.319 (1.84). Nearest: **mechanism**, but every model overshoots by ×3.5 or more.
- **Mechanism quantities (registered, amendment 1; kktJ JJ 1 NEAR T1, gauge-dependent split):**
  - Δ_N **0.1343** (registered [0.131, 0.136]): hit.
  - J2-group diagN **−0.7085**: < 0 as registered, but beyond the −0.41 to −0.49 range.
  - crossN **+0.906** (≈ 0.96 registered; −6%).
  - E|T2[J1] 0.0942: hit.
  - The lever was not recomputed (not printed by the frozen kktJ; gauge-dependent anyway).
  - The negative diag term grew faster than projected, which is where the fall came from.
- **Secondary:** T1|E 3.198 (exponent-trend projection 3.14; +1.9%). J0 group 4.930 (k 2.4 projection 4.75; local k 0.05 → 0.04 = ln(4.9297/x)/ln 1.25 against N114's J0 group). L c-corrected to c₀: −0.911738 + 3.7148·(1.585e−4) = **−0.911150**.
- **Checks:** e49 (`n119_verify.json`, GAP 0.04, CMIN 0.06, serialised; n42.json restored): checks_ok True, retract_move 2.0e−14, min_gap 0.0400000, dev −0.9117384, eig vs e38 c3 7.0e−9, track_ok and band_ok True. J1 ω 0.0848 (N114 0.0867): no swap.
- **Reading:** J1's J2-coupled group is collapsing toward release. Its multiplier fell ×8.3 between 0.05 and 0.04, far faster than any registered extrapolation (all ≥ 0.18). The registered mechanism variables (Δ_N, crossN, E|T2[J1]) were close, but the negative diag term outran its projection; the zero crossing is now projected just below 0.04. Both predictions failed.
- **Correction to the N119 secondary line (an unfinished expression):** the J0-group local exponent 0.05 → 0.04 is ln(4.929693/2.777474)/ln 1.25 = **2.571** (N114: 2.41). T1|E local exponent is **1.035** (trend ≈ 0.95 projected).

## N125 (own idea; prospective, from N119's collapse): does J1's J2-coupled group release by gap 0.035? J1 − 0.04 → 0.035, with e57
- **Why.** The J2-group per-gap λ fell 0.42032 → 0.05065 from 0.05 to 0.04. Linear extrapolation of the last two points gives a zero at **f = 0.0386**; a quadratic through 0.06/0.05/0.04 gives 0.0390. If the group's multiplier crosses zero, its three gaps (T1[J2]|E1/2, E1/2|A2, A2|T2[J3]) must lift off the floor: J1's − face changes from 8 labels to 5 (J0 group + T1|E). That is the first face change predicted from multiplier data in this series.
  - e57 is required: its release loop frees pins that the linear step would raise; e56's trial could keep them pinned.
- **Run.** `N56_GAP=0.035 N36_OBJ=devc N36_DTARGET=-1.07 N36_C0=0.11176961 N36_START=n8_n36_1+_G04_devcm119_14.json N36_SUFFIX=_G035_devcm125 N36_MAXIT=400 python e57_floor_release.py 1 +`.
  - Start sha 248a04f06b1e0eff5f14f65a9a5c311847bb867b9c3dc6f85331ca7211030ae1. Start c 0.11161112 (1.6e−4 below the N114/N119 pin c₀ 0.11176961, kept as the series basis).
  - Expected L(0.035) ≈ −1.05 (trapezoid with a post-release Σλ ≈ 31). Start d − T ≈ 0.16. Scaled from N119 (0.25 → 5.8e−4), the projected c peak is ≈ 4e−4.
  - On a void: one rerun with DTARGET −1.06; a second void is final.
- **H125 (primary), the three J2-group gaps at the KKT endpoint (2e−4):**
  - "**released**": all three have gap > floor + 2e−4 (λ = 0).
  - "**partial**": one or two released.
  - "**touches**": all within floor + 2e−4 with λ < 0.01.
  - "**near release**": binding with mean λ ∈ [0.01, 0.12).
  - "**rebounds**": binding with mean λ ≥ 0.12.
  - **My prediction: released.**
- **Secondary (descriptive):**
  - The lift of the released gaps (max and sum above the floor).
  - J0-group and T1|E λ against no-release constant-k projections (6.95 and 3.67).
  - Σλ; L at c₀ (c-corrected); E|T2[J1] and any new binding label (cross-face → reported).
  - kktJ JJ 1 NEAR T1 term split.
  - e57 releases (labels).
- **Rules (as N119).** Void if max|c − c₀| > 1e−3. KKT minimum certificate pg < 1e−6, λ ≥ −1e−6; marginal pg in [1e−6, 1e−5] is descriptive. A wrong-sign active gap (λ < −1e−3) → "stuck" (report; not scored). "Target reached" (dev ≤ −1.07 + 1e−4) → uncertified. e49 at GAP 0.035, serialised, n42.json backup. J1 swap against N119's J1 ω (0.0848).
- **Frozen (pending review):** e48 b38ab0f6…4255; e32 47f02d67…bd0; e57 fd63fdbf…c1f; labelled KKT copy b03280a4…14fd; kktJ c22ad6a3…1993; dec.py ca3134a6…e311.

## N123 result (`n36_2+_G05_devcm123.json`, e57): valid, certified KKT minimum on N111's 8-label face. J2-group per-gap λ **0.07948**: "**f^−2-like (k ≥ 1.5)**", local k **2.61**. Not "cancellation breaks" (crossN/diagN −2.13). My prediction (accelerating, 0.059) and the reviewer's (0.057 ± 0.004) **both failed**
- **Run:** −0.176164 → −0.184994 (iteration 105, trust region collapsed, path 0.75, last rejects "no decrease" ×1). max|c − c₀| 4.2e−5 (void impossible, as registered). "E57 releases 2 [6]" (T1[J2]|E1/2).
- **KKT (unrounded labelled copy, GAP 0.05; 2e−4 and 1.5e−4 agree):** 8 active, pg 4.0e−8, λ_c −1.1921, σ_min 0.0185, rank 9. All λ > 0: a KKT minimum.
  - J2 group T1[J2]|E1/2, E1/2|A2, A2|T2[J3]: **0.0794786** each (equal to 3e−8 relative).
  - J0 group **0.1580604** each. T1|E **0.0803527**. Σλ **0.95103**.
  - Gaps at floor + 1.0e−4 (G3/2|G3/2 E1/2 +9.8e−5): the pin buffer. At 1e−4 the fit fails (pg 0.038), descriptive only.
  - Next gaps: G3/2|G3/2 0.1428, E5/2|G3/2 0.1536.
- **H123:** same face, three λ equal, so scored. 0.07948 ≥ 0.0649: "**f^−2-like (k ≥ 1.5)**". Local k 0.06 → 0.05 = ln(0.0794786/0.049343)/ln 1.2 = **2.61**.
  - Not edge-sensitive. |c − c₀| 3.7e−6, so not c-sensitive.
  - Series: 0.0438 / 0.04296 / 0.04934 / **0.07948** (k −0.09 → 0.48 → 2.61).
- **Amendment 6 split (kktJ JJ 2 NEAR T2[J3], J2-group totals, 0.06 → 0.05):**

  | Term | 0.06 | 0.05 | Change |
  |---|---|---|---|
  | dev | 0.1480 | 0.2384 | +0.0904 |
  | T1 | 0.520 | 0.669 | **+0.148** |
  | diagN | 0.823 | 0.885 | +0.062 |
  | crossN | −1.933 | −1.883 | +0.051 |
  | restT2 | 0.738 | 0.568 | **−0.170** |

  - crossN/diagN = **−2.13** (≤ −1): the diag/cross cancellation weakened only slightly. The jump comes from T1 rising and from restT2 no longer compensating (it fell), as the reviewer anticipated. So the label is not "cancellation breaks".
- **Secondary:**
  - T1|E 0.08035 (constant k 0.0853, **linear k 0.0813**).
  - J0 group 0.15806 (constant k 0.1605, **linear k 0.1584**). Both are within 1.2%/0.2% of the linear-k extrapolation.
  - L at c₀: −0.184994 + (−1.1921)(−3.7e−6) = **−0.184990**. ΔL −0.00884 from N111 (Σλ average 0.892 × 0.01; expected −0.1848).
- **Checks:** e49 (`n123_verify.json`, GAP 0.05, CMIN 0.06, serialised; n42.json restored): checks_ok True, retract_move 7.6e−12, min_gap 0.0500984, dev −0.1849941, eig vs e38 c3 6.4e−9, track_ok and band_ok True.
  - J2 ω 1.4437 (N111 1.4443). The nearest other cluster is J3 at 1.5940 (0.150 away, closing from 0.18): no swap, but the margin is shrinking.
- **Reading:**
  - J2's J2-coupled group, flat from 0.10 to 0.06, turns sharply upward at 0.05 (×1.61 in one step, local k 2.6).
  - The other two groups follow their linear-k extrapolations to about 1%. The surprise is confined to the group whose exponent was already rising.
  - The diag/cross cancellation persists, so the growth is not its breakdown. It is T1's contribution growing while restT2 stops offsetting it.
  - All three extrapolations underpredicted. With N119 (J1's J2 group collapsing ×8.3 down at 0.04), the J2-coupled groups are the least predictable part of the − faces at small gap.

## N126 (own idea; prospective, from N123's jump): what does J2's J2-coupled group do at gap 0.04? J2 − 0.05 → 0.04, with e57
- **Why.**
  - J2's J2-group per-gap λ is 0.0438 / 0.04296 / 0.04934 / 0.07948 at 0.10 / 0.08 / 0.06 / 0.05 (local k −0.09, 0.48, 2.61). The T1|E and J0 groups follow linear-k extrapolations to about 1%.
  - J1's J2 group went up, flat, then crashed ×8.3 at 0.04 (N119). J2's went flat, then jumped. Does it keep steepening, settle near constant k, or reverse?
  - The swap margin is also closing: J2 ω to J3 is 0.18 → 0.150.
  - No J2 run below 0.05 exists.
- **Run.** `N56_GAP=0.04 N36_OBJ=devc N36_DTARGET=-0.205 N36_C0=0.11381180334056562 N36_START=n8_n36_2+_G05_devcm123_14.json N36_SUFFIX=_G04_devcm126 N36_MAXIT=400 python e57_floor_release.py 2 +`.
  - Start sha 86a6faff53d7c4be351ae76d2d90807aaa0f4cbf08c740f3e0fc62ed42677069 (start c 0.11381553, 3.7e−6 above the series pin).
  - Expected L(0.04) ≈ −0.196 to −0.197. The start residual is (−0.18499 + 0.205, 4e−4), so |c − c₀| < 0.0201/40 = **5.0e−4**: a void is impossible by construction.
  - "Target reached" needs Σλ̄ ≥ 2.0 over the step (registered as one-sided "steeper", uncertified).
- **Predictions (J2-group per-gap λ at 0.04, step ratio 1.25):** f^−2 (×1.5625) **0.1242**; constant k 2.61 **0.1424**; k linear in ln f_mid (→ 4.45) **0.2148**. T1|E constant k 0.1027; J0 group 0.1620.
- **H126 (primary), mean J2-group λ (raw, 2e−4):**
  - "**reverses**" < 0.0795 (below its 0.05 value).
  - "**f^−2 or slower**" [0.0795, 0.1330).
  - "**constant k**" [0.1330, 0.1749).
  - "**still steepening**" ≥ 0.1749.
  - Edges are geometric midpoints. "Edge-sensitive" within 3e−4.
  - Scored only on N111's 8-label face with the three λ equal to 1e−4 relative. Otherwise:
    - "symmetry-broken" (same face, unequal λ), descriptive.
    - "cross-face" (a label gained or lost), reported and unscored.
    - "released" (any J2-group gap > floor + 2e−4), reported as a registered class.
  - A weakly active new gap (1e−6 < λ < 0.01) is reported and is not a face change.
- **Secondary:** kktJ (JJ 2, NEAR T2[J3]) split of the J2 group (T1, diagN, crossN, restT2); crossN/diagN; T1|E and J0 group against their constant-k values; Σλ; L at c₀; J2 ω and the J3 margin (a swap is reported).
- **My prediction: constant k (≈ 0.14).**
- **Rules (as N123 with its amendments).** KKT minimum certificate pg < 1e−6, λ ≥ −1e−6; marginal pg is descriptive. A wrong-sign active gap (λ < −1e−3) → "stuck". Outcome order: other wall → non-KKT collapse → maxit → target reached → released/cross-face → symmetry-broken → H126. e49 at GAP 0.04, serialised, n42.json backup.
- **Frozen (pending review):** e48 b38ab0f6…4255; e32 47f02d67…bd0; e57 fd63fdbf…c1f; labelled KKT copy b03280a4…14fd; kktJ c22ad6a3…1993; dec.py ca3134a6…e311.
- **Review of N124 (fresh reviewer, read-only): go with amendments.**
  - **Checks:**
    - Shas match. Arithmetic reproduced: a + b/f² 11.051–11.067; quadratic log-log 11.067–11.088; k-linear 11.074–11.088; k = 2 11.034; constant k 11.108; L(0.035) −1.0212, L(0.03) −1.2107.
    - The mechanism point 10.972 holds only for a 4-point fit (2/3/6 points: 11.05 / 11.00 / 10.74).
    - Band misprint: [10.40, 11.75] is k 1.794–2.218.
    - Driver is fine at 0.035 and 0.03 (tolerances, FD error ≈ 1e−5, T2 is flat so no swap).
  - **Void and target:**
    - Each stage starts at a KKT point, so d − T when the floor binds is only ≈ 0.06. The c peak is ≈ 3–4e−4 per stage, void ≈ 5% per stage.
    - Target-reached risk is negligible.
  - **Face:** margins are flat (E1/2|A2 +0.033); persists ≈ 95%.
  - **Error budget** ≈ 1e−3, well below the model gaps (0.047–0.09). The main risk is the absolute pg bar (‖gd‖ rising; N115 failed by 3%).
  - **b check:** "b = 0.0100 holds" is equivalent to λ ∈ [11.019, 11.117], which every smooth model meets. It is redundant, and its round value is unit-dependent numerology.
  - **Backtests:** a + b/f² under-predicted 0.05 and 0.04 by 0.012 and 0.011; constant k over-predicted by 0.008 both times.
  - **Reviewer's prediction:** 11.091 ± 0.013 (k ≈ 2.018). Priors: constant-k bin ≈ 72%, a + b/f² ≈ 28%, mechanism < 1%.
- **Amendments adopted (all nine, before launch).**
  1. H124b band relabelled k 1.794–2.218.
  2. H124a and H124b declared low-information. The b check is descriptive, with window λ ∈ [11.019, 11.117]. No claim that 0.0100 is a constant.
  3. The mechanism model is defined as the 4-point fit over 0.08–0.04 (10.97). Its window sensitivity and backtests (−0.040 at 0.05, −0.034 at 0.04) are reported.
  4. **One polishing restart is pre-declared** if 1e−6 < pg ≤ 1e−4 at stage B: same GAP, DTARGET and pin, e57, from the stage-B endpoint, suffix `_G03_devcm124p`. The restart is scored.
  5. Void-rerun suffixes: `_G035_devcm124ar` and `_G03_devcm124r`. If stage A is rerun, stage B starts from the rerun's endpoint.
  6. Any fifth label (spinor|spinor included) with λ ≥ 0.01 = face change. λ in (1e−6, 0.01) = "graded" (N113 amendment 4).
  7. If the raw and Maxwell-corrected λ fall in different H124c bins → graded.
  8. c-peak projection lowered to 2–5e−4 per stage.
  9. **Sharper co-primary registered:** the local exponent k(0.04 → 0.03) = ln(λ(0.03)/6.20682)/ln(4/3). Below 2.0155 is the "a + b/f² side"; at or above is the "constant-k side". Edge band ±0.002 is graded. The 0.04 anchor is N115 (uncertified by 3%), as disclosed.
- **My prediction is unchanged** (11.06 ± 0.02, a + b/f² side), registered before the review and now against both backtests. Stage A launched.
- **Review of N125 (fresh reviewer, read-only): go with amendments.**
  - **Checks:**
    - Shas match. Arithmetic reproduced: zeros 0.0386 and 0.03901; constant k 6.949 and 3.672; Σλ 31.47; L ≈ −1.0475 (trapezoid, slight overestimate).
    - Target-reached risk ≈ 2% (needs a J0-group local k ≈ 4.4).
    - Void ≈ 2%: balance model c − C0 ≈ −(d − T)·λ_c/1600, exact for N119. Peak 3.7–4.3e−4, ≤ 5.7e−4 with the ×1.34 overshoot. The start offset points the same way and adds nothing.
    - The real cost of the small end margin (d − T ≈ 0.02) is a higher chance of an uncertified collapse.
  - **e57:** the release loop can lift the group. But the gaps start at 0.040 and approach the new floor from above, so they may never pin; e57 then only guards against overshoot. No "stuck" mode exists: a pinned group gap has λ = 0 exactly.
  - **Structure, verified:** moving E1/2 or A2 alone, at fixed c and other gaps, changes dev by ≤ 2e−9 at N119 and at two generic points (dec.py: zero weight to J1).
    - So the group is **one span constraint T1[J2] → T2[J3] plus two flat interior positions**. The three λ are equal by construction.
    - "Partial" is physically the same as "released"; the split is path-dependent (cf. N121).
  - **Mechanism (kktJ, group totals):**
    - At 0.08 / 0.06 / 0.05 / 0.04: 3λ = 1.603 / 1.588 / 1.261 / 0.152. Group dκ_N −4.96 / −1.42 / +2.95 / +12.57. Lever +0.23 / +0.04 / −0.07 / −0.23.
    - With κ′ ≈ −64, the zero crossing is ≈ 0.039. Forced on the floor, λ(0.035) ≈ −0.3 per gap.
  - **Holes:** in-band λ in [−1e−3, −1e−6) had no class; "mean λ" is redundant.
  - **Reviewer's prediction:** released. Span lift ≈ 0.005–0.015, J0 group 6.9–7.1, T1|E 3.6–3.7, L ≈ −1.046 ± 0.004. Priors: released 65%, partial 20% (physically released), near release 5%, touches 3%, rebounds 1%, other 6%.
- **Amendments adopted (all six, before launch).**
  1. **H125 scores the span.** "Released" if the span T1[J2] → T2[J3] exceeds 3·floor + 2e−4 and every in-band group gap has |λ| < 1e−3. The per-gap split and "partial" are descriptive (flatness ≤ 2e−9). The binding classes (touches / near release / rebounds) use the common per-gap λ with the span at 3·floor (within 2e−4).
  2. New class "**marginal sign**": an in-band λ in [−1e−3, −1e−6), descriptive.
  3. e57 rationale corrected: it guards against overshoot. Releases of group labels are logged separately.
  4. c peak band 3.7–5.7e−4; the start offset is in the same direction (no added peak).
  5. Reviewer's mechanism projection registered as descriptive: crossing ≈ 0.039, forced λ(0.035) ≈ −0.3 per gap.
  6. Small end margin (d − T ≈ 0.02) noted as the main uncertified risk. DTARGET −1.07 is kept; −1.06 on the void rerun.
- **My prediction (unchanged):** released. Launched.

## N117 result (`n36_3+_G05_devcm117.json`; relaunched after the container restart): valid, certified KKT minimum, J2 group intact. **H117a: clear** (my "binds" **failed**; the reviewer's "touches or clear" held). **H117b: invariant**, F̄ = **1.689** (as predicted, F ≈ 1.71; the reviewer's 1.74 ± 0.05 held)
- **Run:** −0.185508 → −0.223980 (iteration 294, trust region collapsed at δ 6e−8, last rejects none). max|c − c₀| **2.12e−4** at iteration 10 (valid). No tracking failures.
- **KKT (unrounded labelled copy, GAP 0.05; 2e−4 and 1.5e−4 agree):** 5 active, pg **2.3e−7**, λ_c −2.7407, σ_min 0.0252, rank 6. A KKT minimum, all λ ≥ 0.
  - J2 group T1[J2]|E1/2, E1/2|A2, A2|T2[J3]: **1.1764207** each (equal to 1e−9). E|T2[J1] **1.0566343**. E|E5/2 at the floor with λ 4.5e−9 (weakly active, as in N112).
  - Σλ **4.58590**. At 1e−4 the fit fails (pg 0.034; pin buffer, E|T2[J1] at +1e−4).
- **H117a (three-way):** E1/2|T2 **0.0506885** and G3/2|E1/2 **0.052194**, both > floor + 2e−4 and not binding: "**clear**". G3/2→T2 span − 2f = **0.00288** (0 / 0.0051 / 0.0020 before). No "other face change" (T1|E 0.0808, A1|G3/2 0.0634, T2[J3]|E 0.1034).
- **H117b:** J2 group intact (three binding and equal, no new J3-adjacent binding gap), so scored. dec.py (J 3) row T1[J2]: q_N **0.0156445**, Δ_N **0.15000004** (= 3f to 4e−8), κ′ = ¼csc²(Δ_N/2) = 44.528. F̄ = 1.1764207/(0.0156445 × 44.528) = **1.6888**.
  - In [1.64, 1.84]: "**invariant**". Secondary narrow band [1.68, 1.76]: inside (0.009 from the lower edge).
  - Series 1.751 / 1.725 / **1.689** at 0.08 / 0.06 / 0.05: a slow downward drift (−3.6% over the range), smaller than J0's −20%. Declared not separable from a k ≈ 2 law.
- **Amendment 3 (kktJ JJ 3 NEAR T1[J2], group totals):** diagN **+3.999** (fixed-q term); crossN **−0.268** (reviewer −0.16 ± 0.03: **outside**); restT2 **−0.201** (−0.22 ± 0.05: inside); T1 −0.0007. Reviewer's per-gap 1.21 ± 0.03: **outside** (1.176).
- **H117c (unscored):** per-gap 1.1764, between the trend (1.169) and the mechanism's lower edge (1.18). Local k 0.06 → 0.05: J2 group **1.905**, E|T2[J1] **2.179**. ρ₅ = Σλ(0.05)/Σλ(0.06) = **1.431**.
- **L at c₀:** −0.223980 + (−2.7407)(0.11405808 − 0.11411978) = **−0.223811** (expected ≈ −0.224).
- **Checks:** e49 (`n117_verify.json`, GAP 0.05, CMIN 0.06, serialised; n42.json restored): checks_ok True, retract_move 2.4e−13, min_gap 0.0500000, dev −0.2239799, eig vs e38 c3 1.3e−9, track_ok and band_ok True.
  - J3 ω 2.7887 (N112 2.7678). The nearest other cluster is J2 at 2.6387 (0.150 away): no swap.
- **Reading:**
  - J3's − face holds from 0.08 to 0.05 with the J2-group factor F̄ near 1.7 (drift −3.6%). That is the most stable mechanism amplitude seen so far.
  - The J0-group gaps did not bind; they sit 0.7–2.2e−3 above the floor.
  - The registered term split was partly off: crossN is larger in magnitude than projected, and the per-gap value is 3% below the reviewer's point.
- **Review of N126 (fresh reviewer, read-only): go with amendments.**
  - **Checks:**
    - Shas match. N123's endpoint recomputed from scratch (8 labels, 0.0794786, Σλ 0.95103).
    - Predictions reproduced (0.12419 / 0.14244 / 0.21475). Edges 0.1330 and 0.1749 are geometric midpoints. The lower edge 0.0795 is the 0.05 value (k = 0). In k the edges are 0 / 2.31 / 3.53.
    - Expected L −0.1954 to −0.1967. Start residual (0.020006, 1.5e−4): the "4e−4" was a misprint. Bound 5.0e−4, void impossible.
    - Target reached needs a J2-group λ ≈ 0.77 (< 1%).
  - **Mechanism:**
    - On this face the group's three gaps are the whole span to T2[J3], so Δ_N = 3f exactly. dκ_N/dg 52.2 / 92.5 / 133.05 matches 1/(3f²) to 0.2%. The lever is fixed at +3.
    - **So J1's crash mechanism (a lever sign change, N119) cannot occur here.**
    - diagN's bracket is stable (−3.29 / −3.22 / −3.24) → diagN(0.04) ≈ 0.94. crossN scales as −1.78f → −1.88 ± 0.07.
    - T1 is roughly linear in 1/f. restT2 is falling faster each step. T1 + restT2 has peaked (1.167 / 1.258 / 1.237).
    - Term trends give 0.06–0.16 (centre ≈ 0.12). Fits: quadratic in 1/f 0.166, cubic 0.204, ln–ln quadratic 0.215. Gauge caveat: only dev is invariant.
  - **Face and swap:** risk negligible. The J2–J3 ω margin equals the group span (3·floor + buffer), so it cannot cause a swap on-face.
  - **Hole:** a binding group with λ < 0.01 had no class.
  - **Reviewer's prediction:** 0.125 (68%: 0.08–0.19). Priors: reverses 0.18, f^−2 or slower 0.37, constant k 0.24, still steepening 0.18, other 0.03.
- **Amendments adopted (all eight, before launch).**
  1. Edge description corrected (lower edge = the 0.05 value; k edges 0 / 2.31 / 3.53). Bins unchanged.
  2. Start residual (0.0200, 1.5e−4). Bound 5.0e−4.
  3. Expected L −0.1954 to −0.1967.
  4. Swap clause: on-face, ω_J3 − ω_J2 = 3f + buffer. A swap is meaningful only off-face.
  5. New class "**touches**" (group binding, λ < 0.01), ordered after released and before cross-face.
  6. **Registered mechanism secondaries:** dκ_N/dg 208.6; diagN 0.94 ± 0.04; crossN −1.88 ± 0.08; T1 0.86–0.89; restT2 0.19–0.31. A lever sign change is impossible on this face.
  7. Linear-k secondaries listed: T1|E **0.0963**, J0 group **0.1594** (with constant k 0.1027 / 0.1620).
  8. Reference points for the co-primary: term-trend ≈ 0.12; 1/f fits 0.166 and 0.204.
- **My prediction (unchanged):** constant k (≈ 0.14). Launched with e57.

## N127 (own idea; prospective): does J3's mechanism factor stay invariant, and do the J0-group gaps bind, at gap 0.04? J3 − 0.05 → 0.04, with e57
- **Why.**
  - J3's J2-group factor F̄ = λ/(q_N·¼csc²(Δ_N/2)) is 1.751 / 1.725 / 1.689 at 0.08 / 0.06 / 0.05 (Δ_N = 3f exactly). That is the most stable amplitude in the series (J0's drifts −20%).
  - Is it a near-constant, or a slow linear drift?
  - The J0-group gaps E1/2|T2 and G3/2|E1/2 stayed 0.7–2.2e−3 above the floor at 0.05. Do they bind at 0.04?
  - No J3 run below 0.05 exists.
- **Run.** `N56_GAP=0.04 N36_OBJ=devc N36_DTARGET=-0.30 N36_C0=0.11405808 N36_START=n8_n36_3+_G05_devcm117_14.json N36_SUFFIX=_G04_devcm127 N36_MAXIT=400 python e57_floor_release.py 3 +`.
  - Start sha 35a6e4e21543461425d1f47408023c5a94fa139324a089145a489928ee6e0973. Start c 0.11411978 (6.2e−5 above the series pin).
  - Expected L(0.04) ≈ −0.283 (Σλ(0.04) ≈ 7.2). Start d − T ≈ 0.076. With λ_c ≈ −3, the balance-model c peak is ≈ 1.5–2.5e−4.
  - On a void: one rerun with DTARGET −0.29; a second void is final.
- **Predictions:**
  - q_N extrapolated 0.01572; κ′(3·0.04) = 69.53.
  - J2-group per-gap λ: constant F 1.689 → **1.845**; linear F drift (→ 1.653) → **1.806**; constant k 1.905 → 1.800.
  - E|T2[J1] (constant k 2.18): 1.718.
- **H127b (primary), F̄(0.04) from dec.py row T1[J2] at the endpoint, scored only if the J2 group is intact (three binding, equal to 1e−3 relative, no new J3-adjacent binding gap):**
  - "**invariant**" if F̄ ∈ [1.60, 1.78] (±5% of 1.689).
  - "**drifts down**" < 1.60; "**drifts up**" > 1.78.
  - **Sharp co-primary:** constant F (1.689) against linear drift (1.653), midpoint **1.671**; "graded" within ±0.003.
  - Δ_N − 3f reported (must be within 3e−4).
  - Declared not separable from a k ≈ 2 law.
- **H127a (face, three-way, as N117):** "binds" (E1/2|T2 or G3/2|E1/2 with λ ≥ 0.01); "touches" (at the floor within 2e−4, λ < 0.01); "clear". Plus "other face change" (T1|E, A1|G3/2, T2[J3]|E binding). G3/2→T2 span − 2f reported (0 / 0.0051 / 0.0020 / 0.0029).
- **My predictions:** H127b **invariant**, co-primary **linear drift side** (F̄ ≈ 1.65). H127a **clear**.
- **Secondary:** kktJ JJ 3 NEAR T1[J2] split (diagN, crossN, restT2); E|T2[J1] and its local k; Σλ, ρ₄; L at c₀ (c-corrected).
- **Rules (as N117).** Void if max|c − c₀| > 1e−3. KKT minimum certificate pg < 1e−6, λ ≥ −1e−6; marginal pg is descriptive. A wrong-sign active gap (λ < −1e−3) → "stuck". "Target reached" (dev ≤ −0.30 + 1e−4) → uncertified. e49 at GAP 0.04, serialised, n42.json backup. J3 swap check against N117's J3 ω (2.7887).
- **Frozen (pending review):** e48 b38ab0f6…4255; e32 47f02d67…bd0; e57 fd63fdbf…c1f; labelled KKT copy b03280a4…14fd; kktJ c22ad6a3…1993; dec.py ca3134a6…e311.
- **Review of N127 (fresh reviewer, read-only): go with amendments. The primary is low-information; the sharp co-primary carries the content.**
  - **Checks:**
    - Shas match. F̄ reproduced 1.7508 / 1.7246 / 1.6888 (N107b, N112, N117). Predictions reproduced 1.846 / 1.807 / 1.800; E|T2[J1] 1.718.
    - The start file reproduces N117's KKT and kktJ exactly. Expected L by exact power-law integration: −0.2816.
  - **Void and target:** the start residual is (0.0760, 0.0025), so the code bound is |c − c₀| ≤ 1.9e−3: a void is possible, not excluded by construction. Empirical peaks 4.4e−4 (N112) and 2.1e−4 (N117) → P(void) ≈ 2–3%. Target reached < 1%.
  - **Face:** E1/2|T2 sat 5.1e−3 / 9.7e−4 / 6.9e−4 above the floor, trend ≈ 4e−4 at 0.04. G3/2|E1/2 sat 0 / 1.0e−3 / 2.2e−3 above it (λ 1.5e−9 when at the floor). Priors: binds ≈ 7%, touches ≈ 23%, clear ≈ 70%. E|E5/2 is weakly active (λ ≈ 1e−9) at every step and had no class.
  - **Information:** ¼csc²(Δ/2) = Δ^−2(1 + Δ²/12 + …), so constant F̄ is exactly "λ/q ∝ f^−2" (0.12% correction). F̄ is a local-exponent test with q measured.
    - 1.671 ↔ k_q 1.952; 1.653 ↔ 1.904; ±0.003 ↔ ±0.013 in k.
    - Constant k (1.800) and linear drift (1.806) are one hypothesis; the q extrapolation does not enter scoring.
  - **Reviewer's prediction:** F̄ = 1.645 ± 0.03 (k_q fell 1.947 → 1.885). Primary: invariant 0.86, down 0.12, up 0.02. Co-primary: drift side 0.70, graded 0.08, constant side 0.22. Per-gap ≈ 1.79, E|T2[J1] ≈ 1.72, Σλ ≈ 7.1.
- **Amendments adopted (all eight, before launch).**
  1. **Drift reference named:** 1.653 is the two-point linear extrapolation in f (0.06, 0.05). A three-point linear fit in f gives 1.676 (constant side); linear in 1/f gives 1.651. The k_q translation is registered. Constant k and linear drift are the same hypothesis.
  2. **Δ_N:** F̄ is computed from κ′(Δ_N) and also from κ′(3f). If the two differ by > 0.003, the co-primary is "graded".
  3. F̄ is raw at the endpoint c (as in N117). A Maxwell c-corrected sensitivity is reported.
  4. **E|E5/2:** λ ≥ 0.01 → "other face change" reported, with H127b still scored if the J2 group is intact. λ in [−1e−3, −1e−6) → uncertified.
  5. Expected L −0.2816 to −0.283.
  6. Void: the code bound is 1.9e−3 (not structural), P ≈ 2–3%. Target reached < 1%.
  7. Face priors registered (≈ 7 / 23 / 70%).
  8. Primary declared low-information (P(invariant) ≈ 0.88).
- **My predictions (unchanged):** invariant; drift side (≈ 1.65); clear. Launched with e57.

## N125 result (`n36_1+_G035_devcm125.json`, e57): **"target reached" → uncertified** (dev −1.0700000 = DTARGET at c = c₀; one-sided "steeper than the 8-gap face projection"). H125 not scored. Descriptively the J2-group span **released**, and the level at 0.035 lies **below −1.07**, ≥ 0.023 under the registered 8-face projection (−1.047)
- **Run:** −0.911738 → **−1.070000** (iteration 27, status "bar met", residual 1.2e−11). max|c − c₀| **3.06e−4** at iteration 6 (valid). "E57 releases 1 [4]" (T1[J2]|E1/2).
  - n_pinned per accepted iteration: 0 0 0 0 1 2 6 5 5 5 5 7 … 7 6 7 7 **1 0 0**.
  - dev path: −0.913 → −0.970 (iteration 5) → slow along the face to −0.998 (iteration 21) → −1.0069 → −1.0301 → **−1.0711** → −1.0700.
  - The trust radius was at its cap (0.2) from iteration 21 on: the descent was still steep when the target stopped it.
- **Endpoint (labelled copy, GAP 0.035):** not a KKT point, as expected at a target-reached stop (pg 1.69, λ_c 5.36). Gaps:
  - E1/2|A2 0.0350139; T1[J0]|A1 0.0350215; T1|E 0.0357953; A2|T2[J3] 0.0363642; E1/2|T2 0.0364344; G3/2|E1/2 0.0366505; A1|G3/2 0.0374452.
  - **T1[J2]|E1/2 0.1040481**; E|T2[J1] 0.0826; G3/2|G3/2 0.1500.
  - J2-group span T1[J2] → T2[J3] = 0.1040 + 0.0350 + 0.0364 = **0.1754** > 3·0.035 + 2e−4: released (descriptive; the split is path-dependent, as the review said).
  - The J0-group gaps have also left the floor (0.0350–0.0374), so the endpoint sits strictly inside the feasible set except for two near-floor gaps.
- **Checks:** e49 (`n125_verify.json`, GAP 0.035, CMIN 0.06, serialised; n42.json restored): checks_ok True, retract_move 3.3e−12, min_gap 0.0350139, dev −1.0700000, eig vs e38 c3 1.4e−8, track_ok and band_ok True. **The point is genuine.**
  - J1 ω 0.0359 (N119 0.0848; 0.049 away). The nearest other is J0 at −0.0825 (0.118 away): no swap.
- **Reading:**
  - My predicted release happened, but the release opened a markedly steeper descent: after T1[J2]|E1/2 lifted, the J0-group gaps also came off the floor and dev fell past −1.07 in two steps.
  - The 8-gap face projection (−1.047) and the reviewer's −1.046 ± 0.004 are not the minimum at 0.035; the true minimum is unknown and below −1.07.
  - No rerun was pre-declared for "target reached". The follow-up is a new pre-registered run (N128).

## N128 (follow-up to N125; prospective): where is J1's − minimum at gap 0.035 after the J2-group release? A pinned descent ladder from N125's endpoint, with e57
- **Why.** N125 stopped at its target (−1.07) while descending steeply: the trust radius was at its cap, and the J0-group gaps came off the floor after the J2-group release. Finding the true minimum at 0.035 tells us whether the release only shifts the level slightly or opens a much deeper branch. That bears on whether J1's − level is "unbounded" in a stronger sense than the f^−2 face law.
- **Design (ladder).** Stage s starts from the previous stage's endpoint, at c = c₀ and dev = previous target. Same GAP 0.035, same pin `N36_C0=0.11176961`, e57, N36_MAXIT 400.
  - DTARGETs: **−1.12, −1.20, −1.30, −1.45, −1.65** (suffixes `_G035_devcm128a` … `_G035_devcm128e`).
  - Stage a starts from `n8_n36_1+_G035_devcm125_14.json` (sha 7e25e408dd4e7e2deedcd5bffcd281c15aee70ad2faa48097713b0ebf7418542).
  - The ladder stops at the first stage that does **not** end "target reached". That stage's endpoint is scored.
  - Each stage's start residual is (step, 0), with step 0.05 / 0.08 / 0.10 / 0.15 / 0.20. Balance-model c peaks with λ_c ≈ 5: 1.6–6e−4.
  - On a void: one rerun of that stage with half the step. A second void is final.
- **H128 (primary), the level at the scored stage, at c₀ (c-corrected by λ_c(c₀ − c)), if a certified KKT minimum:**
  - "**shallow**" (−1.12, −1.07].
  - "**moderate**" (−1.30, −1.12].
  - "**deep**" (−1.65, −1.30].
  - "**unbounded within the ladder**" if stage e also ends target reached (≤ −1.65; reported one-sided).
  - If the scored stage ends uncertified, maxit, another wall or a J1 swap, it is reported descriptively with its level as a bound.
- **Secondary:** the active set at the minimum (expected: the J0 group and T1|E, plus whatever replaces the J2 span). Per-group λ, Σλ, λ_c, the J2-group span, e57 releases per stage, J1 ω and the margin to J0.
- **My prediction: moderate** (−1.12 to −1.30). Basis: the last N125 step was −0.041 at the trust-radius cap, with the J0-group gaps still lifting.
- **Rules (as N125).** Void if max|c − c₀| > 1e−3 within a stage. KKT minimum certificate pg < 1e−6, λ ≥ −1e−6; marginal pg is descriptive. A wrong-sign active gap (λ < −1e−3) → "stuck". e49 at GAP 0.035 on the scored endpoint (serialised, n42.json backup).
- **Frozen (pending review):** e48 b38ab0f6…4255; e32 47f02d67…bd0; e57 fd63fdbf…c1f; labelled KKT copy b03280a4…14fd; kktJ c22ad6a3…1993; dec.py ca3134a6…e311.

## N126 result (`n36_2+_G04_devcm126.json`, e57): valid, certified KKT minimum on N111's 8-label face. J2-group per-gap λ **0.16561**: "**constant k**" (local k **3.29**). **My prediction met**; the reviewer's (0.125, "f^−2 or slower") **failed**
- **Run:** −0.184994 → −0.195686 (iteration 101, trust region collapsed, path 0.76, last rejects "no decrease" ×1). max|c − c₀| 3.3e−5 (void impossible). "E57 releases 2 [8, 13]" (A2|T2[J3], A1|G3/2).
- **KKT (unrounded labelled copy, GAP 0.04; 2e−4 and 1.5e−4 agree):** 8 active, pg 1.5e−8, λ_c −1.4128, σ_min 0.0170, rank 9. A KKT minimum, all λ > 0.
  - J2 group **0.1656072** each (equal to 3e−8). J0 group **0.1573994** each. T1|E **0.0985153**. Σλ **1.22493**.
  - All gaps at floor + 1.0e−4 (pin buffer). At 1e−4 the fit fails (pg 0.037), descriptive only.
  - Next gaps G3/2|G3/2 0.1458 and E5/2|G3/2 0.1552.
- **H126:** same face, equal λ, so scored. 0.16561 ∈ [0.1330, 0.1749): "**constant k**", not edge-sensitive. Local k 0.05 → 0.04 = ln(0.1656072/0.0794786)/ln 1.25 = **3.29** (the constant-k edge in k is 2.31–3.53). Series 0.0438 / 0.04296 / 0.04934 / 0.07948 / **0.16561**.
- **Amendment 6 mechanism secondaries (kktJ JJ 2 NEAR T2[J3], J2-group totals):**
  - dκ_N/dg **207.55** (208.6: hit, −0.5%).
  - diagN **1.054** (0.94 ± 0.04: **miss**, high).
  - crossN **−1.713** (−1.88 ± 0.08: **miss**, less negative).
  - T1 **0.854** (0.86–0.89: miss by 0.006).
  - restT2 **0.302** (0.19–0.31: hit).
  - crossN/diagN **−1.625** (−2.38 / −2.35 / −2.13 before): the diag/cross cancellation is now **weakening** step by step and supplied most of this step's growth, with T1 up by 0.185 and restT2 down by 0.266.
- **Secondary:** T1|E 0.09852 (linear k 0.0963, constant k 0.1027; local k 0.89). J0 group 0.15740 (linear k 0.1594, constant k 0.1620; local k **−0.02**: flat).
  - L at c₀: −0.195686 + (−1.4128)(−8.2e−6) = **−0.195674** (expected −0.1954 to −0.1967). ΔL −0.01068 from N123.
- **Checks:** e49 (`n126_verify.json`, GAP 0.04, CMIN 0.06, serialised; n42.json restored): checks_ok True, retract_move 1.7e−14, min_gap 0.0401000, dev −0.1956856, eig vs e38 c3 1.5e−9, track_ok and band_ok True. J2 ω 1.4433, J3 1.5636: margin 0.1203 = 3·0.0401 (on-face, amendment 4).
- **Reading:**
  - J2's J2-coupled group keeps growing steeply (k 2.61 → 3.29). It now carries the largest per-gap multiplier on J2's face, while the J0 group has gone flat and T1|E slowed.
  - The growth is now increasingly from the weakening diag/cross cancellation (ratio −2.13 → −1.63), on top of T1.
  - The lever is fixed at +3 on this face, so no J1-type crash is possible; the group can only keep growing or level off.

## N129 (own idea; prospective): does J2's J2-coupled group keep steepening, and does its diag/cross cancellation break, at gap 0.035? J2 − 0.04 → 0.035, with e57
- **Why.**
  - J2-group per-gap λ: 0.04934 / 0.07948 / 0.16561 at 0.06 / 0.05 / 0.04 (local k 0.48 → 2.61 → 3.29).
  - crossN/diagN for the group (kktJ, gauge-dependent split): −2.38 / −2.35 / −2.13 / −1.63 at 0.08 / 0.06 / 0.05 / 0.04. The cancellation is weakening at an accelerating rate.
  - The lever is fixed at +3 on this face (Δ_N = 3f), so no J1-type crash can occur.
  - Questions: does the steepening continue, and does the ratio cross −1 (N111 amendment 4's "cancellation breaks" criterion)?
  - No J2 run below 0.04 exists.
- **Run.** `N56_GAP=0.035 N36_OBJ=devc N36_DTARGET=-0.21 N36_C0=0.11381180334056562 N36_START=n8_n36_2+_G04_devcm126_14.json N36_SUFFIX=_G035_devcm129 N36_MAXIT=400 python e57_floor_release.py 2 +`.
  - Start sha efdf0206fd49edefe35eebbb0b3b8bbdc3e4b732ff4c58e5eec07ee44577f4fb. Start c 0.11382003 (8.2e−6 above the pin).
  - Expected L(0.035) ≈ −0.2025. The start residual is (0.0143, 3.3e−4), so |c − c₀| < 3.6e−4: a void is impossible by construction.
  - Target reached would need Σλ̄ ≥ 2.9 over the step (one-sided, uncertified).
- **Predictions (J2-group per-gap λ at 0.035, ratio 8/7):** f^−2 **0.2163**; constant k 3.29 **0.2570**; k linear in ln f_mid (→ 3.88) **0.2782**. crossN/diagN linear in f: **−1.37**.
- **H129 (primary), mean J2-group λ (raw, 2e−4), scored on N111's 8-label face with three equal λ (1e−4 relative):**
  - "**reverses**" < 0.1656.
  - "**slows**" [0.1656, 0.2358).
  - "**constant k**" [0.2358, 0.2674).
  - "**still steepening**" ≥ 0.2674.
  - Edges are geometric midpoints of the three models (the lowest edge is the 0.04 value). "Edge-sensitive" within 3e−4.
  - Other classes as N126 (released, touches, cross-face, symmetry-broken, weakly active new gap reported).
- **H129b (co-primary, gauge-dependent, declared):** crossN/diagN of the J2 group at the endpoint (kktJ JJ 2 NEAR T2[J3]):
  - "**cancellation breaks**" > −1.0.
  - "**weakening continues**" [−1.5, −1.0].
  - "**stabilizes**" < −1.5.
- **Secondary:** T1, diagN, crossN, restT2 terms; T1|E and J0 group (J0 flat at 0.157; T1|E k 0.89 → 0.1105); Σλ; L at c₀; dκ_N/dg (= 1/(3f²)·(…); 1/(3·0.035²) = 272).
- **My predictions:** H129 **still steepening**; H129b **weakening continues** (≈ −1.3).
- **Rules (as N126).** KKT minimum certificate pg < 1e−6, λ ≥ −1e−6; marginal pg is descriptive. A wrong-sign active gap (λ < −1e−3) → "stuck". Outcome order as N126. e49 at GAP 0.035, serialised, n42.json backup.
- **Frozen (pending review):** e48 b38ab0f6…4255; e32 47f02d67…bd0; e57 fd63fdbf…c1f; labelled KKT copy b03280a4…14fd; kktJ c22ad6a3…1993; dec.py ca3134a6…e311.
- **N124 stage A result (descriptive, gap 0.035; `n36_0+_G035_devcm124a.json`).**
  - **Run:** −0.879433 → **−1.021417** (iteration 117, trust region collapsed, path 1.41). max|c − c₀| **8.02e−4** at iteration 9: valid, but about twice the reviewer's 3–4e−4 projection. "E57 releases 0".
  - **KKT (labelled copy, GAP 0.035; 2e−4, 1.5e−4 and 1e−4 agree):** four-equal face T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 at **8.127072** each. G3/2|G3/2 at 0.0351 with λ 1e−8 (weakly active, as before). pg 7.8e−8, λ_c 2.2831, σ_min 0.0389. A certified minimum.
  - Next gaps: E1/2|A2 0.0678, E5/2|G3/2 0.0757, T2[J1]|E5/2 0.0919.
  - Descriptive comparison (no scoring at 0.035): a + b/f² 8.110–8.119; constant k 2.023 **8.131**. 8.127 lies on the constant-k side, as in the reviewer's backtests.
  - L at c₀: −1.021417 + 2.2831·(0.11223692 − 0.11218186) = **−1.021291** (a + b/f² envelope −1.0212).
  - Stage B launched as registered. Given stage A's 8.0e−4 peak, the pre-declared void rerun (DTARGET −1.23, `_G03_devcm124r`) may be needed.
- **Correction to the N125 result (from the N128 review).** The cluster at ω −0.0825 named "J0" there is the **unmatched near cluster N (a T1)**; J0 is at −2.48. J1 is the T2 cluster, its nearest rival is J3 at 2.31, and no swap occurred.
- **Review of N128 (fresh reviewer, read-only plus a scratch probe): rework, or go only with amendments 1–3.**
  - **Checks:** shas match.
  - **N125 is real:**
    - dec.py (J 1): J1 is closing on N with E between them. Δ_N = T1|E + E|T2[J1] went 0.1343 → 0.1184. N's diag term went −0.572 → −0.706 (cross −0.480 → −0.503). The change is all in T2; T1 is flat.
    - The single e57 release (T1[J2]|E1/2) was legitimate.
    - Natural wall: Δ_N ≥ 2·floor = 0.070.
  - **Disclosed scratch probe** (not a registered run, not e49-verified):
    - e57 code with WC raised to 400 and a larger initial trust radius, so c stays pinned; target −4; about 30 iterations. Every point passed e32's accept checks.
    - Points (dev / Δ_N / λ_c / pg): N125 end −1.070 / 0.118 / 5.36 / 1.69; −1.111 / 0.114 / 5.50; −1.302 / 0.098 / 6.60; −1.468 / 0.087 / 7.80; −1.612 / 0.089 / 10.6; −1.890 / 0.077 / 13.9; **−1.995 / 0.073 / 15.2 / 3.28** (|c − c₀| 1.2e−4).
    - Descent steepens with depth. The plateaus at −1.612 and −1.889 are pin cycling (pg 2.5–3.1, wrong-sign in-band λ), not minima.
    - A single deep DTARGET with the frozen WC 40 voided (c drift 3.4e−3 within 10 iterations).
  - **Reviewer's projection:** a minimum near Δ_N ≈ 0.070, with T1|E and E|T2[J1] on the floor. **−2.2 (80% [−2.05, −2.6])**, with a deeper tail.
  - **Holes:** bins sit above the projected level; no class for the N→E→J1 span at 2·floor; the void rerun is ambiguous; no bound rule for a crawl stop.
  - **Reviewer's priors on the amended design:** (−2.0, −1.65] 12%; **(−2.3, −2.0] 43%**; (−2.6, −2.3] 22%; ≤ −2.6 10%; uncertified / void / stall 13%. On the original design: "unbounded within ladder" 75%; my registered "moderate" ≈ 3%, effectively refuted by feasible points reachable from the start.
- **Amendments adopted (all six, before launch).**
  1. **Ladder:** rungs every 0.10, DTARGET = −1.20, −1.30, …, −2.60 (15 stages; suffix `_G035_devcm128t<|DTARGET|×100>`, e.g. `_G035_devcm128t120`). Same GAP 0.035, pin 0.11176961, e57, MAXIT 400. Stage 1 starts from N125's endpoint; each later stage from the previous endpoint. The ladder stops at the first stage that does not end "bar met" (target reached), and that stage is scored.
  2. **Bins** (level at c₀, certified minimum):
     - Kept for completeness: (−1.12, −1.07] shallow; (−1.30, −1.12] moderate; (−1.65, −1.30] deep.
     - New: (−2.0, −1.65]; **(−2.3, −2.0]**; (−2.6, −2.3].
     - "Unbounded within ladder": the −2.60 stage also ends target reached.
  3. **Label** corrected (N, not J0). The J0 swap check is replaced by tracking Δ_N, T1|E and E|T2[J1]. **Span class:** the span N → J1 (T1|E + E|T2[J1]) ≤ 2·floor + 2e−4 with in-band |λ| < 1e−3 is reported as "N-span wall"; the per-gap split is descriptive.
  4. **Void handling:** a stage with max|c − c₀| > 1e−3 is a void. It is replaced once by an inserted half rung from the same start (target = start − 0.05, suffix `…h`), after which the ladder continues. A second void anywhere is final, and the deepest valid level is reported as an upper bound.
  5. **Crawl stop** (maxit, or collapse with pg > 1e−5): reported as an upper bound on the minimum, with the labelled-KKT pg and λ.
  6. This probe is disclosed above. The test is prospective only with respect to the certified minimum and its active set; levels down to ≈ −2.0 are known to be feasible.
- **My registered prediction ("moderate") is kept on record** and is very likely wrong given the probe. I add no new prediction after seeing the probe.
- **N128 launch details (before launch).**
  - The ladder runs from a scratch launcher `n128_ladder.sh` (sha 996b6b10caf129472aae71a4985b89abfaab92d338347d5bfc473db1c5f8f283). It only sequences e57 stages and checks each stage's status and max|c − c₀|; it does not modify any frozen code.
  - After an inserted half rung, the voided rung is retried from the half rung's endpoint with suffix `…t<NNN>b`. This makes amendment 4's "the ladder continues" explicit.
  - Log: `runs/E26_tnodes/n128_ladder.log`.
- **Review of N129 (fresh reviewer, read-only): go with amendments.**
  - **Checks:**
    - Shas match. Predictions 0.21630 / 0.25696 / 0.27818. Edges 0.23576 and 0.26736 (k 0 / 2.645 / 3.587). Expected L ≈ −0.2025.
    - Void bound 3.58e−4. Target-reached risk < 0.5%. dκ_N/dg target 272.1.
    - **Misprint:** T1|E local k at 0.04 is 0.913, not 0.89 (also in the N126 result). Projections 0.1113 (constant k) and 0.1089 (linear k).
  - **Gauge:** with the 29-dim kernel metric free, crossN/diagN at 0.04 spans −2.12…−1.37 (condition ≤ 9), and −28…+4.7 (≤ 100) as diagN changes sign. So the ratio is a convention.
    - N_net = diagN + crossN is robust: −0.86…−0.36 at 0.04; its gauge-shiftable part is ≈ 0.004 against ≈ 0.024 per term.
    - With diagN > 0, "ratio > −1" ⇔ "N_net > 0". Only dev = 3λ is exactly invariant.
  - **Term series** (0.08 / 0.06 / 0.05 / 0.04): T1 0.306 / 0.520 / 0.669 / 0.854; restT2 0.861 / 0.738 / 0.568 / 0.302; N_net −1.038 / −1.110 / −0.998 / −0.659.
    - Projections to 0.035: T1 0.96–0.99; restT2 0.06–0.13; N_net −0.42 to −0.24. λ 0.227–0.258 (the term trend under-predicted the last two points by 25–30%; bias-corrected ≈ 0.29).
  - **Face** persists ≈ 98% (next gaps moving away; smallest λ T1|E 0.0985 and rising).
  - **Discrimination:** the constant-k bin does not separate models: quadratic in 1/f 0.257 / 0.2575 / 0.251 (3, 4, 5 points), cubic 0.257, term trend 0.24. Exponential in 1/f gives 0.278; excess over a 0.043 baseline gives 0.296.
  - **Reviewer's prediction:** λ 0.262 ± 0.030. Priors: slows 19%, constant k 38%, still steepening 39%, other 4%. H129b: N_net ≈ −0.33 ± 0.10, ratio ≈ −1.27 → weakening continues (82%).
- **N129 amendments adopted (all seven, before launch).**
  1. **H129b scored on N_net** (min-norm gauge, as registered): "breaks" N_net > 0; "weakening continues" −0.659 < N_net ≤ 0; "stabilizes/reverses" N_net ≤ −0.659. The ratio and its metric spread are descriptive. H129b is declared convention-bound.
  2. H129b is scored only on N111's face; undefined if diagN ≤ 0.
  3. Reference models and backtests registered (quadratic in 1/f 0.251–0.2575, backtests −23% at 0.05 and +0.5% at 0.04; cubic 0.257; term trend 0.24; exponential 0.278; baseline-excess 0.296). A "constant k" outcome does not separate constant k from quadratic in 1/f. Edges in k: 0 / 2.645 / 3.587.
  4. T1|E corrected: local k 0.913; projections 0.1113 / 0.1089.
  5. One scored polishing restart if 1e−6 < pg ≤ 1e−4 (suffix `_G035_devcm129p`, same settings, from the endpoint).
  6. Outcome order in full: other wall → non-KKT collapse (polishing restart if eligible) → maxit → target reached → released → touches → cross-face → marginal sign (in-band λ in [−1e−3, −1e−6), descriptive) → symmetry-broken → H129.
  7. Void bound 3.58e−4; target-reached risk < 0.5%.
- **My predictions (unchanged):** still steepening; weakening continues. N128 and N129 launched.

## N127 result (`n36_3+_G04_devcm127.json`, e57): valid but **uncertified (marginal pg 2.3e−6)**. No polishing restart was pre-declared, so the result is **descriptive only**. Descriptively: F̄ ≈ 1.66 (in the "invariant" band; the co-primary would be "graded" by amendment 2); G3/2|E1/2 **touches**
- **Run:** −0.223980 → −0.280541 (iteration 239, trust region collapsed, path 0.55, last rejects "no decrease" ×1). max|c − c₀| 3.06e−4 at iteration 11 (valid).
  - "E57 releases 171 [7, 11]": repeated release and re-pinning of E|E5/2 and G3/2|E1/2. Pin cycling near two λ ≈ 0 gaps is the likely cause of the slow final convergence.
- **KKT (labelled copy, GAP 0.04; 2e−4 and 1.5e−4 agree):** 6 active, **pg 2.29e−6** (marginal band [1e−6, 1e−5]), λ_c −3.4620, σ_min 0.0267, rank 7.
  - J2 group **1.8074545** each (equal to 3e−9). E|T2[J1] **1.6687322**.
  - E|E5/2 at 0.0401078 with λ −1.4e−9; G3/2|E1/2 at **0.0400353** with λ 1.3e−9 (weakly active).
  - Signs are those of a minimum. At 1e−4 the fit fails (pg 0.52).
- **Descriptive (not scored):**
  - **F̄:** dec.py T1[J2] gives q_N 0.0157008 and Δ_N 0.1202739 (Δ_N − 3f = 2.74e−4, inside 3e−4). F̄(κ′(Δ_N)) = **1.6633**; F̄(κ′(3f)) = 1.6557.
    - Both lie in the "invariant" band [1.60, 1.78] and on the "drift side" of 1.671. They differ by 0.0076 > 0.003, so the co-primary would be "graded" under amendment 2.
    - Mine (≈ 1.65, drift side) and the reviewer's (1.645 ± 0.03) point the same way. F̄ series: 1.751 / 1.725 / 1.689 / ≈ 1.66.
  - **H127a:** G3/2|E1/2 at the floor within 2e−4 with λ < 0.01: "**touches**". E1/2|T2 is clear at 0.0436. My "clear" and the reviewer's "clear ≈ 70%" would both have missed.
  - Local k: J2 group 1.925 (from 0.05); E|T2[J1] 2.048.
  - kktJ group totals: diagN 6.096, crossN −0.438, restT2 −0.235, T1 −0.0006.
  - Σλ 7.0911 (reviewer ≈ 7.1). L at c₀: −0.280541 + (−3.4620)(−4.21e−5) = **−0.280396** (expected −0.2816 to −0.283; 1.2e−3 above).
- **Checks:** e49 (`n127_verify.json`, GAP 0.04, CMIN 0.06, serialised; n42.json restored): checks_ok True, retract_move 5.0e−12, min_gap 0.0400353, dev −0.2805415, eig vs e38 c3 1.3e−8, track_ok and band_ok True. J3 ω 2.8115; nearest J2 at 2.6912 (0.120 = 3f + buffer, on-face).
- **Reading:**
  - J3's − face holds to 0.04, and the mechanism factor keeps drifting slowly down (≈ −1.7% this step).
  - A J0-group gap (G3/2|E1/2) reached the floor with zero multiplier, and the optimizer pin-cycled on it, which left the certificate marginal.
  - Not scored. A polishing restart would be a new pre-registered run.

## N130 (own idea; prospective): does a J0-group gap bind on J3's − face at gap 0.035, and does F̄ keep drifting? J3 − 0.04 → 0.035, with e57
- **Why.**
  - On J3's − face the J0-group gap G3/2|E1/2 sat 0 / 1.0e−3 / 2.2e−3 / **0 (touching, λ ≈ 1e−9)** above the floor at 0.08 / 0.06 / 0.05 / 0.04, and e57 pin-cycled on it (N127).
  - E1/2|T2 sits 3.6e−3 above the floor. G3/2→T2 span − 2f: 0 / 0.0051 / 0.0020 / 0.0029 / 0.0036.
  - Does the face change at 0.035, with G3/2|E1/2 binding with a real multiplier?
  - The J2-group factor F̄ (1.751 / 1.725 / 1.689 / ≈ 1.66, last uncertified) is the slowest-drifting amplitude in the series: does it level off?
  - No J3 run below 0.04 exists.
- **Run.** `N56_GAP=0.035 N36_OBJ=devc N36_DTARGET=-0.335 N36_C0=0.11405808 N36_START=n8_n36_3+_G04_devcm127_14.json N36_SUFFIX=_G035_devcm130 N36_MAXIT=400 python e57_floor_release.py 3 +`.
  - Start sha 204baba9e95637aa911539f939c56d6f501c97f41f86d619704cdd0b4e6eac63 (N127's uncertified endpoint, a feasible start). Start c 4.2e−5 above the pin.
  - Expected L(0.035) ≈ −0.321. Start residual ≈ (0.055, 1.7e−3). Balance c peak ≈ 1.5e−4. The code bound (1.4e−3) is not structural; P(void) ≈ 2%.
  - **One scored polishing restart is pre-declared** if 1e−6 < pg ≤ 1e−4 (same settings, from the endpoint, suffix `_G035_devcm130p`).
  - On a void: one rerun with DTARGET −0.325.
- **H130a (primary, face, three-way, as N117/N127):**
  - "**binds**": G3/2|E1/2 or E1/2|T2 at the floor (within 2e−4) with λ ≥ 0.01.
  - "**touches**": at the floor with |λ| < 0.01.
  - "**clear**": both > floor + 2e−4.
  - Plus "other face change" (T1|E, A1|G3/2, T2[J3]|E or E|E5/2 with λ ≥ 0.01).
  - **My prediction: binds.**
- **H130b (co-primary), F̄(0.035) from dec.py row T1[J2], scored only if the J2 group is intact (three binding, equal to 1e−3 relative):**
  - "**drift continues**" < 1.657.
  - "**levels off**" ≥ 1.657 (1.657 is the midpoint between constant 1.663 and the two-point drift 1.6505).
  - Graded within ±0.003, or if F̄(κ′(Δ_N)) and F̄(κ′(3f)) differ by > 0.003.
  - References: linear fit in f (4 points) 1.657; in 1/f 1.634. Corresponding per-gap λ (q ≈ 0.01573, κ′(0.105) = 90.79): 2.375 / 2.357 / 2.342; constant k 1.92 → 2.337.
  - **My prediction: drift continues.**
- **Secondary:** E|T2[J1] (constant k 2.05 → 2.19); kktJ split; Σλ; L at c₀; e57 release count (pin cycling); J3 ω margin.
- **Rules (as N127, plus the polishing restart).** Void if max|c − c₀| > 1e−3. Certificate pg < 1e−6, λ ≥ −1e−6. A wrong-sign active gap (λ < −1e−3) → "stuck". "Target reached" → uncertified. e49 at GAP 0.035, serialised, n42.json backup.
- **Frozen (pending review):** e48 b38ab0f6…4255; e32 47f02d67…bd0; e57 fd63fdbf…c1f; labelled KKT copy b03280a4…14fd; kktJ c22ad6a3…1993; dec.py ca3134a6…e311.

## N129 result (`n36_2+_G035_devcm129.json`, e57): valid, certified KKT minimum on N111's 8-label face. J2-group per-gap λ **0.25328**: "**constant k**" (local k 3.18). My prediction (still steepening) **failed**; the reviewer's (0.262 ± 0.030, constant-k bin) **met**. **H129b:** N_net **−0.3285**: "**weakening continues**" (mine and the reviewer's −0.33 ± 0.10 both met)
- **Run:** −0.195686 → −0.202409 (iteration 90, trust region collapsed, path 0.50, last rejects "no decrease" ×2). max|c − c₀| 3.6e−5 (void impossible). "E57 releases 4 [6, 13, 14]".
- **KKT (unrounded labelled copy, GAP 0.035; 2e−4 and 1.5e−4 agree):** 8 active, pg **1.1e−8**, λ_c −1.5624, σ_min 0.0159, rank 9. A KKT minimum, all λ > 0.
  - J2 group **0.2532830** each (equal to 2e−8). J0 group **0.1538220** each. T1|E **0.1097115**. Σλ **1.48485**.
  - Pin buffer: gaps at floor + 9.9e−5 to 1.0e−4. At 1e−4 the fit fails (pg 0.038), descriptive only.
  - Next gaps: G3/2|G3/2 0.1481, E5/2|G3/2 0.1562.
- **H129:** same face, equal λ, so scored. 0.25328 ∈ [0.2358, 0.2674): "**constant k**", not edge-sensitive. Local k 0.04 → 0.035 = **3.18** (3.29 before: the steepening has stopped growing). Series 0.04934 / 0.07948 / 0.16561 / **0.25328**.
  - By amendment 3, this does not separate constant k from quadratic in 1/f (0.251–0.2575).
- **H129b (min-norm gauge, convention-bound):** diagN **1.2598** > 0 (defined), crossN **−1.5883**, N_net **−0.3285** ∈ (−0.659, 0]: "**weakening continues**". Ratio −1.261 (descriptive; the reviewer projected −1.27 ± 0.12).
  - Other terms: T1 **0.963** (projected 0.96–0.99: hit); restT2 **0.125** (0.06–0.13: hit); dκ_N/dg 270.81 (272.1: hit, −0.5%).
- **Secondary:** T1|E 0.10971 (amendment 4: constant k 0.1113, linear k 0.1089; local k 0.81). J0 group 0.15382 (local k −0.17: slowly falling).
  - L at c₀: −0.202409 + (−1.5624)(−7.4e−6) = **−0.202398** (expected ≈ −0.2025). ΔL −0.00728.
- **Checks:** e49 (`n129_verify.json`, GAP 0.035, CMIN 0.06, serialised; n42.json restored): checks_ok True, retract_move 7e−16, min_gap 0.0350991, dev −0.2024092, eig vs e38 c3 1.3e−8, track_ok and band_ok True. J2 ω 1.4437, J3 1.5490: margin 0.1053 = 3·0.0351 (on-face).
- **Reading:**
  - J2's J2-coupled group keeps growing at a nearly constant local exponent (3.29 → 3.18). The acceleration of the last two steps has stopped, but the group's multiplier still rose by ×1.53.
  - The registered term projections all landed inside their bands this time. N_net (the gauge-robust net cancellation) halved again, from −0.66 to −0.33; extrapolated, it would cross zero ("cancellation breaks") near 0.03.
  - The J0 group is slowly falling and T1|E keeps slowing.

## N131 (own idea; prospective, sharp): does the J2-group cancellation break (N_net > 0) at gap 0.03? J2 − 0.035 → 0.03, with e57
- **Why.**
  - On J2's − face the gauge-robust net cancellation N_net = diagN + crossN of the J2 group (min-norm gauge; the N129 review showed it is robust to ≈ 0.004 under metric changes, where the separate terms move ≈ 0.024) is −1.038 / −1.110 / −0.998 / −0.659 / −0.3285 at 0.08 / 0.06 / 0.05 / 0.04 / 0.035.
  - Linear in 1/f over the last two points: **+0.112** at 0.03 (zero at f = 0.0311). Quadratic over three: +0.227 (zero at 0.0317).
  - A sign change would mean the T2[J3] diagonal term is no longer cancelled by its cross term: the mechanism that kept J2 flat from 0.10 to 0.06 would be gone.
  - No J2 run below 0.035 exists.
- **Run.** `N56_GAP=0.03 N36_OBJ=devc N36_DTARGET=-0.22 N36_C0=0.11381180334056562 N36_START=n8_n36_2+_G035_devcm129_14.json N36_SUFFIX=_G03_devcm131 N36_MAXIT=400 python e57_floor_release.py 2 +`.
  - Start sha e0fec75d6b5786e7bdd59d1d538d79632df3c1efe00518ae2023011add5053fc. Start c 7.4e−6 above the pin.
  - Expected L(0.03) ≈ −0.211. The start residual is (0.0176, 3.0e−4), so |c − c₀| < 4.4e−4: a void is impossible by construction.
  - Target reached needs Σλ̄ ≥ 3.5 (< 1%).
  - **One scored polishing restart** if 1e−6 < pg ≤ 1e−4 (suffix `_G03_devcm131p`).
- **H131 (primary), N_net of the J2 group at the endpoint (kktJ JJ 2 NEAR T2[J3], registered min-norm gauge), scored on N111's 8-label face with equal λ and diagN > 0:**
  - "**cancellation breaks**" N_net > +0.02.
  - "**at the edge**" |N_net| ≤ 0.02.
  - "**weakening continues**" −0.3285 < N_net < −0.02.
  - "**stalls/reverses**" N_net ≤ −0.3285.
  - Declared convention-bound (gauge), with the ±0.02 edge band covering the ≈ 0.004 gauge spread ×5.
- **H131b (co-primary), J2-group per-gap λ (raw, 2e−4):**
  - "**slows**" < 0.3776 (geometric midpoint of f^−2 0.3447 and constant k 0.4136).
  - "**constant k / quadratic**" [0.3776, 0.4250).
  - "**steepens**" ≥ 0.4250.
  - "Reverses" < 0.2533.
  - References: quadratic in 1/f 0.404 / 0.408 (3, 4 points); k-trend 0.407; constant k 0.4136.
- **My predictions:** H131 **cancellation breaks** (N_net ≈ +0.1); H131b **constant k / quadratic** (≈ 0.41).
- **Secondary:** T1, diagN, crossN, restT2; dκ_N/dg (1/(3·0.03²) = 370); T1|E (k 0.81 → 0.1240); J0 group (k −0.17 → 0.1498); Σλ; L at c₀.
- **Rules (as N129, with its amendments).** Outcome order: other wall → non-KKT collapse (polishing restart if eligible) → maxit → target reached → released → touches → cross-face → marginal sign → symmetry-broken → H131. e49 at GAP 0.03, serialised, n42.json backup.
- **Frozen (pending review):** e48 b38ab0f6…4255; e32 47f02d67…bd0; e57 fd63fdbf…c1f; labelled KKT copy b03280a4…14fd; kktJ c22ad6a3…1993; dec.py ca3134a6…e311.
- **Review of N130 (fresh reviewer, read-only): go with amendments.**
  - **Checks:**
    - Shas match. F̄ fits reproduced (1.6572 linear in f, 1.6343 in 1/f, 1.6506 two-point). Other fits: quadratic 1.642, three-point linear 1.646, log–log 1.647.
    - q·κ′ = 1.4281 gives per-gap 2.375 / 2.366 / 2.357 / 2.334. "2.342" matched no reference.
    - L ≈ −0.3208 checks.
    - c peak: N127's came in pin spikes at about 2× balance, so expect 2–3e−4. Void ≈ 1–2%; target reached ≈ 2–3%.
  - **Face is structurally decided (flatness test):** moving A1, G3/2, E1/2, E5/2 or A2 alone, at fixed c and other gaps, changes dev by ≤ 9e−9 (dec.py: only T clusters carry weight).
    - So A1, G3/2 and E1/2 are free interior positions in the T1[J0] → T2 span (0.386 ≫ 4·0.035), and the λ on G3/2|E1/2, E1/2|T2, A1|G3/2 and E|E5/2 are **exactly zero**.
    - **"Binds" is impossible by construction; my registered prediction fails by construction.** Touches vs clear only reflects where the free levels drift.
  - **Certificate:** pg 2.29e−6 is step-independent (not FD noise). The likely cause is Gauss–Newton with a nonzero residual near the floor. The pin cycling is roundoff in e57's `pred2 ≥ pred − 1e−15` test for flat gaps.
    - P(certified) ≈ 45% on the first pass, ≈ 60% with the restart. DTARGET −0.335 kept.
  - **Grading clause:** at the usual pin buffer (Δ_N − 3f ≈ 2.7e−4), F̄(κ′(Δ_N)) and F̄(κ′(3f)) differ by 0.0086, so the clause would fire ≈ 70% of the time.
  - **Reviewer's prediction:** F̄ 1.648 ± 0.008 (per-gap 2.34–2.35). H130b: drift continues 0.78, levels off 0.12, graded 0.10. H130a: binds < 1%, touches 0.55, clear 0.42, other 0.03. Certified ≈ 0.6.
- **Amendments adopted (all seven, before launch).**
  1. **H130a is rewritten as a structural check:** every gap adjacent only to free levels must show |λ| < 1e−6. "Binds" is possible only if a span between non-free levels closes (T1[J0] → T2 at 4·floor + 4e−4, or E → T1[J0] at 2·floor). Touches/clear is descriptive.
  2. "Other face change" keeps only T1|E and T2[J3]|E. New classes: "E|T2[J1] releases" and "J2 group breaks".
  3. **H130b is scored on F̄(κ′(Δ_N))**; the κ′(3f) grading clause is dropped. Graded only within ±0.003 of 1.657. Δ_N − 3f and F̄(κ′(3f)) are reported descriptively.
  4. Per-gap references corrected (2.375 / 2.366 / 2.357 / 2.334). The 0.04 anchor (N127) is uncertified, as disclosed.
  5. c peak 2–3e−4.
  6. The polishing restart is scored only if it certifies; otherwise descriptive. The void check covers both runs. Releases of free gaps are logged separately as cosmetic.
  7. The G3/2→T2 span − 2f diagnostic is dropped (non-physical). The T1[J0] → T2 span is reported instead.
- **My predictions:** H130a "binds" stands on record and fails by construction. H130b drift continues (unchanged). Launched.
- **Review of N131 (fresh reviewer, read-only): go with amendments.**
  - **Checks:**
    - Shas match. Arithmetic reproduced: N_net +0.1120 / +0.2263 (zeros 0.03113 / 0.03172); λ refs 0.34474 / 0.41363 / mid 0.37762; L ≈ −0.2110; void bound 4.4e−4; target reached < 0.5%.
    - The upper edge 0.4250 is the midpoint of constant k and a 3-point k-linear fit (0.4367, k 3.53).
  - **Gauge correction:** the "≈ 0.004" (N129 review) is |P_null ∇N|, not a spread. The min-norm direction is large (|z₀| ≈ 84).
    - Over 400 random metrics at N129: cond ≤ 9 sd **0.042** (5–95% [−0.399, −0.265]); cond ≤ 100 range [−0.62, −0.11].
    - So ±0.02 is about half a standard deviation. N_net is still ≈ 6× more stable than diagN or crossN alone.
    - A fully invariant J2-group version (reduced Hessian) would take ≈ 3 h: future work.
  - **Identity:** N_net = 3λ − T1 − restT2, with T1 + restT2 = 0.99 ± 0.03. So "breaks" ≈ λ ≳ 0.337, below the f^−2 reference.
  - **Face-level invariant:** P_N = ΔN*/Δg between consecutive certified endpoints is −0.362 / −0.368 / −0.176 / +0.142, already positive between 0.04 and 0.035. It sums all groups, so it is not J2-specific.
  - **Term projections to 0.03:** T1 1.08–1.11; restT2 −0.06 to −0.11; N_net +0.11 / +0.23 / +0.17; λ 0.370 / 0.404 / 0.398.
  - **Reviewer's prediction:** λ 0.40 ± 0.035; N_net +0.21 ± 0.11. H131: breaks 84% (78% with a wider band). H131b: constant k / quadratic 46%, slows 24%, steepens 22%.
- **Amendments adopted (before launch).**
  1. Gauge statement corrected as above.
  2. **H131 edge band widened to ±0.07** (the reviewer's simpler option): "breaks" N_net > +0.07; "at the edge" |N_net| ≤ 0.07; "weakening continues" −0.3285 < N_net < −0.07; "stalls/reverses" ≤ −0.3285.
     - The metric ensemble is reported descriptively (reviewer's script `gauge131.py`, sha d6109450c682b348b82eca105b950ed7ec1a6826571deecd037cb9566049bdd5, cond ≤ 9, 400 metrics, its fixed seed): min-norm point plus 5–95%.
  3. **Disclosed:** N_net = 3λ − T1 − restT2. H131 is close to λ ≳ 0.34. The conditional N_net ≈ 3λ − 0.99 is registered.
  4. Face-level path derivatives P_X (T1, diagN, crossN, restT2, N_net, dev) between N129 and N131 reported as an invariant co-report (descriptive), with the check P_dev ≈ mean Σλ.
  5. **H131b:** 0.4367 reference written in. Bins made exhaustive: "reverses" < 0.2533; "slows" [0.2533, 0.3776); "constant k / quadratic" [0.3776, 0.4250); "steepens" ≥ 0.4250. Edge-sensitive within 3e−4.
- **My predictions (unchanged):** breaks; constant k / quadratic. Launched.

## Interruption note (2026-12-18)
- The container restarted at ≈ 04:05 UTC. That killed **N130** at iteration 170 (δ 3e−8, before DONE; no output files) and **N128 rung t200** at iteration 5. This was not an implementation error.
- Both were restarted unchanged at 10:58 UTC. The old logs are kept as `*_interrupted.log`.
- N130: identical command, from the start.
- N128: `n128_resume.sh` (sha 5480694647a933f6a5b9a0cde73190037bed5e982589f6b51b7bd18cdb60ec43). It is the registered launcher with only three changes: the start file is t190, prevmag is 1.9, and the rung list begins at 200. Rungs t120–t190 all reached their targets with no voids.

## N124 stage B result (`n36_0+_G03_devcm124.json`, e57): valid, certified KKT minimum; face persists. Per-gap λ **11.090610**: "**continues**"; H124c nearest is **constant k** (not graded). My prediction (a + b/f², 11.06 ± 0.02) **failed**; the reviewer's (11.091 ± 0.013) **met**. b = 0.010047: "holds".
- **Run:** −1.021417 → −1.211330 (iteration 128, trust region collapsed, last rejects "no decrease" ×1). DTARGET −1.25 not reached, so this is a stationary endpoint. "E57 releases 0".
  - max|c − c₀| **9.07e−4** at iteration 9 (pin 0.11223692): valid, but near the 1e−3 void line.
- **KKT (unrounded labelled copy, GAP 0.03; 2e−4 / 1.5e−4 / 1e−4 agree):** pg **1.66e−7**, λ_c 2.66296, σ_min 0.0391.
  - Exactly T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2 bind, each at 11.0906101 (equal to 4e−9 relative). G3/2|G3/2 sits at 0.0301 with λ −1.1e−8 (spinor|spinor, does not count). All four face gaps are at 0.0300000.
- **H124a:** persists. **H124b:** 11.0906 ∈ [10.40, 11.75]: continues. Local k: 0.04 → 0.03 = **2.0177**, against the co-primary 2.0155 (+0.002). 0.035 → 0.03 = 2.0169; 0.04 → 0.035 = 2.0187 (k keeps drifting slowly down).
- **H124c:** 11.0906 > midpoint 11.084, so constant k (11.107) is nearest. Its distance from the midpoint is 6.6e−3 > 3e−3, so not graded. a + b/f² (11.06) was 0.031 low.
  - b out of sample = (11.090610 − 6.20682)/(1/0.03² − 1/0.04²) = **0.010047** ∈ [0.00990, 0.01010]: holds. Using the certified 0.035 point instead: 0.010053.
- **L at c₀:** −1.211330 + 2.66296·(6.44e−5) = **−1.211158** (registered −1.2109; +2.6e−4).
- **Checks:** e49 pending (appended below when done).
- **Reading:** J0's four-equal face follows an f^−2 law out to f = 0.03 (T2 spacing 0.12). The local exponent sits just above 2 and drifts down by about 0.002 per step. It is closer to constant k than to the a + b/f² intercept model, which underpredicted.

## N131 result (`n36_2+_G03_devcm131.json`, e57): valid, certified KKT minimum on the same 8-label face. **H131: N_net +0.1980: "breaks"** (min-norm). All 400 cond ≤ 9 metrics give N_net > 0 (p5 0.133). **H131b:** J2 group **0.39938**: "**constant k / quadratic**". My predictions **met** (both). The reviewer's (λ 0.40 ± 0.035; N_net +0.21 ± 0.11) **met**.
- **Run:** −0.202409 → −0.210803 (iteration 100, trust region collapsed, last rejects "no decrease"). max|c − c₀| **7.5e−5** (valid). "E57 releases 7 [6, 7, 8, 14]" (cosmetic: the gaps were re-pinned).
- **KKT (unrounded, GAP 0.03; 2e−4 and 1.5e−4 agree):** 8 active, pg **9.6e−8**, λ_c −1.75342, σ_min 0.0145, rank 9. A KKT minimum, all λ > 0.
  - J2 group T1[J2]|E1/2, E1/2|A2, A2|T2[J3] **0.3993833** each (equal to 2e−8). J0 group **0.1459272** each. T1|E **0.1231155**. Σλ 1.90497.
  - Pin buffer: gaps at floor + 1e−4. At 1e−4 the fit fails (pg 0.050): descriptive.
  - Next gaps: G3/2|G3/2 0.1499, E5/2|G3/2 0.1575.
- **H131b:** 0.39938 ∈ [0.3776, 0.4250): constant k / quadratic, not edge-sensitive.
  - Local k 0.035 → 0.03 = **2.954**. The series 3.29 → 3.18 → 2.95 is now falling.
  - λ series 0.0795 / 0.1656 / 0.2533 / **0.3994** at 0.05 / 0.04 / 0.035 / 0.03.
- **H131 (kktJ JJ 2 NEAR T2[J3], min-norm):**
  - J2 group diagN **+1.6632**, crossN **−1.4652**, N_net **+0.1980** > +0.07: **breaks**. Ratio −0.881 (descriptive).
  - Identity check: 3λ − T1 − restT2 = 1.1981 − 1.0866 + 0.0864 = 0.1979.
  - Other terms: T1 **1.0866** (projected 1.08–1.11: hit); restT2 **−0.0864** (−0.06 to −0.11: hit); dκ_N/dg 368.2.
- **Metric ensemble (reviewer's `gauge131.py`, seed 1, 400 metrics):**
  - cond ≤ 9: N_net min 0.090, p5 0.133, median 0.200, p95 0.270, sd 0.042.
  - cond ≤ 100: min −0.075, p5 0.057, sd 0.090.
  - |P_null ∇N_net| 0.0041. Rerun at N129 reproduces the review: −0.3285, sd 0.042.
- **Face-level path derivatives P_X = ΔX/Δg, N129 → N131 (invariant, descriptive):** dev +1.679 (check: mean Σλ 1.695, −1%); T1 +1.022; diagN +2.472; crossN −1.944; restT2 +0.130; N_net +0.528.
- **Secondary:** J0 group 0.14593 (still slowly falling: local k −0.34). T1|E 0.12312 (local k 0.75).
  - L at c₀: −0.210803 + (−1.75342)(1.01e−5) = **−0.210820** (expected ≈ −0.2110).
- **Checks:** e49 pending (appended below when done).
- **Reading:**
  - The J2-group diag/cross cancellation has broken: N_net went −0.66 → −0.33 → **+0.20** in the min-norm gauge, and it is positive in every metric of the cond ≤ 9 ensemble.
  - The multiplier keeps rising (×1.58), but the local exponent has begun to fall (2.95). By the identity, the break is equivalent to λ ≳ (T1 + restT2)/3 ≈ 0.33.

## N132 (own idea; prospective extrapolation): does J0's f^−2 law hold to gap 0.025, and which law is nearest? J0 − staged 0.03 → 0.0275 → 0.025, with e57
- **Why.** Certified per-gap λ: 6.20682 (uncertified) / 8.127072 / **11.090610** at 0.04 / 0.035 / 0.03. Local k: 2.0187 then 2.0169, drifting down slowly. N124 favoured constant k over the a + b/f² intercept model.
  - Not a reproduction: no J0 run below 0.03 exists.
- **Run (staged; pin `N36_C0=0.11223692`):**
  - Staged because N124 stage B, a single 0.005 step, peaked at max|c − c₀| 9.07e−4, and a 0.005 step at 0.025 carries about 1.4× the L change. Two 0.0025 steps keep each stage near 5–7e−4.
  - Stage A: `N56_GAP=0.0275 N36_OBJ=devc N36_DTARGET=-1.36 N36_C0=0.11223692 N36_START=n8_n36_0+_G03_devcm124_14.json N36_SUFFIX=_G0275_devcm132a N36_MAXIT=400 python e57_floor_release.py 0 +`.
    Start sha 928b9fe0d7eebbac878ba2ee2b86956915ca88a8c1a275dacc8df89551e6f161.
  - Stage B: `N56_GAP=0.025 N36_OBJ=devc N36_DTARGET=-1.51 N36_C0=0.11223692 N36_START=n8_n36_0+_G0275_devcm132a_14.json N36_SUFFIX=_G025_devcm132 N36_MAXIT=400 python e57_floor_release.py 0 +`.
  - Expected L at c₀ (Maxwell integral of 4·(a + b/f²)): **−1.3322** (0.0275) and **−1.4777** (0.025).
  - **On a void at stage A or B:** one rerun of that stage with DTARGET 0.02 closer; a second void is final.
- **Predictions (per-gap λ at 0.025):**
  - k = 2: **15.971**.
  - a + b/f² on the 3 certified-or-last points (b 0.0100532, a −0.07965): **16.006**.
  - Constant local k 2.0169: **16.020**.
  - At 0.0275 (descriptive): a + b/f² 13.214.
- **H132a (face):** "persists" if exactly the four N110 face gaps bind, equal to 1e−4 relative (as H124a). Otherwise "face change": report it, and do not score H132b/c.
- **H132b (f^−2 continues), mean per-gap λ at 0.025 (raw, 2e−4):** "continues" if ∈ [15.40, 16.56] (k 1.8–2.2 over 0.03 → 0.025); "saturating" ≤ 15.40; "steeper" ≥ 16.56.
- **H132c (sharp, nearest of three):** k = 2 15.971 / a + b/f² 16.006 / constant k 16.020. Midpoints 15.988 and 16.013. "Graded" if within 3e−3 of a midpoint.
  - Also k(0.03 → 0.025), reported against 2.0169 (constant), and "k still drifting down" if it is < 2.0169 − 5e−4.
- **My prediction:** persists; continues; **constant k nearest (16.017 ± 0.008)**; k drifting down (≈ 2.015).
- **Rules (as N124).** Void if max|c − c₀| > 1e−3 over accepted iterates (per stage). KKT minimum certificate pg < 1e−6, λ ≥ −1e−6. Scored only if the four face gaps are within 1e−6 of 0.025.
  - "Target reached" (dev ≤ DTARGET + 1e−4) → unscored (the level is not a minimum).
  - Polishing restart `_G025_devcm132p` (same command from the stage-B output) if 1e−6 < pg ≤ 1e−4; scored only if it certifies.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; labelled KKT copy b03280a4…14fd (unrounded scratch copy lab3.py as used for N124/N131).

## N133 (own idea; prospective): after the J2-group cancellation broke, does its local exponent keep falling? J2 − 0.03 → 0.025, with e57
- **Why.** J2-group λ 0.0795 / 0.1656 / 0.2533 / **0.3994** at 0.05 / 0.04 / 0.035 / 0.03. Local k 3.29 → 3.18 → **2.954**, falling after its peak. N_net −0.66 → −0.33 → +0.20 (broke at N131).
  - Does the exponent keep falling toward the J0-like f^−2 (k → 2), or does it level off? Not a reproduction: no J2 run below 0.03 exists.
- **Run:** `N56_GAP=0.025 N36_OBJ=devc N36_DTARGET=-0.23 N36_C0=0.11381180334056562 N36_START=n8_n36_2+_G03_devcm131_14.json N36_SUFFIX=_G025_devcm133 N36_MAXIT=400 python e57_floor_release.py 2 +`.
  - Start sha 91f9bf6cc60d2fff39ea5673af3c2ccf14215aa4521dda7e6e0f5793cac72922.
  - Expected L at c₀ ≈ −0.2216 (Maxwell, mean Σλ ≈ 2.15 over the step). DTARGET is ≈ 0.008 below, as for N129/N131.
  - The single-step c peak was 7.5e−5 at N131, so no staging is needed.
- **H133 (primary), J2-group per-gap λ at 0.025, in bins of local k over 0.03 → 0.025:**
  - "rises" k ≥ 2.954: λ ≥ **0.6844**.
  - "keeps falling" 2.5 ≤ k < 2.954: λ ∈ [0.6300, 0.6844).
  - "falls fast" 2.0 ≤ k < 2.5: λ ∈ [0.5751, 0.6300).
  - "below f^−2" k < 2: λ < 0.5751.
  - Edge-sensitive within 3e−3 of a boundary.
  - Reference points: linear-in-step k (2.72) 0.6558.
- **H133b (face):** "persists" if the same 8 labels bind with equal λ in the J2 group (to 1e−4 relative); otherwise "face change", reported, and H133 not scored.
- **Descriptive:** N_net (min-norm, kktJ JJ 2 NEAR T2[J3]), plus the `gauge131.py` ensemble and P_X path derivatives N131 → N133. The identity N_net = 3λ − T1 − restT2 makes N_net dependent on λ, so it is not scored separately.
  - J0 group and T1|E reported (both slowly falling or slowing).
- **My prediction:** persists; **keeps falling** (k ≈ 2.7, λ 0.656 ± 0.015).
- **Rules (as N131).** Void if max|c − c₀| > 1e−3. KKT minimum certificate pg < 1e−6, λ ≥ −1e−6. "Target reached" → unscored.
  - Polishing restart `_G025_devcm133p` if 1e−6 < pg ≤ 1e−4; scored only if it certifies.
- **Frozen:** as N132; kktJ.py and dec.py as used for N129/N131.
- **e49 checks (serialised, CMIN 0.06; n42.json restored):**
  - N124 stage B (`n124_verify.json`, GAP 0.03): checks_ok True; retract_move 1.9e−14; min_gap 0.0300000; dev −1.2113298; eig vs e38 c3 1.1e−8; track_ok and band_ok True.
  - N131 (`n131_verify.json`, GAP 0.03): checks_ok True; retract_move 1.1e−14; min_gap 0.0300905; dev −0.2108026; eig vs e38 c3 2.0e−8; track_ok and band_ok True.
- **Review of N133 (fresh reviewer, read-only): go with amendments.**
  - **Checks:** edges reproduce, start sha and files match, N131 reproduces.
  - **Expected L:** a per-group power-law projection gives Σλ(0.025) ≈ 2.62, so L ≈ −0.2220. "Target reached" would need mean Σλ ≥ 3.84, which is impossible. Void bound 4.8e−4.
  - **Face:** a change is < 1% likely, and the J0 group cannot release.
  - **"Keeps falling" is nearly predetermined.** All smooth models land in it: a + b/f² 0.6417, k-linear-in-ln f 0.652, k-linear-in-step 0.6566 (k 2.727), quadratic in 1/f 0.660 / 0.666, a + b·f^−p 0.665, log–log quadratic 0.669.
  - **The real alternative is an accelerating drop in k** (−0.46 per step): k ≈ 2.50, λ ≈ 0.630, exactly at the lower edge.
  - **Backtests at 0.03:** a + b/f² 2.7% low; quadratic in 1/f and the k-trend 1–2% high.
  - **Reviewer's prediction:** 0.648 ± 0.014 (k ≈ 2.65). Rises 3%, keeps falling 78%, falls fast 15%, below f^−2 1%, unscored 3%. On co-primary 3, a + b/f² side 55%.
- **Amendments adopted (all six, before launch).**
  1. **Frozen:** the unrounded KKT copy actually used is `lab3.py` sha 1f6ecf42f4e94ab10844cb10f101ba5cb87deed8470279bd8e943381c6177aa3. It is a sed of e54_lab.py b03280a4…14fd, which the earlier entries cite as its parent. Also `gauge131.py` sha d6109450c682b348b82eca105b950ed7ec1a6826571deecd037cb9566049bdd5.
  2. **Edge band:** edges are defined in k on nominal f. Edge-sensitive if |k − edge| < 3e−3, which is about 2e−4 in λ (replacing "3e−3" in λ). k from the actual gaps is reported as descriptive.
  3. **H133c (sharp co-primary, nearest of two):** a + b/f² **0.6417** (an f^−2 approach) vs quadratic in 1/f **0.6600**. Midpoint 0.6508; graded within ±3e−3. Backtests registered as above.
  4. **Expected L** corrected to ≈ −0.2220 (mean Σλ ≈ 2.23). Void bound 4.8e−4.
  5. **H133b classes,** as N131: released, touches, cross-face, a weakly active new gap (not a face change), marginal sign, symmetry-broken.
     - J2-group equality is structural (one span with flat interior gaps), so it is only a sanity check. The J0 group's span and equality are reported descriptively.
  6. **References:** the linear-in-step value is k 2.727, λ 0.6566. The accelerating-drop model (≈ 0.630) is added.
- **My predictions (H133 unchanged):** keeps falling, 0.656 ± 0.015. **H133c:** quadratic side. Launched.
- **Review of N132 (fresh reviewer, read-only): go with amendments.**
  - **Arithmetic:** reproduced. The a + b/f² value is an exact 2-point fit on 0.035 and 0.03; a 3-point least-squares fit gives 16.002.
  - **c peak:** N124 A and B both peaked at about 8–9e−4 at iteration 9, nearly independent of step size. Expect about 8–9e−4 in both stages: the void risk is real, and DTARGET 0.02 closer will do little.
  - **Backtests at 0.04 / 0.035 / 0.03:**
    - Constant k is always high (+0.003 to +0.008). The 2-point a + b/f² is always low (−0.003 to −0.009).
    - Trend fits are within ±0.003: k linear in ln f, λf² linear or quadratic in f.
    - At 0.025 they give 16.005–16.014, which straddles the 16.013 midpoint, so the λ-nearest H132c is near a coin flip.
  - **Bins:** H132b is effectively predetermined (> 99.9%). The k = 2 bin needs k < 2.009: practically impossible.
  - **Precision:** Maxwell c-correction ≈ −2e−3 per point, largely cancelling raw-to-raw (≈ 3e−4). Pin buffer and KKT ≈ 1e−5.
  - **Face:** E1/2|A2 is closing faster each step (0.0728 → 0.0678 → 0.0599 → ≈ 0.049 projected) but stays clear. The face persists with ≈ 95% probability.
  - **Reviewer's prediction:** λ **16.012 ± 0.004**, k 2.0141 ± 0.0014. "k drifting down" ≈ 95%.
- **Amendments adopted (all eight, before launch).**
  1. **H132c is replaced by a k-scored version:** nearest of local k(0.03 → 0.025) on nominal f.
     - Candidates: a + b/f² **2.0121** (λ 16.0057) / trend (λf² linear in f) **2.0145** (16.0128) / constant **2.0168** (16.0195).
     - Midpoints 2.0133 and 2.01565. Graded within 3e−4 in k.
     - The original λ midpoint (16.013) coincides with the trend model; that is why it was replaced. The λ-nearest of the original three is still reported, descriptively.
  2. The a + b/f² fit is relabelled as 2-point; the 3-point value is 16.002.
  3. Expected c peak ≈ 8–9e−4 per stage (N124 A/B), replacing 5–7e−4. The void risk is stated.
  4. **Frozen copies committed:**
     - `experiments/k2/lab3_frozen.py` (sha 1f6ecf42f4e94ab10844cb10f101ba5cb87deed8470279bd8e943381c6177aa3: the unrounded KKT copy actually used, from e54_lab.py b03280a4…14fd).
     - `k2/gauge131_frozen.py` (d6109450…bdd5).
     - Chain launcher `k2/n132_chain_frozen.sh` (sha 764906824fd2dba6bab85e8be84f1df6b027dc088bacf34e4f4547bd47972d6b). It runs stage A, then stage B, each with one void rerun 0.02 closer. It stops on a double void or on target reached at stage A.
  5. **Polishing (if 1e−6 < pg ≤ 1e−4):** `N56_GAP=0.025 N36_OBJ=devc N36_DTARGET=-1.51 N36_C0=0.11223692 N36_START=n8_n36_0+_G025_devcm132_14.json N36_SUFFIX=_G025_devcm132p N36_MAXIT=400 python e57_floor_release.py 0 +`. The void rule applies to it.
  6. **H132a:** G3/2|G3/2 (spinor|spinor, λ ≈ 0) is excluded explicitly. If it binds with |λ| > 1e−4 relative to the face λ, that is a face change. The E1/2|A2 gap is reported.
  7. The c-corrected λ (Maxwell, ≈ −2e−3) is reported next to the raw value. Scoring uses raw.
  8. **Checks actually run:** e49 serialised with the n42 backup (as N124, whose e49 has now passed), and the J0 ω ordering (swap check).
- **My predictions:** persists; continues; H132c (k-scored) **constant** side (my 16.017 ± 0.008 ⇒ k 2.0160; not graded); k drifting down. Launched.

## N134 (own idea; prospective, sharp): J2's J2-coupled group at gap 0.02: which smooth law is nearest? J2 − 0.025 → 0.02, with e57
- **Why.** J2-group λ 0.2533 / 0.3994 / **0.6537** at 0.035 / 0.03 / 0.025 (N133, certified). Local k 3.18 → 2.95 → 2.70, with declines −0.23 and −0.25.
  - At 0.025, a + b/f² was 1.8% low and quadratic in 1/f² 1.0% high; the outcome sat 2.84e−3 above their midpoint (N133, graded).
  - Not a reproduction: no J2 run below 0.025 exists.
- **Run:** `N56_GAP=0.02 N36_OBJ=devc N36_DTARGET=-0.247 N36_C0=0.11381180334056562 N36_START=n8_n36_2+_G025_devcm133_14.json N36_SUFFIX=_G02_devcm134 N36_MAXIT=400 python e57_floor_release.py 2 +`.
  - Start sha f153660357d6bb1f11b0e61d315558bae6fd385b45f50ceb8bcc43f9eb30f3fb. Start c 1.0e−5 above the pin (N133's c peak was 1.9e−5).
  - Expected L at c₀ ≈ −0.2384 (projected Σλ(0.02) ≈ 3.95: J2 3 × 1.13, J0 4 × 0.099, T1|E 0.164; mean Σλ ≈ 3.29 over the step). DTARGET ≈ 0.009 below.
- **References (J2-group per-gap λ at 0.02; k over 0.025 → 0.02 on nominal f, ratio 1.25):**
  - k = 2: 1.0214. Log–log quadratic: 1.1164 (k 2.399). a + b/f², 2-point on 0.03 / 0.025: **1.1218** (k 2.420). Constant decline −0.25: 1.1293 (k 2.45). Quadratic in 1/f: 1.1440 (k 2.508). Quadratic in 1/f², 3-point: **1.1610** (k 2.574). Constant k 2.702: 1.1946.
- **H134 (primary, in bins of k):** "holds/rises" k ≥ 2.702 (λ ≥ 1.1946); "keeps falling" 2.2 ≤ k < 2.702 ([1.0680, 1.1946)); "falls fast" 2.0 ≤ k < 2.2 ([1.0214, 1.0680)); "below f^−2" k < 2.
  - Edge-sensitive if |k − edge| < 3e−3. "Keeps falling" is the likely bin; the sharp test is H134c.
- **H134c (sharp co-primary):** nearest of a + b/f² **1.1218** vs quadratic in 1/f² **1.1610**. Midpoint 1.1414; graded within ±3e−3.
- **H134b (face):** same 8 labels with equal J2-group λ (sanity, structural), classes as N133 amendment 5. The J0 group (0.1297, local k −0.65, falling faster) is reported. Release would need λ → 0 (projected ≈ 0.10).
- **Descriptive:** N_net (min-norm), `gauge131_frozen.py` ensemble, P_X path derivatives N133 → N134, T1|E, Σλ, L at c₀.
- **My prediction:** keeps falling; **λ 1.145 ± 0.020 (k ≈ 2.53)**; H134c **quadratic side** (by the backtest pattern at 0.025, the outcome sits about 2/3 of the way from a + b/f² to quadratic).
- **Rules (as N133).** Void if max|c − c₀| > 1e−3. Certificate pg < 1e−6, λ ≥ −1e−6. "Target reached" → unscored.
  - Polishing restart `_G02_devcm134p` (same command from the endpoint) if 1e−6 < pg ≤ 1e−4; scored only if it certifies.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `k2/lab3_frozen.py` 1f6ecf42…aa3; `k2/gauge131_frozen.py` d6109450…bdd5; kktJ.py and dec.py as used for N131/N133.

## N133 result (`n36_2+_G025_devcm133.json`, e57): valid, certified KKT minimum on the same 8-label face. J2-group λ **0.6536863**, local k **2.702**: "**keeps falling**". My prediction (keeps falling, 0.656 ± 0.015, k ≈ 2.7) **met**; the reviewer's (0.648 ± 0.014) **met**. **H133c: graded** (2.84e−3 above the midpoint, on the quadratic side). My "quadratic side" is therefore not scored as a hit.
- **Run:** −0.210803 → −0.222004 (iteration 125, trust region collapsed, last rejects "no decrease" ×2). max|c − c₀| **1.9e−5** (valid). "E57 releases 1 [7]".
- **KKT (`lab3_frozen.py`, GAP 0.025; 2e−4 and 1.5e−4 agree):** 8 active, pg **2.3e−7**, λ_c −2.00747, σ_min 0.0129, rank 9. A KKT minimum, all λ > 0.
  - J2 group T1[J2]|E1/2, E1/2|A2, A2|T2[J3] **0.6536863** each (equal to 3e−8). J0 group **0.1296551** each. T1|E **0.1398947**. Σλ 2.61957.
  - Gaps at floor + 1e−4, except E1/2|A2 at +2.0e−5 and T1|E at +1e−7. At 1e−4 the fit fails (pg 0.039): descriptive.
  - Next gaps: G3/2|G3/2 0.1530, E5/2|G3/2 0.1590.
- **H133b:** persists (same 8 labels, equal J2-group λ).
- **H133:** k = ln(0.6536863/0.3993833)/ln 1.2 = **2.7024** ∈ [2.5, 2.954): keeps falling. Not edge-sensitive.
  - k series 3.29 → 3.18 → 2.95 → **2.70** (declines −0.11, −0.23, −0.25). From the actual gaps (0.0301 → 0.0251) k is 2.70 within 0.01 (descriptive).
- **H133c:** a + b/f² 0.6417 vs quadratic in 1/f 0.6600, midpoint 0.65085. The outcome 0.65369 is +2.84e−3 from the midpoint, within ±3e−3: **graded**. Errors: a + b/f² −1.8%, quadratic +1.0%.
- **Descriptive (min-norm, kktJ JJ 2 NEAR T2[J3]):**
  - J2 group: diagN 2.4896, crossN −1.4197, **N_net +1.0699** (the reviewer projected ≈ +1.06). T1 1.2302, restT2 −0.3390. Identity 3λ − T1 − restT2 = 1.0699 checks.
  - Ensemble (`gauge131_frozen.py`): cond ≤ 9 N_net 5–95% [0.994, 1.151], sd 0.047; cond ≤ 100 min 0.706. |P_null ∇N_net| 0.0036.
  - P_X, N131 → N133: dev +2.240 (mean Σλ 2.262, −1%); T1 +1.168; diagN +3.062; crossN −1.898; restT2 −0.092; N_net +1.164.
- **Secondary:** J0 group 0.12966 (local k **−0.65**: −0.17, −0.34, −0.65, its fall accelerating). T1|E 0.13989 (k 0.70).
  - L at c₀: −0.222004 + (−2.00747)(−1.00e−5) = **−0.221983** (corrected expectation −0.2220).
- **Checks:** e49 (`n133_verify.json`, GAP 0.025, CMIN 0.06, serialised; n42.json restored): checks_ok True; retract_move 0; min_gap 0.0250001; dev −0.2220036; eig vs e38 c3 9.5e−9; track_ok and band_ok True.
- **Reading:**
  - J2's J2-coupled group multiplier rose ×1.64. Its local exponent falls by a near-constant ≈ 0.25 per step, sitting between the a + b/f² (f^−2 approach) and quadratic-in-1/f extrapolations.
  - The net cancellation term now dominates the identity (N_net ≈ 1.07 of 3λ = 1.96).
  - The J0 group on this face is falling faster each step.
- **Review of N134 (fresh reviewer, read-only): go with amendments.**
  - **Checks:** the N133 endpoint, all references, edges, start sha, guard and file shas reproduce. Simpson expected L ≈ −0.2381. "Target reached" would need mean Σλ ≈ 5: impossible. The pin offset shifts the model values by ≤ 1.2e−3.
  - **Factual error:** the "1.0% high" at 0.025 belongs to quadratic in **1/f** (0.6600). Quadratic in 1/f² was 0.6711, **+2.7%**.
    - Backtest fractions from a + b/f² toward quadratic-1/f²: 0.46 / 0.42 / 0.41 (always the a + b/f² side).
    - As registered, H134c was ≈ 80% decided in advance. The "2/3" came from the 1/f pair (0.79 / 0.70 / 0.66).
  - **Face:** no risk at 0.02. The J0 group's drops roughly double each step, projecting 0.096–0.112. T1|E ≈ 0.161. The J2 span = ω₄ − ω₃ = 3g + 2e−4, shrinking smoothly.
  - **Reviewer's prediction:** λ **1.131 ± 0.010** (k ≈ 2.46). Keeps falling 96%. On the 1/f pair ≈ 50/50.
- **Amendments adopted (all seven, before launch).**
  1. Backtest sentence corrected as above.
  2. **H134c is replaced (the reviewer's preferred option):** nearest of a + b/f² **1.1218** vs quadratic in **1/f** **1.1440**. Midpoint **1.1329**; graded within ±3e−3. Quadratic in 1/f² (1.1610) is a reference only.
  3. **My prediction, recomputed:** the 1/f-pair fraction falls 0.79 → 0.70 → 0.66, projecting ≈ 0.62, so λ ≈ **1.136 ± 0.012**, quadratic-1/f side (k ≈ 2.48). The original 1.145 stays on record above, built on the mislabelled backtest.
  4. **Polishing (if 1e−6 < pg ≤ 1e−4):** `N56_GAP=0.02 N36_OBJ=devc N36_DTARGET=-0.247 N36_C0=0.11381180334056562 N36_START=n8_n36_2+_G02_devcm134_14.json N36_SUFFIX=_G02_devcm134p N36_MAXIT=400 python e57_floor_release.py 2 +`.
  5. **Frozen:** kktJ.py c22ad6a3221af73ffca1525e3ed33c2ff49f92b6a7c6e895b55c94468b591993; dec.py ca3134a6f72adbb3b8b17738330664b4ab0e2ce89d2aba6afcff902c4314e311.
  6. J0 projection 0.096–0.112; expected L ≈ −0.2381.
  7. Gauge `.npy` outputs moved to the ignored `runs/E26_tnodes/gauge/`.
- Launched.

## N130 result (`n36_3+_G035_devcm130.json` and polishing `…130p`, e57): valid but **uncertified**. pg is 2.26e−6, and 1.77e−6 after the pre-declared polishing restart, both in the marginal band. **Not scored.** Descriptively: F̄ **1.6539** (drift side of 1.657, 3.1e−3 below it); the structural check holds (free-level gaps |λ| < 1e−8). My H130a "binds" fails by construction, as recorded.
- **Run (relaunched after the container restart):** −0.280541 → −0.320859 (iteration 171, trust region collapsed). max|c − c₀| **2.54e−4** (valid). "E57 releases 50 [7, 8, 12, 13]": cosmetic pin cycling on the free gaps.
  - Polishing restart `_G035_devcm130p`: 2 iterations, dev change +2e−10, max|c − c₀| 3.5e−5, pg 1.77e−6. No improvement: the endpoint is stationary to the optimizer, so the marginal pg is not a stopping issue.
- **KKT (unrounded, GAP 0.035; 2e−4 and 1.5e−4 agree):** 6 active, λ_c −3.96281, σ_min 0.0227, rank 7.
  - J2 group **2.3476970** each (equal to 3e−9). E|T2[J1] **2.1608733**.
  - G3/2|E1/2 at 0.0351206 with λ 8.8e−9; E1/2|T2 at 0.0351319 with λ 2.8e−9. Σλ 9.20396.
- **Descriptive (not scored):**
  - **H130a (structural):** every gap adjacent only to free levels has |λ| < 1e−8: holds. Touches/clear: G3/2|E1/2 and E1/2|T2 sit at the floor + 1–1.3e−4 with zero λ ("touches"). E|E5/2 0.0352, A1|G3/2 0.0363. No other face change.
  - **H130b:** dec.py T1[J2]: q_N 0.0157250, Δ_N 0.1053000 (Δ_N − 3f = 3.0e−4). F̄(κ′(Δ_N)) = **1.6539** < 1.657: "drift continues" would apply (3.1e−3 below 1.657, just outside the ±3e−3 grading band). F̄(κ′(3f)) 1.6445.
    - Series 1.751 / 1.725 / 1.689 / 1.663 / **1.654** (the last two uncertified). Mine (drift continues) and the reviewer's (1.648 ± 0.008) point the same way.
  - Local k 0.04 → 0.035: J2 group 1.958; E|T2[J1] 1.935 (the registered constant-k 2.05 → 2.19 overshoots).
  - L at c₀: −0.320859 + (−3.96281)(−3.50e−5) = **−0.320720** (expected ≈ −0.3208).
- **Checks:** e49 (`n130_verify.json`, GAP 0.035, CMIN 0.06, serialised; n42.json restored): checks_ok True; retract_move 4.1e−12; min_gap 0.0351000; dev −0.3208591; eig vs e38 c3 4.9e−9; track_ok and band_ok True. J3 ω 2.8226, J2 2.7173: margin 0.1053 = 3·0.0351 (on-face).
- **Reading:**
  - J3's − face holds to 0.035 with a stationary endpoint that does not certify at 1e−6. The marginal pg (≈ 2e−6) recurs at 0.04 and 0.035 and survives polishing, so it looks structural (the reviewer's Gauss–Newton residual explanation), not a stopping artefact.
  - The mechanism factor keeps drifting slowly down (−0.6% this step, smaller than before). The J3-face exponent sits just below 2.

## N135 (own idea; prospective, hysteresis): is J2's − face minimum path-independent? J2 back up 0.025 → 0.03 from N133's endpoint, with e57
- **Why.** The J2 series (N126 → N133) is a single continuation path in decreasing gap. If the face has several nearby local minima, returning to 0.03 from 0.025 could land on a different stationary point than N131 (which came from 0.035).
  - This is a test of uniqueness/path-independence, which the extrapolation series (N133, N134) assumes. It is not a reproduction: the start, the direction and the trajectory differ, and the outcome can fail.
- **Run:** `N56_GAP=0.03 N36_OBJ=devc N36_DTARGET=-0.22 N36_C0=0.11381180334056562 N36_START=n8_n36_2+_G025_devcm133_14.json N36_SUFFIX=_G03_devcm135up N36_MAXIT=400 python e57_floor_release.py 2 +`.
  - Same settings as N131 except the start (N133's endpoint, feasible at 0.03 since its gaps are ≥ 0.025… **no**: gaps at 0.025 < 0.03 are infeasible for the 0.03 floor).
  - e57/e48 must first restore feasibility: it raises gaps to the floor via its pin/retraction step. If the preflight rejects the infeasible start, the run is void (implementation-limited), reported as such, and no claim is made.
- **H135 (primary):** "path-independent" if the endpoint matches N131 within |Δdev| ≤ 1e−6 (c-corrected to c₀), |ΔλJ2| ≤ 1e−5, same 8 active labels. "Different stationary point" if |Δdev| > 1e−5 or the active set differs. Between: "near".
  - Certified required (pg < 1e−6); polishing restart `_G03_devcm135upp` if 1e−6 < pg ≤ 1e−4.
- **My prediction:** path-independent (the J2 face is a single smooth branch; N131's KKT is non-degenerate, σ_min 0.0145).
- **Rules:** void if max|c − c₀| > 1e−3; void (implementation-limited) if the start is rejected as infeasible. "Target reached" → unscored.
- **Frozen:** as N134.
- **Review of N135 (fresh reviewer, read-only): no-go as written.**
  - A scratch dry run with the frozen code unmodified (only `N8.OUT` redirected): the retraction (`lm_combined` with the U1 gap penalties) moves the infeasible start by a_move 0.173. **Preflight (a) (a_move ≤ 1e−10) fails.** The outcome is a deterministic void.
  - A staged upward path fails the same way, so climbing back up the floor is impossible with the frozen code.
  - Both endpoints are non-degenerate KKT points on the same 8 labels, so the outcome would be predetermined anyway (a reproducibility check). The thresholds were also too tight for the varying pin buffers.
  - The reviewer proposed a feasible replacement (N126 at 0.04 → 0.03 in one step), but disclosed that it too is a predetermined robustness check.
- **Decision: N135 is withdrawn and not launched.** The replacement is declined because it is a reproduction-type check, which the standing steering excludes.
  - A real upward hysteresis test would need a separately frozen and reviewed feasibility-restoration script (future work).
  - My registered prediction (path-independent) is moot.

## N136 (own idea; prospective): does the J0 group on J2's − face release by gap 0.015? J2 − 0.025 → 0.015 in one step from N133, with e57
- **Why.** On J2's face the J0-group multiplier is falling faster each step: 0.1538 / 0.1459 / **0.1297** at 0.035 / 0.03 / 0.025 (drops −0.0079, −0.0163, roughly doubling). Doubling drops would give ≈ 0.097 at 0.02 and ≈ 0.031 at 0.015: still bound but near release.
  - Does the four-gap J0 group (T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2) stay bound, or does the face change? This is independent of N134 (0.02), which runs from the same start along another path.
  - Not a reproduction: no J2 run below 0.02 exists.
- **Run:** `N56_GAP=0.015 N36_OBJ=devc N36_DTARGET=-0.275 N36_C0=0.11381180334056562 N36_START=n8_n36_2+_G025_devcm133_14.json N36_SUFFIX=_G015_devcm136 N36_MAXIT=400 python e57_floor_release.py 2 +`.
  - Start sha f153660357d6bb1f11b0e61d315558bae6fd385b45f50ceb8bcc43f9eb30f3fb.
  - Expected L at c₀ ≈ −0.264 (Simpson over Σλ 2.62 / ≈ 3.95 / ≈ 6.76 at 0.025 / 0.02 / 0.015). DTARGET ≈ 0.011 below.
  - J2-face c peaks have been ≤ 7.5e−5, so a 0.01 step is expected valid.
- **H136a (primary, J0 group at 0.015):**
  - "**bound**": all four J0-group gaps within floor + 2e−4 with λ ≥ 0.01 each.
  - "**weak**": all four at the floor, 0 ≤ λ < 0.01.
  - "**released**": at least one J0-group gap > floor + 2e−4. Report which, and the new J0-group structure.
  - "Other face change" (a new binding label with λ ≥ 0.01, or J2-group change): reported; H136b then not scored.
  - **My prediction: bound, λ_J0 ≈ 0.03 ± 0.03** (low confidence: P(bound) ≈ 55%).
- **H136b (co-primary, J2-group per-gap λ, mean k over 0.025 → 0.015 on nominal f, ratio 5/3):** "holds" k ≥ 2.70 (λ ≥ 2.596); "keeps falling" 2.2 ≤ k < 2.70 ([2.011, 2.596)); "approaches f^−2" 2.0 ≤ k < 2.2 ([1.816, 2.011)); "below f^−2" k < 2. Edge-sensitive within 3e−3 in k.
  - **My prediction: keeps falling, k ≈ 2.33 (λ ≈ 2.15).**
- **Descriptive:** N_net (min-norm), ensemble, T1|E, Σλ, L at c₀; once N134 is done, comparison of N136 with the 0.02 point (two-step consistency of the k drift).
- **Rules (as N133/N134).** Void if max|c − c₀| > 1e−3; one rerun with DTARGET −0.265 on a void. Certificate pg < 1e−6, λ ≥ −1e−6. "Target reached" → unscored.
  - Polishing restart `_G015_devcm136p` (same settings from the endpoint) if 1e−6 < pg ≤ 1e−4; scored only if it certifies.
- **Frozen:** as N134 (e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; lab3_frozen 1f6ecf42…aa3; gauge131_frozen d6109450…bdd5; kktJ c22ad6a3…1993; dec.py ca3134a6…e311).
- **Review of N136 (fresh reviewer, read-only): go with amendments.**
  - **Feasibility:** the frozen retract at GAP 0.015 on the N133 start gives a_move 0.0 (preflight passes). The e57 asserts pass, and MAXIT 400 suffices (N126's 0.01 step took 101 iterations).
  - **Void bound:** ‖r₀‖ ≈ 0.053 gives |c − c₀| < 1.32e−3, so a void is not impossible by construction. N134's running log shows 6.5e−5.
  - **Arithmetic:** edges and the Simpson L −0.26397 reproduce. "Target reached" would need mean Σλ ≥ 5.29 (< 1%).
  - **Structure:** the J0 group is one span T1[J0] → T2 with free interior levels A1, G3/2, E1/2 (equal λ to 6e−8). Any single gap opening forces all four λ to 0, so "release" means the span excess S − 4g opening.
  - **Not predetermined, not a reproduction of N134.**
    - J0 projections at 0.015 straddle zero: quad in 1/f 0.004, cubic in 1/f 0.027, drops ×2.06 0.027, linear in λ_J2 0.035, quad in λ_J2 −0.029, quad in g 0.072. Backtests at 0.025: −0.0008 / +0.0012 / — / — / — / +0.0041.
    - J2 projections: log–log quadratic 1.994 (k 2.18), a + b/f² 2.133, constant k-decline 2.126, quad in 1/f 2.251.
  - **Reviewer's predictions:** J0 0.015 ± 0.03 (bound 45%, weak or at threshold 15%, released 35%, unscored 5%). J2 2.17 ± 0.07 (keeps falling 80%, approaches f^−2 13%).
- **Amendments adopted (all eight, before launch; N134's result not yet read).**
  1. **H136a is defined on the span S = ω(T2) − ω(T1[J0]):**
     - "Released" if S − 4g > 8e−4, or λ_J0 = 0 at the certificate.
     - "At threshold" if all four gaps are at the floor with |λ_J0| < 1e−4.
     - "Weak" for 1e−4 ≤ λ < 0.01; "bound" for λ ≥ 0.01.
     - S − 4g and which end gap opened are reported.
  2. If the only certificate failure is λ_J0 < −1e−6, the polishing restart runs. If it still fails: "release indicated, uncertified".
  3. A J0 release (or weak or at threshold) is not an "other face change", so H136b is still scored.
  4. **The void rerun is replaced** by a pre-declared stage from N134's endpoint: `N56_GAP=0.015 … N36_DTARGET=-0.272 … N36_START=n8_n36_2+_G02_devcm134_14.json N36_SUFFIX=_G015_devcm136s`, other settings as N136.
  5. c-peak bound 1.32e−3 (not structural); N134 peak ≥ 6.5e−5.
  6. J0 and J2 reference models with their backtests registered, as above.
  7. Scoring is by label only: in N134 the unmatched T1 crossed ω = 0 at iteration 23, which shifts the e57/kktJ gap indices.
  8. Bins frozen now, before N134's result is read.
- **My predictions (unchanged):** H136a bound (λ_J0 ≈ 0.03); H136b keeps falling (k ≈ 2.33). Launched.

## Interruption note 2 (2026-12-18, ≈ 12:45 UTC)
- A second container restart killed four runs before any output files were written: N134 (iteration 176), N136 (iteration 53), N132 stage B (iteration 139), N128 rung t200 (iteration 17). This was not an implementation error.
- **Restarted at 12:46 UTC, unchanged.** Old logs are kept as `*_interrupted2.log`.
  - N134 and N136: identical commands.
  - N128: the same `n128_resume.sh` from t190.
  - N132: stage B only, from the existing stage-A output. `n132_resumeB.sh` (sha 58f47c083955a2d6fd1a5c5fe70d1b4109f49403b4c35b062367659f142416c0) is the frozen chain with the stage-A lines replaced by "A=_G0275_devcm132a".
- Stage A (valid, max|c − c₀| 8.87e−4, dev −1.332358) is kept and will be scored descriptively with stage B.
- No outputs were read between the launch and the restart.

## N132 result (`n36_0+_G025_devcm132.json`, e57; stage A `…G0275_devcm132a`): valid, certified KKT minimum; face persists. Per-gap λ **16.011774**, local k **2.01416**: H132c nearest is the **trend** model (2.0145), not graded. My prediction (constant side) **failed**; the reviewer's (16.012 ± 0.004, k 2.0141 ± 0.0014) **met**. "k drifting down" **met**.
- **Stage A (0.0275):** −1.211330 → −1.332358 (trust region collapsed). max|c − c₀| 8.87e−4 (valid). pg 2.09e−6 (uncertified, descriptive). λ 13.215425 (registered a + b/f² 13.214).
- **Stage B (0.025, relaunched after the second restart):** −1.332358 → −1.477870 (iteration 140, trust region collapsed, last rejects "no decrease" ×2). "E57 releases 0".
  - max|c − c₀| **9.63e−4** (valid, 3.7e−5 inside the void line). The peak series is 8.0 / 9.07 / 8.87 / 9.63e−4.
- **KKT (`lab3_frozen.py`, GAP 0.025; 2e−4 / 1.5e−4 / 1e−4 agree):** pg **2.1e−7**, λ_c 3.19665, σ_min 0.0393, rank 6.
  - Exactly the four face gaps bind, at **16.0117744** each (equal to 1e−9 relative). G3/2|G3/2 at 0.0250722 with λ 4.6e−9 (spinor|spinor, excluded).
  - E1/2|A2 at **0.0443** (series 0.0728 / 0.0678 / 0.0599 / 0.0443: closing faster than the registered ≈ 0.049).
- **H132a:** persists. **H132b:** 16.0118 ∈ [15.40, 16.56]: continues.
- **H132c (k-scored):** k(0.03 → 0.025) = ln(16.011774/11.090610)/ln 1.2 = **2.01416**. Midpoints 2.0133 / 2.01565, so the trend model (2.0145) is nearest. 8.6e−4 from the lower midpoint: not graded.
  - Descriptively, the original λ-nearest is constant k (16.020): |Δ| 0.0078 vs a + b/f² 0.0062, so a + b/f² is λ-nearest.
  - k series 2.0187 / 2.0169 / **2.0142**: still drifting down, now by 0.0027 per step. Half-steps 0.03 → 0.0275 → 0.025: 2.0145 / 2.0138.
  - b = (16.011774 − 11.090610)/(1/0.025² − 1/0.03²) = 0.010066.
- **c-corrected λ (Maxwell, approximate):** ∂λ_gap/∂c ≈ ¼·∂λ_c/∂f ≈ ¼·(−106.7) = −26.7. Δc = c₀ − c = +6.42e−5, so λ(c₀) ≈ 16.0118 − 0.0017 = **16.0101**.
- **L at c₀:** −1.477870 + 3.19665·(6.42e−5) = **−1.477664** (registered −1.4777).
- **Checks:** e49 (`n132_verify.json`, GAP 0.025, CMIN 0.06, serialised; n42.json restored): checks_ok True; retract_move 3.2e−14; min_gap 0.0250000; dev −1.4778696; eig vs e38 c3 1.4e−8; track_ok and band_ok True.
  - J0 ω ordering unchanged (−2.7637 / 0.8750 / 1.7982 / 2.2307; N124 −2.7585 / 0.8732 / 1.7848 / 2.2246): no swap.
- **Reading:** J0's four-equal face follows f^−2 out to f = 0.025 (T2 spacing 0.10). λf² rises linearly in f toward 0.0100 (0.009931 / 0.009956 / 0.009982 / 0.010007). A linear-in-f trend for λf² predicted the outcome to 3e−4 in k; the two simpler laws bracket it.

## N137 (own idea; prospective, sharp): does the λf²-linear trend keep predicting J0 at gap 0.02? J0 − 0.025 → 0.02, with e57
- **Why.** λf² = 0.009931 / 0.009956 / 0.009982 / 0.010007 at 0.04 / 0.035 / 0.03 / 0.025, linear in f. The trend model predicted N132's k to 3e−4. At 0.02 the three laws separate by 0.002–0.003 in k.
  - Not a reproduction: no J0 run below 0.025 exists.
- **Run (single stage; pin `N36_C0=0.11223692`):** `N56_GAP=0.02 N36_OBJ=devc N36_DTARGET=-1.92 N36_C0=0.11223692 N36_START=n8_n36_0+_G025_devcm132_14.json N36_SUFFIX=_G02_devcm137 N36_MAXIT=400 python e57_floor_release.py 0 +`.
  - Start sha 4231b808eae2b17f0d6684228308cebc1ff723c29d24f52dd5b9a551a1335973. Expected L at c₀ ≈ −1.8784 (Maxwell integral of 4·(a + b/f²)).
  - **Void risk is high:** per-stage c peaks were 8.0 / 9.07 / 8.87 / 9.63e−4, nearly independent of step size. On a void: one rerun with the pin moved to the start c (`N36_C0=0.11217273`), with L corrected back to 0.11223692 by λ_c. The void rule is then measured from the new pin. A second void is final.
- **References (per-gap λ at 0.02; k over 0.025 → 0.02 on nominal f, ratio 1.25):**
  - k = 2: 25.0184.
  - a + b/f² (2-point 0.03 / 0.025): **25.0712** (k 2.00945).
  - λf² linear in f (2/3/4 points): **25.0829** (k 2.01154; range 25.0817–25.0830).
  - Constant k 2.0142: **25.0978**.
- **H137a (face):** as H132a (four face gaps bind equal to 1e−4 relative; G3/2|G3/2 excluded unless |λ| > 1e−4 relative). E1/2|A2 (0.0443, closing faster) is reported. If it binds with λ ≥ 0.01 relative, that is a face change: report, and do not score H137c.
- **H137c (sharp, nearest of three in k):** a + b/f² 2.00945 / trend 2.01154 / constant 2.0142. Midpoints **2.01050** and **2.01287**. Graded within 3e−4 in k.
- **My prediction:** persists; **trend nearest (λ 25.083 ± 0.004, k 2.0115)**.
- **Rules (as N132).** Void if max|c − c₀| > 1e−3. Certificate pg < 1e−6. Face gaps within 1e−6 of 0.02. "Target reached" → unscored.
  - Polishing restart `_G02_devcm137p` from the endpoint if 1e−6 < pg ≤ 1e−4; scored only if it certifies.
  - e49 serialised with the n42 backup; J0 ω swap check.
- **Frozen:** as N132 (`k2/lab3_frozen.py` 1f6ecf42…aa3; e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0).

## N134 result (`n36_2+_G02_devcm134.json`, e57; relaunched after the second restart): valid, certified KKT minimum on the same 8-label face. J2-group λ **1.1120676**, k(0.025 → 0.02) **2.381**: "**keeps falling**". **H134c: a + b/f² side, decisively** (the outcome is 0.0097 *below* a + b/f²). My predictions (1.145, revised 1.136, quadratic side) **failed**; the reviewer's 1.131 ± 0.010 **failed** (−1.9σ); the bin predictions (keeps falling) were met.
- **Run:** −0.222004 → −0.237869 (iteration 183, trust region collapsed, last rejects "no decrease" ×2). max|c − c₀| **6.5e−5** (valid). "E57 releases 13 [5, 7, 8, 11, 13]" (cosmetic).
  - The unmatched T1 crossed ω = 0 during the run, which shifts the gap indices by one. Scoring is by label (amendment 7 of N136).
- **KKT (`lab3_frozen.py`, GAP 0.02; 2e−4 and 1.5e−4 agree):** 8 active, pg **3.1e−7**, λ_c −2.35084, σ_min 0.0110, rank 9. A KKT minimum, all λ > 0.
  - J2 group T1[J2]|E1/2, E1/2|A2, A2|T2[J3] **1.1120676** each (equal to 1e−9). J0 group **0.0949260** each. T1|E **0.1621591**. Σλ 3.87807.
  - Pin buffer +1e−4 (G3/2|E1/2 at +3e−7). At 1e−4 the fit fails (pg 0.060): descriptive.
  - Next gaps: G3/2|G3/2 0.1545, E5/2|G3/2 0.1607.
- **H134b:** persists. **H134:** k = ln(1.1120676/0.6536863)/ln 1.25 = **2.3812** ∈ [2.2, 2.702): keeps falling, not edge-sensitive.
- **H134c (amended):** a + b/f² 1.1218 vs quadratic in 1/f 1.1440, midpoint 1.1329. The outcome 1.1121 is 0.0208 below the midpoint: **a + b/f² side**, not graded.
  - It also lies below every registered smooth reference except k = 2 (1.0214): log–log quadratic 1.1164, constant decline 1.1293.
  - The exponent's decline accelerated: k 2.954 → 2.702 → **2.381** (the last over ratio 1.25).
- **Descriptive (min-norm, kktJ JJ 2 NEAR T2[J3], label-matched):**
  - J2 group: diagN 4.2412, crossN −1.6809, **N_net +2.5603**. T1 1.4108, restT2 −0.6350. Identity 3λ − T1 − restT2 = 2.5604 checks.
  - **Ensemble:** `gauge131_frozen.py` hardcodes the J2 group as gap indices (6, 7, 8), which is wrong here after the index shift; its output, dev 2.2241 ≠ 3λ, is discarded.
    - Rerun with a scratch copy changed only to (5, 6, 7) and to save into runs/ (sha ed2aa98f1566f9c45eff9d6e9e946f8bf91b4b418986f75164f10690b048706a; disclosed deviation). Min-norm dev 3.3362 = 3λ (check).
    - cond ≤ 9: N_net 5–95% [2.486, 2.646], sd 0.049. cond ≤ 100: min 2.237. |P_null ∇N_net| 0.0030.
  - **P_X, N133 → N134:** dev +3.173 (mean Σλ 3.249, −2.3%); T1 +1.316; diagN +4.018; crossN −1.792; restT2 −0.368; N_net +2.226.
- **Secondary:** J0 group **0.09493** (the N136 reviewer projected 0.096–0.112; its drop −0.0347, ×2.13 the previous one; local k −1.40). T1|E 0.16216 (k 0.66).
  - L at c₀: −0.237869 + (−2.35084)(−1.34e−5) = **−0.237837** (expected −0.2381 to −0.2384).
- **Checks:** e49 (`n134_verify.json`, GAP 0.02, CMIN 0.06, serialised; n42.json restored): checks_ok True; retract_move 3.1e−14; min_gap 0.0200003; dev −0.2378686; eig vs e38 c3 3.4e−9; track_ok and band_ok True.
- **Reading:**
  - The J2-group exponent fell faster than every smooth extrapolation predicted. The multiplier rose ×1.70 over a 1.25 ratio (k 2.38), below even the a + b/f² approach to f^−2.
  - The J0 group on the same face is falling faster each step (its drops doubling), consistent with a release near 0.015, which is N136's question.
- **Review of N137 (fresh reviewer, read-only): go with amendments.**
  - **Arithmetic:** all shas and references reproduce (constant k 25.0976 unrounded). L at c₀ −1.87843.
  - **Void:** the c drift happens during the face slide with the trust radius at its cap (iterations 7–13). DTARGET has no real effect on the peak.
    - The peak rises as f falls (≈ 1.03e−3 projected at 0.02), and the slide is ≈ 3× longer. First-run void ≈ 55–65%.
    - The ‖r₀‖/40 bound is rigorous (e32 accepts only strict decreases), but here it is 1.07e−2.
  - **The pin-move fallback is invalid:**
    - The excursion is measured from the pin, so the rerun is correlated with the first run.
    - It leaves the endpoint ≈ 1.7e−4 below c₀, biasing raw k by ≈ +8.6e−4 toward constant k.
  - **Precision:** DTARGET −1.92 would leave the endpoint ≈ 1.04e−4 below c₀, biasing raw k by +2.6 to +3.6e−4 (as large as the graded band). DTARGET **−1.904** matches N132's endpoint bias (net < 3e−5).
  - **Face:** E1/2|A2 margin 0.0328 / 0.0328 / 0.0299 / 0.0253 / 0.0193. Quadratic fits touch at f = 0.0187–0.0197; a cubic at 0.0204. **P(binds) ≈ 30%.**
  - **Reviewer's prediction:** k 2.0112 ± 0.0009 (λ 25.081 ± 0.005). Conditional on scoring: trend 62%, a + b/f² 25%, constant 13%; graded ≈ 25%. Face persists ≈ 70%.
- **Amendments adopted (all six, before launch).**
  1. DTARGET **−1.904**.
  2. **Void handling:** the pin-move fallback is withdrawn. On a void, one scored restart `_G02_devcm137r` from the voided endpoint, same pin and DTARGET. Its ‖r₀‖ ≈ 0.026 guarantees |c − c₀| < 6.5e−4 (strict-decrease bound); the void rule applies to it.
     - Chain launcher `k2/n137_chain_frozen.sh` (sha 27dc5d5dc04e3db0e4cd3ebf3fe2c4c426636a6951fa860d8fe3dcf8272602d6).
  3. Maxwell-corrected k (∂λ/∂c ≈ ¼·∂λ_c/∂f; λ_c·f ≈ 0.0799, ≈ −50 at 0.02) reported beside raw k. If the two fall in different bins, H137c is graded.
  4. Void risk restated: first run ≈ 60%; final ≈ 0 after amendment 2.
  5. If E1/2|A2 binds with relative λ in (1e−6, 0.01): graded. ≥ 0.01: face change.
  6. **Conditional follow-up, not scored in N137:** a run at 0.0225 if the face changes. Models there: 2.01056 / 2.01226 / 2.01416.
- **My predictions (unchanged):** persists; trend nearest (k 2.0115). Launched.

## N138 (own idea; prospective): on J2's − face at gap 0.0175, how far has the J0 group fallen, and does the J2 exponent keep dropping? J2 − 0.02 → 0.0175, from N134, with e57
- **Why.** On J2's face the J0-group multiplier falls with roughly doubling drops (0.1538 / 0.1459 / 0.1297 / **0.0949** at 0.035 / 0.03 / 0.025 / 0.02). Meanwhile the J2-group exponent falls faster than every smooth law (k 2.95 / 2.70 / 2.38).
  - N136 (running, 0.025 → 0.015 directly) asks whether the J0 group has released by 0.015. N138 adds the intermediate point on a different path (from N134), so the approach to release can be mapped.
  - Not a reproduction: no J2 run at 0.0175 exists. The bins below are frozen before N136's result is read.
- **Run:** `N56_GAP=0.0175 N36_OBJ=devc N36_DTARGET=-0.256 N36_C0=0.11381180334056562 N36_START=n8_n36_2+_G02_devcm134_14.json N36_SUFFIX=_G0175_devcm138 N36_MAXIT=400 python e57_floor_release.py 2 +`.
  - Start sha 2eddfc97cf4ea64f323813d81cb192898fc1edddb239209c1e16793687ea6f2e.
  - Expected L at c₀ ≈ −0.2488 (mean Σλ ≈ 4.39 over the step: projected Σλ(0.0175) ≈ 4.90). DTARGET ≈ 0.007 below.
  - J2-face c peaks have been ≤ 7.5e−5.
- **H138a (primary, J0 group at 0.0175; the span definitions of N136 amendment 1):**
  - "**bound, strong**" λ_J0 ≥ 0.05.
  - "**bound, weakening**" 0.01 ≤ λ_J0 < 0.05.
  - "**weak or at threshold**" all four at the floor with λ_J0 < 0.01.
  - "**released**" S − 4g > 8e−4, or λ_J0 = 0 at the certificate.
  - Edge-sensitive within 2e−3 of 0.05 and 0.01.
  - **My prediction:** bound, strong, **λ_J0 ≈ 0.064 ± 0.015** (drops doubling per 0.005; the half-step drop ≈ 0.031).
- **H138b (co-primary, J2-group local k over 0.02 → 0.0175, ratio 8/7):**
  - "**holds**" k ≥ 2.381 (λ ≥ 1.5283).
  - "**keeps falling**" 2.0 ≤ k < 2.381 ([1.4525, 1.5283)).
  - "**below f^−2**" k < 2.0.
  - Edge-sensitive within 3e−3 in k. Scored even if the J0 group releases, unless the J2 group itself changes.
  - **My prediction:** keeps falling, **k ≈ 2.2 (λ ≈ 1.492)**.
- **Descriptive:** N_net (min-norm), the gauge ensemble with the J2 group selected by label (the index-matched copy or an equivalent, disclosed), T1|E, Σλ, L at c₀, and once N136 is done, the J0 trajectory 0.02 / 0.0175 / 0.015.
- **Rules (as N134).** Void if max|c − c₀| > 1e−3; on a void, one scored restart from the voided endpoint (same pin and DTARGET, suffix `_G0175_devcm138r`). Certificate pg < 1e−6, λ ≥ −1e−6. "Target reached" → unscored. Scoring by label.
  - Polishing restart `_G0175_devcm138p` if 1e−6 < pg ≤ 1e−4; scored only if it certifies.
- **Frozen:** as N134; plus `gauge134_idx567.py` sha ed2aa98f…706a (label-matched copy; it will be re-checked against kktJ's group indices before use).
- **Review of N138 (fresh reviewer, read-only; N136's outputs not read): go with amendments.**
  - **Checks:** preflight passes (a_move 3.1e−14). Shas and edges reproduce. L −0.2486 to −0.2488. "Target reached" needs mean Σλ ≈ 7.3 (impossible).
  - **Both registered bins are near-certain in advance.**
    - J0: 11 models give 0.053–0.071 (best backtests ±0.001). Falling below 0.05 needs the drop ratio to jump from ≈ 2.1 to ≈ 3.9. "Bound, strong" ≈ 96%.
    - J2: k's decline per ln f_mid is nearly constant (−1.57 / −1.50 / −1.58). Trend models give k 2.08–2.15, a + b/f² 2.25, quadratic in 1/f 2.22. "Keeps falling" ≈ 95%.
    - The trend model backtests best (+0.018 and −0.002 in k).
  - **Gauge copy unsafe:** the T1|E pair's midpoint is drifting fast (0.104 / 0.062 / 0.0028). E very likely crosses ω = 0 (≈ 80%), shifting the J2 group to (4, 5, 6).
  - **Reviewer's predictions:** J0 0.063 ± 0.004 (H138c doubling 65%). J2 k 2.11 ± 0.04 (λ 1.474 ± 0.008; H138d trend side 75%, graded ≈ 15%). Face persists 97%.
- **Amendments adopted (all six, before launch).**
  1. **H138c (sharp J0 co-primary):** the effective drop ratio ρ per 0.005 from λ(0.0175) = 0.094926 − 0.034729·ρ/(√ρ + 1).
     - "Decelerating" ρ < 1.8 (λ > 0.0682); "doubling" 1.8 ≤ ρ < 2.6 (λ ∈ (0.0604, 0.0682]); "accelerating" ρ ≥ 2.6.
     - Edge-sensitive within 1e−3 in λ.
  2. **H138d (sharp J2 co-primary, nearest of two):** trend (k linear in ln f_mid; k 2.099, λ 1.4718) vs a + b/f² (k 2.250, λ 1.5018).
     - Midpoint k 2.175 (λ 1.4869); graded within ±0.01 in k. Backtests registered as above.
  3. The J2 edge band for H138b is 0.01 in k.
  4. **Gauge:** `k2/gauge_idx_frozen.py` (sha 37e4d2e56ebf9bce50bb00f73e81dc782c84e73e12e046c5a63f6047b3bd12ec). It is gauge131_frozen with the group taken from env GRP, chosen only from lab3's labelled output (T1[J2]|E1/2, E1/2|A2, A2|T2[J3]). It asserts three group gaps and |min-norm dev − 3λ| < 1e−3. Checked on N134 with GRP 5,6,7.
  5. T1 and E ω and any ω = 0 crossing are reported.
  6. H138a and H138b are disclosed as near-certain (≈ 96% and 95%). The co-primaries carry the test.
- **My predictions:** H138a bound, strong (0.064 ⇒ ρ ≈ 2.2): **H138c doubling**. H138b keeps falling, k ≈ 2.2: **H138d a + b/f² side** (2.2 > 2.175; edge region). Launched.

## Interruption note 3 (2026-12-18, ≈ 14:15 UTC) and a checkpointing wrapper
- A third container restart killed N136 (iteration 367, δ 7.8e−6, nearly done), N137 (iteration 116, first run), N138 (iteration 134) and N128 rung t200 (iteration 18). No outputs were written. Not an implementation error. Old logs are kept as `*_interrupted3.log`.
- **Checkpointing wrapper** `experiments/k2/ckpt_run.py` (sha dce2a7b7b2e9fae157023fbb5a208eed2615547a1d67c695a983072f5e53b32d). It does not modify frozen code. It imports e32 and records the last `retract()` output. On every accepted iteration that e32.run logs, it atomically writes `runs/E26_tnodes/ckpt/ck_<J><sgn><SUFFIX>.json` = {p, it, c, orig_start}, then runs the frozen e57 as `__main__`.
  - With `CKPT_RESUME=1` and an existing checkpoint, `N36_START` is replaced by the checkpoint: a restart from the last accepted iterate. The run summary's `start_file` names it.
  - Checked: the checkpointed p reproduces the logged c exactly (49 parameters).
- **Effect on scoring (declared now, before any result):**
  - A resumed run is a restart from an intermediate iterate of the same registered run, with the same pin, target, floor and suffix. Its endpoint is certified by the same KKT test, which does not depend on the path.
  - The void check takes max|c − c₀| over the accepted iterates of all segments, combining the interrupted logs' `c` values and the final run's hist.
  - The tracking reference (REF) is re-taken at the resume point, as in any staged or polishing restart.
- **Relaunched at 14:16 UTC with the wrapper:** N136 and N138 (identical commands, from their registered starts).
  - N137 via `n137_chain_ck.sh` (sha e374ad5e3a585370b757ddd40d2e89956f8a7766a41cdf0c9878376450609a29): the frozen chain with only the e57 call replaced by the wrapper. Its first run starts over.
  - N128 via `n128_resume3.sh` (sha 96a486ad2d4c8355fd3885f750c70c2a9800a1f1ed5b279ecdb311ca43ab7708): resume from t190, the same change.

## N138 result (`n36_2+_G0175_devcm138.json`, e57 via `ckpt_run.py`, no resume needed): valid, certified KKT minimum on the same 8-label face.
- **Scores:**
  - **H138a:** λ_J0 **0.06066**: "**bound, strong**" (my 0.064 ± 0.015 met; the reviewer's 0.063 ± 0.004 met).
  - **H138c:** ρ **2.567**: "**doubling**", edge-sensitive (2.6e−4 in λ from the "accelerating" edge 0.0604). My "doubling" is therefore not scored as a hit.
  - **H138b:** J2 local k **2.1677**: "keeps falling".
  - **H138d:** **graded** (7.3e−3 below the midpoint 2.175, within ±0.01), so neither my a + b/f² side nor the reviewer's trend side scores.
- **Run (relaunched after the third restart):** −0.237869 → −0.248784 (iteration 259, trust region collapsed, last rejects "no decrease" ×2). max|c − c₀| **3.4e−5** (valid). "E57 releases 21 [4, 5, 10, 12]" (cosmetic).
  - As the reviewer predicted, E crossed ω = 0: the T1|E pair is now at ω ≈ −0.046 / −0.028, and the J2 group moved to gap indices (4, 5, 6). Scoring is by label.
- **KKT (`lab3_frozen.py`, GAP 0.0175; 2e−4 and 1.5e−4 agree):** 8 active, pg **3.5e−7**, λ_c −2.57204, σ_min 0.0099, rank 9. A KKT minimum, all λ > 0.
  - J2 group T1[J2]|E1/2, E1/2|A2, A2|T2[J3] **1.4853871** each (equal to 2e−9). J0 group **0.0606632** each (equal to 3e−8). T1|E **0.1768467**. Σλ 4.87566.
  - E1/2|A2 at +6.2e−5 and G3/2|E1/2 at +9.8e−5; the others at +1e−4. At 1e−4 the fit fails (pg 0.065): descriptive.
  - Next gaps: G3/2|G3/2 0.1554, E5/2|G3/2 0.1622.
- **H138a (span definitions):** all four J0-group gaps at the floor with λ_J0 0.06066 ≥ 0.05: bound, strong. Not edge-sensitive (0.0107 from 0.05).
- **H138c:** solving 0.094926 − 0.034729·ρ/(√ρ + 1) = 0.0606632 gives ρ = **2.567** ∈ [1.8, 2.6): doubling. λ is 0.0606632 against the edge 0.0604 (|Δ| 2.6e−4 < 1e−3), so edge-sensitive. The J0 group's drops are close to the "accelerating" class.
- **H138b:** k = ln(1.4853871/1.1120676)/ln(8/7) = **2.1677** ∈ [2.0, 2.381): keeps falling. Not edge-sensitive (0.01 band).
- **H138d:** trend 2.099 vs a + b/f² 2.250, midpoint 2.175. 2.1677 is 7.3e−3 below the midpoint, within ±0.01: graded. The outcome is on the trend side, but graded.
- **Descriptive (min-norm, kktJ JJ 2 NEAR T2[J3]):**
  - J2 group: diagN 5.8122, crossN −2.0864, **N_net +3.7258**. T1 1.5322, restT2 −0.8018. Identity checks.
  - `gauge_idx_frozen.py` with GRP 4,5,6 (from lab3's labels; its assert on dev = 3λ passed): cond ≤ 9 N_net 5–95% [3.654, 3.805], sd 0.047.
  - P_X, N134 → N138 (Δg −0.0025): dev +4.366 (mean Σλ 4.377, −0.3%); T1 +1.464; diagN +5.268; crossN −1.72; restT2 −0.648; N_net +3.548.
- **Secondary:** J0-group local k −3.35 (accelerating fall). T1|E 0.17685 (k 0.65).
  - L at c₀: −0.248784 + (−2.57204)(−1.16e−5) = **−0.248754** (expected −0.2486 to −0.2488).
- **Checks:** e49 (`n138_verify.json`, GAP 0.0175, CMIN 0.06, serialised; n42.json restored): checks_ok True; retract_move 8.3e−15; min_gap 0.0175621; dev −0.2487842; eig vs e38 c3 8.9e−9; track_ok and band_ok True.
- **Reading:**
  - Between 0.02 and 0.0175 the J2 exponent fell to 2.17, consistent with a steady decline in k per ln f, between the trend and a + b/f² laws.
  - The J0 group fell from 0.0949 to 0.0607 (−36% over 1/8 in f). Its drop ratio (≈ 2.57) is at the doubling/accelerating border. The release question at 0.015 is N136's.

## N139 (own idea; prospective, sharp): J0 at gap 0.0225: which law is nearest at the half step? J0 − 0.025 → 0.0225, from N132, with e57 (checkpointing wrapper)
- **Why.** N132's k (2.01416) sat nearest the λf²-linear trend. N137 (running, 0.02) tests it over a full step; N139 tests the same three laws at the half step on a separate run, frozen before N137's result is read.
  - This was the conditional follow-up point of N137 amendment 6; here it runs unconditionally as its own test. Not a reproduction: no J0 run at 0.0225 exists.
- **Run:** `CKPT_RESUME=1 N56_GAP=0.0225 N36_OBJ=devc N36_DTARGET=-1.6845 N36_C0=0.11223692 N36_START=n8_n36_0+_G025_devcm132_14.json N36_SUFFIX=_G0225_devcm139 N36_MAXIT=400 python k2/ckpt_run.py 0 +`.
  - Start sha 4231b808…5973 (N132). Expected L at c₀ ≈ −1.6557. DTARGET follows the N137 review's bias rule, (d − T)/f ≈ 1.28.
  - **Void handling (as N137 amended):** on a void, one scored restart `_G0225_devcm139r` from the voided endpoint, same pin and DTARGET. Expected first-run void risk is ≈ 50–60%.
- **References (k over 0.025 → 0.0225, ratio 10/9; per-gap λ):**
  - a + b/f² (2-point 0.03 / 0.025): **2.01056** (19.7896).
  - Trend (λf² linear in f, 3-point): **2.01226** (19.7932).
  - Constant k 2.01416: 19.7971.
  - k = 2: 19.7676.
- **H139c (sharp, nearest of three in k):** midpoints **2.01141** and **2.01321**. Graded within ±3e−4 in k. Raw k scored; the Maxwell-corrected k is reported (N137 amendment 3), and if the two fall in different classes, the result is graded.
- **H139a (face):** as H137a (E1/2|A2 at 0.0443 at N132 reported; binding with relative λ in (1e−6, 0.01) → graded; ≥ 0.01 → face change, H139c not scored).
- **My prediction:** persists; **trend nearest (k 2.0122 ± 0.0008)**.
- **Rules (as N137).** Void if max|c − c₀| > 1e−3 (all segments, including any checkpoint resume). Certificate pg < 1e−6.
  - Polishing restart `_G0225_devcm139p` if 1e−6 < pg ≤ 1e−4; scored only if it certifies.
  - e49 serialised; J0 ω swap check.
- **Frozen:** as N137; `k2/ckpt_run.py` dce2a7b7…d32d.
- **Review of N139 (fresh reviewer, read-only; N137 not read): go with amendments.**
  - **Arithmetic:** all references reproduce (2-point trend 2.01223; 4-point, including the uncertified 0.04 point, 2.01190). L at c₀ −1.65568.
  - λ_c·f ≈ 0.0799 is constant, which confirms the bias rule Δc = (d − T)·λ_c/1600.
  - **Precision:** the ±3e−4 band is achievable: the c bias cancels when Δc matches at both ends. A 1e−6 face-gap offset at 0.0225 would bias k by ≈ 8e−4, so the gap rule must tighten.
  - **Wrapper:** checked correct (the accepting retract(q) is the last retract before the log row; the floats round-trip exactly). A resume resets delta and the iteration count.
  - **Void:** first-run risk ≈ 60–70%. The restart's |Δc| ≤ 7.2e−4.
  - **Redundancy:** largely redundant with N137 once that is read, but prospective. It adds a hedge if N137 changes face (P ≈ 30%) and a second local-k point (the curvature of k).
  - **In-sample evidence:** N132's half-step k, c-corrected (stage A Δc 5.0e−5), is 2.0148 / 2.0135. (k − 2)/f = 0.515 / 0.515 leans toward the trend.
  - **Reviewer's prediction:** k 2.0122 ± 0.0007. Trend nearest 80% (≈ 25% of that graded), a + b/f² 12%, constant 8%.
- **Amendments adopted (all nine, before launch; N137 not read).**
  1. **Scoring needs |gap − 0.0225| ≤ 1e−7 for the face gaps.** Otherwise λ is corrected by (1 + kε/f) and the offsets are reported.
  2. **Maxwell correction:** the local slope −λ_c/(4f) is used at both ends. N132's corrected λ is recomputed the same way: **16.00972** (replacing the secant-based 16.0101 in the N132 result).
  3. DTARGET **−1.6848**, matching N132's (d − T)/f = 1.285.
  4. **Chain:** `k2/n139_chain_frozen.sh` (sha ba1f240245d956c2304a23883ae0ede86948f21e44a1f99c3bc7661408e98057). It runs the registered run, then on a void the restart `_G0225_devcm139r` from its endpoint, with CKPT_RESUME=1 in every segment. Polishing from the scored endpoint is manual, as registered.
  5. No stale checkpoint or output for `_G0225_devcm139*` exists (checked before launch).
  6. A resume resets delta and the iteration count: accepted.
  7. First-run void risk 60–70%.
  8. N132's c-corrected half-step k (2.0148 / 2.0135) is disclosed as prior in-sample evidence.
  9. **Descriptive, after N137:** is (k − 2)/f constant across the midpoints 0.0262 / 0.0237 / 0.0212?
- **My prediction (unchanged):** trend nearest, k 2.0122 ± 0.0008. Launched.

## Interim (2026-12-18 ≈ 16:50 UTC; not results)
- **N137 first run (`_G02_devcm137`):** status maxit (400 iterations; the residual was flat to 1e−9 for the last ≈ 250). max|c − c₀| **1.31e−3**: void, as the reviewer projected (≈ 60%). dev −1.878711.
  - By N137 amendment 2, the scored restart `_G02_devcm137r` from the voided endpoint started automatically at 16:37 UTC. Not yet scored.
- **N136 first pass (`_G015_devcm136`):** status maxit (400), "E57 releases 227 [4, 10, 11, 12]" (pin cycling on J0-group gaps). max|c − c₀| 5.4e−5 (valid). dev −0.262501.
  - KKT at 2e−4: pg **4.7e−5**, J0-group λ −3.7e−6 / −3.2e−6 / −1.0e−6. E1/2|T2 at 0.01804, so the J0 span excess S − 4g ≈ 3.2e−3 > 8e−4. J2 group 2.01832; T1|E 0.19365.
  - **Uncertified:** the pre-declared polishing restart `_G015_devcm136p` (same settings, from this endpoint, CKPT_RESUME=1) was launched at 16:48 UTC. Not scored until it finishes.
- **N137 restart (`_G02_devcm137r`, 17:20 UTC):** valid (max|c − c₀| 6.3e−5), trust region collapsed at iteration 129, dev −1.8787108.
  - KKT pg **2.68e−6** (marginal, uncertified). Four face gaps at 0.0200000; λ 25.082218 (descriptive only).
  - The pre-declared polishing restart `_G02_devcm137p` (from the r endpoint, same settings) was launched at 17:21 UTC. Not scored until it finishes.
- **N139 first run (`_G0225_devcm139`, 17:07 UTC):** max|c − c₀| **1.034e−3**: void (reviewer 60–70%). dev −1.655896. The scored restart `_G0225_devcm139r` started automatically.

## N139 result (`n36_0+_G0225_devcm139r.json`, the scored endpoint restart after a first-run void; e57 via `ckpt_run.py`): valid, certified KKT minimum; face persists. Per-gap λ **19.792966**, k(0.025 → 0.0225) **2.01216**: **H139c trend nearest** (2.01226), not graded. My prediction (trend, k 2.0122 ± 0.0008) and the reviewer's (k 2.0122 ± 0.0007) **met**.
- **Runs:**
  - First run `_G0225_devcm139`: trust region collapsed. max|c − c₀| **1.034e−3**: void. dev −1.655896.
  - Restart `_G0225_devcm139r`, from the voided endpoint (N137-style amendment): 14 iterations, trust region collapsed. max|c − c₀| **6.4e−5** (valid; bound 7.2e−4). dev −1.6558958, c 0.11217273.
- **KKT (`lab3_frozen.py`, GAP 0.0225; 2e−4):** pg **4.4e−7**, λ_c 3.55339, σ_min 0.0394, rank 6.
  - Exactly the four face gaps bind, at **19.7929656** each (equal to 1e−8 relative). G3/2|G3/2 at +5.6e−5 with λ 3.4e−8 (excluded).
  - **The four face gaps are within 3.4e−8 of 0.0225 (amendment 1's ≤ 1e−7 is met).** E1/2|A2 at **0.0340** (margin 0.0115).
- **H139a:** persists.
- **H139c:** k = ln(19.792966/16.011774)/ln(10/9) = **2.01216**, against trend 2.01226 (−1.0e−4), a + b/f² 2.01056 and constant 2.01416. Midpoints 2.01141 / 2.01321: trend, 7.5e−4 from the nearer midpoint, not graded.
  - **Maxwell-corrected (local slope −λ_c/(4f) at both ends; amendment 2):** λ(c₀) 19.79043 and 16.00972, giving corrected k **2.01216**. Same class (the c bias cancels, as the reviewer showed).
- **Descriptive (amendment 9, pending N137's certified value):** (k − 2)/f_mid with f_mid = 0.02372: 0.01216/0.02372 = **0.513** (N132's half-steps 0.515 / 0.515). Constant to ≈ 0.4% so far, which is the trend model's content.
- **L at c₀:** −1.655896 + 3.55339·(6.42e−5) = **−1.655668** (registered −1.65568).
- **Checks:** e49 (`n139_verify.json`, GAP 0.0225, CMIN 0.06, serialised; n42.json restored): checks_ok True; retract_move 5.1e−14; min_gap 0.0225000; dev −1.6558958; eig vs e38 c3 1.3e−8; track_ok and band_ok True.
  - J0 ω −2.7700 (approx.) / 0.8752 / 1.8048 / 2.2341 ordering: no swap.
- **Reading:**
  - J0's four-equal face multiplier follows the λf²-linear trend to 1e−4 in k at the half step. Equivalently, (k − 2)/f is constant at ≈ 0.51, so the local exponent approaches 2 linearly in f.
  - This is the third certified point (0.03 → 0.025 → 0.0225) where the trend beats both a + b/f² and constant k.
- **Correction to the N139 checks line:** the J0 ω values written there ("−2.7700 (approx.) / 0.8752 / 1.8048 / 2.2341") were not read from the output; they were my error.
  - The actual omegaJ (lab3 header) is **−2.76730 / 0.87479 / 1.80428 / 2.23358**, between N132 (−2.7637 / 0.8750 / 1.7982 / 2.2307) and N137r (−2.7701 / 0.8755 / 1.8117 / 2.2381).
  - Ordering unchanged: no swap. The conclusion stands.

## N140 (own idea; prospective, sharp): does the λf²-linear trend predict J0 at gap 0.0175? J0 − 0.0225 → 0.0175, from N139, with e57 (checkpointing wrapper)
- **Why.** The trend law has been nearest at 0.025 (N132) and at 0.0225 (N139, to 1e−4 in k). A 0.005 step from 0.0225 separates the three laws by 1.7e−3 and 1.9e−3 in k.
  - **Disclosure:** I have seen N137's *uncertified* restart value λ(0.02) = 25.0822 (pg 2.7e−6, polishing running). It gives (k − 2)/f ≈ 0.519 over 0.025 → 0.02. It is not used below: the references come only from certified points.
  - Not a reproduction: no J0 run below 0.02 exists.
- **Run:** `CKPT_RESUME=1 N56_GAP=0.0175 N36_OBJ=devc N36_DTARGET=-2.1877 N36_C0=0.11223692 N36_START=n8_n36_0+_G0225_devcm139r_14.json N36_SUFFIX=_G0175_devcm140 N36_MAXIT=400 python k2/ckpt_run.py 0 +`.
  - Start sha 7adb5d298d0501c35a5a693a6d71250789c0d4f7aa2c69c1069025c264fddf4c (certified).
  - Expected L at c₀ ≈ −2.16525. DTARGET follows the (d − T)/f = 1.285 bias rule.
  - **Void handling as N137/N139:** a chain with one scored restart `_G0175_devcm140r` from the voided endpoint. First-run void risk is high (≈ 70%: the J0 peaks were 9.6e−4 / 1.31e−3 / 1.03e−3).
- **References (per-gap λ at 0.0175; k over 0.0225 → 0.0175, ratio 9/7), from the certified 0.03 / 0.025 / 0.0225 points:**
  - a + b/f² (2-point 0.025 / 0.0225; a −0.10804, b 0.0100749): **32.7895** (k 2.00857).
  - Trend (λf² linear in f, 3-point): **32.8032** (k 2.01023; 4-point with 0.035: 2.01026).
  - Constant k 2.01216: 32.8191.
  - k = 2: 32.7190.
- **H140c (sharp, nearest of three in k):** midpoints **2.00940** and **2.01120**. Graded within ±3e−4. Raw k scored; Maxwell-corrected k (local slope −λ_c/(4f) at both ends) reported; graded if the classes differ.
- **H140a (face):** as H139a. Face gaps within 1e−7 of 0.0175, else λ corrected by (1 + kε/f). E1/2|A2 (0.0443 / 0.0340 / 0.0259 at 0.025 / 0.0225 / 0.02, uncertified at 0.02) is projected to reach the floor near 0.0175–0.019: **face-change risk is high (≈ 40–50%)**. If it binds with relative λ ≥ 0.01: face change, H140c not scored.
- **My prediction:** trend nearest, **k 2.0102 ± 0.0006** (λ 32.803 ± 0.010); face persists with ≈ 55%.
- **Rules (as N139).** Void on max|c − c₀| > 1e−3 per segment. Certificate pg < 1e−6.
  - Polishing restart `_G0175_devcm140p` if 1e−6 < pg ≤ 1e−4.
  - e49 serialised; J0 ω swap check.
- **Frozen:** as N139; chain to be frozen with its sha before launch.
- **Review of N140 (fresh reviewer, read-only): go with amendments; the main one moves the target to 0.019.**
  - **Arithmetic** reproduces (2-point and 4-point trend 2.01018 / 2.01026; midpoint 2.01119).
  - **Disclosure error:** N137r's value gives (k − 2)/f_mid **0.511**, not 0.519. Over 0.0225 → 0.02 it gives 0.507: the series 0.515 / 0.513 / 0.507 drifts down.
  - **Face:** E1/2|A2 margins 0.0299 / 0.0253 / 0.0193 / 0.0115 / 0.0059 (last uncertified) at 0.03 → 0.02.
    - At 0.0175: P(bind) ≈ 50–55%.
    - At 0.019: margin +0.0029 to +0.0042, P(bind) ≈ 10–15%. The laws are still 1.39e−3 and 1.51e−3 apart in k there, so 0.019 carries more expected scored information.
  - **Void:** first-run risk ≈ 75%. Restart bound |Δc| ≤ ‖r₀‖/40 ≈ 5.6e−4. The chain template proceeded with an empty $dc on a failed check.
  - **Reviewer's prediction (face persisting):** k 2.0100 ± 0.0007; trend 78%, a + b/f² 19%, constant 3%; graded ≈ 25%.
- **Amendments adopted (all six, before launch).**
  1. **Target gap 0.019** (from N139r):
     - References: a + b/f² **2.00926** (λ 27.8002); trend **2.01065** (27.8068); constant 2.01216 (27.8139).
     - Midpoints **2.00995 / 2.01141**.
     - L at c₀ −1.98409; DTARGET **−2.0085**; suffix `_G019_devcm140`.
  2. References frozen on the three certified points, even if N137p certifies during the run.
  3. Disclosure corrected to 0.511 (0.507 over 0.0225 → 0.02). A 4-point trend fit that includes the uncertified 0.02 point gives 2.01016 at 0.0175.
  4. **Near-touch rule:** if the E1/2|A2 margin is ≤ 2e−4, certify with KKT thresholds below that margin, report its λ, and apply the graded / face-change rules.
  5. **Chain** `k2/n140_chain_frozen.sh` (sha 406c284cde1e618ae5540d437945ec522ddc6571a7fcaf9e810af079c65e8465): logs the restart's ‖r₀‖ (the guarantee applies only if it is < 0.04), and aborts with a logged error on an empty maxdc. No stale checkpoint exists.
  6. First-run void risk ≈ 75%.
- **My prediction (revised for 0.019, before launch):** trend nearest; k **2.0105 ± 0.0006** ((k − 2)/f_mid ≈ 0.51 at f_mid 0.0207); face persists ≈ 85%. Launched.

## N137 polishing result (`n36_0+_G02_devcm137p.json`, e57 via `ckpt_run.py`): no step accepted; **uncertified, not scored**
- **Run:** started from the valid restart endpoint `_G02_devcm137r`. Trust region collapsed at iteration 1 (rejects "no decrease" ×7); dev change 0; c 0.11217370 (|c − c₀| 6.3e−5).
- **KKT (`lab3_frozen.py`, GAP 0.02, thresholds 2e−4 / 1.5e−4 / 1e−4 agree):** pg **2.68e−6** (unchanged), λ_c 4.0001, rank 6. Four face gaps at 0.0200000, λ **25.082218** each. G3/2|G3/2 at 0.02006 (λ 9e−10).
- **Outcome:** the marginal pg survives polishing, as with J3 at N130. Per the N137 rules, the polishing restart is scored only if it certifies, so **H137c is not scored**.
  - Descriptive only: k(0.025 → 0.02) 2.01145, nearest the trend reference (2.01154).
  - My registered prediction (trend, k 2.0115) and the reviewer's (2.0112 ± 0.0009) are therefore **unscored**, not met.
- E1/2|A2 at 0.025886 (margin 0.0059), descriptive.

## N141 (own idea; prospective, can fail): does the E1/2|A2 gap bind on J0's + face at gap 0.0175? J0 − 0.02 → 0.0175, from N137r, with e57 (checkpointing wrapper)
- **Why.** N140 moved to 0.019 to avoid the face change. The face question itself is open: the E1/2|A2 margin falls 0.0193 / 0.0115 / 0.0059 at 0.025 / 0.0225 / 0.02 (last uncertified).
  - Linear extrapolation in f from the last two points gives +0.0003 at 0.0175; the shrinking-decrement (quadratic) extrapolation gives +0.0025. Existing data do not decide it.
  - If the face persists, the three k laws are farther apart at 0.0175 than at 0.019.
- **Setup.** J0 + face, GAP 0.0175, pin c₀ 0.11223692, `N36_OBJ=devc`.
  - L at c₀ by the trend law from the certified 0.0225 point (method reproduces N140's L to 2e−5): −1.655668 − 4·∫λ dg = **−2.165316**. The bias rule (1.285 f) gives DTARGET **−2.1878**.
  - Start: N137r's valid endpoint (0.02, c 0.1121737). The start is uncertified, but only the endpoint is scored.
  - Chain `k2/n141_chain_frozen.sh` (as N140's with gap, target, start and names changed). On a void (max|c − c₀| > 1e−3), one scored restart from the voided endpoint, suffix `_G0175_devcm141r`.
  - Expected cost: 30–90 min per run.
- **H141a (primary: face).** At the certified endpoint, classify E1/2|A2:
  - **binds:** its gap within 1e−6 of 0.0175 with λ ≥ 0.01 relative to the face λ → **face change**; report all λ; H141c not scored.
  - **graded:** bound with relative λ in (1e−6, 0.01).
  - **near-touch:** margin ≤ 2e−4 → the N140 near-touch rule (certify with KKT thresholds below the margin, report its λ, then classify as above).
  - **persists:** margin > 2e−4.
- **H141c (sharp, only if the face persists or is graded; nearest of three in k over 0.0225 → 0.0175).** References frozen on the three certified points (0.03 / 0.025 / 0.0225), even if N140 certifies during the run:
  - a + b/f² **2.00857** (λ 32.7895); trend **2.01023** (32.8032); constant 2.01216 (32.8191).
  - Midpoints **2.00940 / 2.01119**. Graded within 3e−4 in k.
  - Face gaps within 1e−7 of 0.0175, else λ corrected by (1 + kε/f). Maxwell-corrected k reported.
- **Rules.** As N140: certificate pg < 1e−6, λ ≥ −1e−6. Polishing restart `_G0175_devcm141p` if 1e−6 < pg ≤ 1e−4, scored only if it certifies. e49 serialised with the n42 backup (GAP 0.0175, CMIN 0.06); J0 ω swap check; scoring by label.
- **My prediction (before review):** the face **persists**, margin ≈ +0.0015 ± 0.0010 (P(bind or near-touch) ≈ 25%). If so, the trend law is nearest, k **2.0101 ± 0.0006**.
- **Frozen:** `k2/lab3_frozen.py` 1f6ecf42…aa3; e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `ckpt_run.py` dce2a7b7…d32d.
- **Review of N141 (fresh reviewer, read-only): go with amendments.**
  - **Arithmetic** reproduces (L −2.165312 by the power-law method; −2.165340 by the exact trend integral). The method gives N140's L to 2.8e−5, not 2e−5 (harmless). DTARGET −2.1878 ✓.
  - **Face:** margin extrapolations at 0.0175 span −0.0021 to +0.0065. P(bind or near-touch) ≈ 40–45%.
    - My stated 0.0015 ± 0.0010 implied ≈ 10%, not 25%: internally inconsistent.
  - **Rule gaps:**
    - "Graded" could score H141c with a multiplier up to 1% relative, far more than the 1.7e−3 separation between the k laws.
    - A bound gap with λ ≤ 1e−6 had no class.
    - The near-touch path did not end in a class.
    - Uncertified, maxit, pin cycling and a double void were not covered.
  - **Chain:** `>` truncates the log on a relaunch, and `chk` sees only the last segment's history.
  - **Uncertified risk** ≈ 30% (N137 stalled at pg 2.68e−6). The k part overlaps N140 (same references). e49 must be serialised across N140 and N141.
  - **Reviewer's prediction:** face persists, P ≈ 0.55, margin +0.0008 ± 0.0025; if it persists, trend nearest, k 2.0101 ± 0.0007.
- **Amendments adopted (all seven, before launch, 17:36 UTC):**
  1. H141c is scored only if E1/2|A2 is **inactive** (relative λ ≤ 1e−6 or margin > 2e−4). "Graded" no longer scores H141c.
  2. Every outcome ends in a class. A bound gap with relative λ ≤ 1e−6 is a **touch**. Uncertified (after the polishing restart), maxit, pin cycling or a double void → H141a **unscored**, with the margin and pin count reported.
  3. **H141a margin bins** (certified endpoint): **≤ 2e−4** (bind / touch / near-touch, classified as above) / **(2e−4, 2e−3]** / **> 2e−3**.
  4. **My face probability corrected** (disclosed as a post-review adjustment of the spread, not the centre): margin **+0.0015 ± 0.0015**, P(≤ 2e−4) ≈ 20%; predicted bin **(2e−4, 2e−3]**. k prediction unchanged (trend, 2.0101 ± 0.0006).
  5. The chain appends (`>>`). If a container restart forces a relaunch, the void is scored as max|c − c₀| over all segments' logged iterates. Chain `k2/n141_chain_frozen.sh` sha **c5e09e86719acaa672708c1171214d4b6e391faa5a5261d47f40015aaca6a30c**.
  6. **Restart bound:** a void restart's strict decrease bounds |Δc| ≤ ‖r₀‖/40 (logged as r0; the guarantee applies only if r0 < 0.04).
  7. **Frozen at 17:36 UTC, before any N140 result.** N140's first run is still in progress; I have not read its iterates.

## N136 result (`n36_2+_G015_devcm136.json` + polishing `…136p`, e57 via `ckpt_run.py`): valid but **uncertified after polishing → H136a and H136b unscored**. Descriptively, the J0 group has **released**.
- **Polishing run:** status maxit (400 iterations), dev −0.2625010 → −0.2625014 (change −3.4e−7), "E57 releases 181 [10, 12]": pins still cycling on T1[J0]|A1 and G3/2|E1/2.
  - max|c − c₀| 5.4e−5 (first pass) and 2.2e−5 (polishing): valid.
- **KKT (`lab3_frozen.py`, GAP 0.015):**
  - Thresholds 2e−4 and 1.5e−4 agree: 6 active, pg **6.6e−5** (worse than the first pass's 4.7e−5), λ_c −2.830, rank 7.
  - At 1e−4 the active set drops to 4 and the fit fails (pg 0.037): descriptive.
  - **Certificate fails on pg.** The registered fallback "release indicated, uncertified" (amendment 2) was defined for λ_J0 < −1e−6 being the *only* failure. Here the J0 multipliers are ≈ 0 and the failure is pg. So neither hypothesis is formally scored.
- **Descriptive values:**
  - **J0 group (labels):** T1[J0]|A1 **0.0152915** (+2.9e−4), A1|G3/2 0.0150087, G3/2|E1/2 0.0150082, E1/2|T2 **0.0180520** (+3.05e−3).
  - The two gaps at the floor have λ +6.5e−9 / −8.3e−9 (zero).
  - Span excess S − 4g = **3.36e−3**, 4× the 8e−4 release threshold. **Release indicated, uncertified.**
  - **J2 group** T1[J2]|E1/2, E1/2|A2, A2|T2[J3]: **2.019157** each (equal to 6e−7). T1|E 0.193586.
  - Descriptive k(0.025 → 0.015) = ln(2.019157/0.6536863)/ln(5/3) = **2.208**, inside the "keeps falling" bin [2.2, 2.7) and 7.8e−3 above its lower edge.
- **Predictions (all unscored, since the polishing restart did not certify):**
  - My H136a "bound, λ_J0 ≈ 0.03" is **contradicted descriptively** (the J0 group released). My H136b k ≈ 2.33 is descriptively 0.12 too high.
  - The reviewer's J0 0.015 ± 0.03 and J2 2.17 ± 0.07 are both descriptively consistent.
- **Reading:** e57 cycles pins on the degenerate pair (two of four span gaps at the floor with zero multiplier) and cannot settle. The uncertified pg is an artefact of a release in progress, not a stalled bound face. It is not a proof of release.
- **Checks:** e49 (`n136_verify.json`, GAP 0.015, serialised, n42.json backup): pending.

## N142 (own idea; prospective, can fail): is J2's 0.015 endpoint path-independent? J2 + 0.0175 → 0.015 from N138 (certified, J0 group bound at λ 0.0607), with e57 (checkpointing wrapper)
- **Why.** N136 reached 0.015 in one 0.01 step from N133 and found the J0 group released, but uncertified.
  - The certified path N133 → N134 → N138 has J0-group λ 0.1297 / 0.0949 / 0.0607. Linear in g, that projects ≈ **+0.027 (bound)** at 0.015; the accelerating drops (ρ 2.57) project a release.
  - So the short step from a bound, certified start either reaches the same released point as N136 (path-independent) or a different stationary point where the J0 group is still bound (path dependence / a second local minimum).
  - It also gives a second, independent chance to certify the 0.015 point. Not a reproduction: the start, step and expected stall differ.
- **Run:** `N56_GAP=0.015 N36_OBJ=devc N36_DTARGET=-0.275 N36_C0=0.11381180334056562 N36_START=n8_n36_2+_G0175_devcm138_14.json N36_SUFFIX=_G015_devcm142 N36_MAXIT=400 CKPT_RESUME=1 python k2/ckpt_run.py 2 +` (DTARGET as N136). Log appended (`>>`).
  - Void (max|c − c₀| > 1e−3 over all segments) → one scored restart from the voided endpoint, suffix `_G015_devcm142r`.
  - Polishing `_G015_devcm142p` if 1e−6 < pg ≤ 1e−4; scored only if it certifies.
- **H142a (J0 group at a certified endpoint; N136's amended classes):** released (S − 4g > 8e−4, or λ_J0 = 0 at the certificate) / at threshold (all four at the floor, |λ_J0| < 1e−4) / weak (1e−4 ≤ λ < 0.01) / bound (λ ≥ 0.01). Uncertified → unscored; S − 4g reported.
- **H142b (same point as N136p?):**
  - Compare dev after correcting both to c₀ by the local slope (dev_corr = dev − λ_c·(c − c₀) with each run's λ_c), and compare the J0-group gaps by label.
  - "**same**": |Δdev_corr| ≤ 2e−6 and every J0-group gap within 2e−4 of N136p's.
  - "**different**": |Δdev_corr| > 2e−5, or the J0-group status (bound vs released) differs.
  - "Indeterminate" in between.
  - Scored even if N142 is uncertified, provided it is valid and stops by trust-region collapse or maxit with |dev change over the last 50 iterations| < 1e−6. Otherwise unscored.
- **My prediction (before review):** H142a **released** if certified, but P(certify) only ≈ 35% (the same pin cycling is likely); H142b **same** (P ≈ 70%).
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. N138 start file sha recorded at launch.
- **Review of N142 (fresh reviewer, read-only): go with amendments.**
  - **Feasibility:** preflight (a) passes (retract does not depend on GAP; N138 retract_move 8.3e−15). Start gaps ≥ 0.01756. No `*142*` outputs or checkpoints.
  - **DTARGET −0.275** is shared with N136, so the runs are directly comparable.
  - **A void is impossible:** 40|c − c₀| ≤ ‖r₀‖ = 0.02622 gives |c − c₀| ≤ 6.6e−4.
  - **H142b:** the sign convention is correct. The stationary penalty identity λ_c = −1600(c − c₀)/(dev − T) reproduces lab3 (N136p −2.832 vs −2.830; N138 −2.572). N136p dev_corr = −0.2624388.
    - The 50-iteration stall rule is too loose: the real crawl is ≈ 1e−7 per 100 iterations.
    - The per-gap 2e−4 test is fragile: T1[J0]|A1 slid 1.3e−4 during N136's polishing.
  - **Projection error in my text:** constant ρ 2.567 projects **+0.0058 (weak)**, not a release; release needs ρ ≥ 2.733. Smooth fits give +0.003 to +0.036, all positive. N136's S − 4g (if S is monotone) implies a release at g ≳ 0.0158.
  - **Confound:** a run stuck with pins held on the bound face (λ_J0 < 0) could fail the certificate and score "different" spuriously.
  - **Reviewer's predictions:**
    - H142a: released 0.55, at threshold 0.05, weak 0.15, bound 0.25; P(certify) ≈ 0.40.
    - H142b: same 0.45, different 0.25, indeterminate 0.20, unscored 0.10.
- **Amendments adopted (all eight, before launch, 18:36 UTC):**
  1. **Projection text corrected.** The certified path's smooth fits project the J0 group still positive at 0.015 (weak to bound). Only N136 indicates a release. My registered H142a "released" stands, and now goes *against* the smooth fits.
  2. **H142b eligibility:** valid, and |dev change over the last 100 iterations| < 2e−7.
  3. **Uncertified status by span:** released if S − 4g > 8e−4; closed if < 4e−4; otherwise indeterminate.
     - "Different by status" requires the closed run to show λ_J0 ≥ 1e−4 at lab3 thresholds 2e−4 and 1.5e−4.
     - A closed run with λ_J0 < 0 is a "release-boundary stall" → H142b indeterminate.
  4. **"Same" gap test:** E1/2|T2 within 2e−4 and S − 4g within 3e−4 of N136p's (3.36e−3), together with |Δdev_corr| ≤ 2e−6. Each gap is reported.
  5. dev_corr uses the penalty-identity λ_c; lab3's λ_c and the sign of Δdev_corr are also reported.
  6. **Read by sign:** a certified closed N142 with lower dev_corr than N136p means N136 was unconverged, not two minima.
  7. **No void restart** (a void is impossible by the bound; if one occurs anyway, it is reported as an anomaly). If 142p runs, its endpoint is scored.
  8. **N136 checks:** e49 (`n136_verify.json`, GAP 0.015, CMIN 0.06, serialised; n42.json restored) gave checks_ok True; retract_move 1.2e−11; min_gap 0.0150001; dev −0.2625014; eig vs e38 c3 1.4e−8; track_ok and band_ok True. This replaces "pending" in the N136 result.
- **Start sha** (`n8_n36_2+_G0175_devcm138_14.json`) 18d12189bd63c57b09b503d462baa9766a20ca3cb82366e5f9af85091f9d4965. Launched.

## N140 result (`n36_0+_G019_devcm140r.json`, the scored restart after a first-run void; e57 via `ckpt_run.py`): valid, certified KKT minimum; face persists. Per-gap λ **27.805872**, k(0.0225 → 0.019) **2.01046**: **H140c trend nearest** (2.01065, −1.9e−4), not graded (5.1e−4 from the nearer midpoint 2.00995). My prediction (trend, k 2.0105 ± 0.0006) and the reviewer's (k 2.0100 ± 0.0007) **met**.
- **Runs:**
  - First run `_G019_devcm140`: trust region collapsed. max|c − c₀| **1.144e−3**: void (registered risk ≈ 75%). dev −1.9843485.
  - Restart `_G019_devcm140r` from the voided endpoint: 26 iterations, trust region collapsed. max|c − c₀| **6.36e−5** (valid). Logged r₀ 0.0243 < 0.04, so the guarantee applies (bound 6.1e−4). dev −1.98434849, c 0.11217334.
- **KKT (`lab3_frozen.py`, GAP 0.019; thresholds 2e−4 / 1.5e−4 / 1e−4 agree):** pg **5.1e−7**, λ_c 4.21196, σ_min 0.0396, rank 6.
  - Exactly the four face gaps bind, at **27.805872** each (equal to 6e−9 relative). They sit at 0.0190000 (within 5e−8, so amendment 1's ≤ 1e−7 is met).
  - G3/2|G3/2 at +9.3e−6 with λ −1.1e−7 (≥ −1e−6; excluded).
- **H140a:** persists. E1/2|A2 at **0.0204061** (margin **1.41e−3**). That is outside the near-touch band, but well below the reviewer's projected +0.0029 to +0.0042: the gap is closing faster than projected.
- **H140c:** k = ln(27.805872/19.792966)/ln(0.0225/0.019) = **2.010456**, against trend 2.01065, a + b/f² 2.00926 and constant 2.01216.
  - **Maxwell-corrected** (local slope −λ_c/(4f) at both ends): λ(c₀) 27.802348 and 19.79043, giving k **2.010465**. Same class.
- **Descriptive:** (k − 2)/f_mid = 0.010456/0.02075 = **0.504**. The series 0.515 / 0.513 / (0.507 uncertified) / 0.504 drifts down slowly, as the N140 reviewer noted.
- **Checks:** e49 pending (running, serialised).
- **Reading:** this is the fourth certified J0 point where the λf²-linear trend beats both a + b/f² and constant k (now at a 3.5-step extrapolation). But (k − 2)/f is not exactly constant (−2% over three steps), so the trend is an approximation with a slow second-order drift.

## Interim (2026-12-18 19:15 UTC; not a result)
- **N141 first run (`_G0175_devcm141`):** trust region collapsed. max|c − c₀| **1.30e−3**: void. dev −2.1655534.
  - The scored restart `_G0175_devcm141r` started automatically. Not yet scored.
- **Bearing on N141 (disclosed; N141 was frozen at 17:36, before this):** N140's certified E1/2|A2 margin is 1.41e−3 at 0.019. Extrapolating linearly to 0.0175 with N137r's uncertified 0.0059 at 0.02 gives about −1.2e−3, i.e. a likely bind. No N141 rule changes.
- **N140 checks (completes the N140 result):** e49 (`n140_verify.json`, GAP 0.019, CMIN 0.06, serialised; n42.json restored and verified identical) gave checks_ok True; retract_move 6.9e−14; min_gap 0.0190000; dev −1.98434849; eig vs e38 c3 1.7e−8; track_ok and band_ok True.
  - J0 ω (lab3 header) −2.77221 / 0.87480 / 1.81373 / 2.23905. The ordering is unchanged from N139 (−2.76730 / 0.87479 / 1.80428 / 2.23358): no swap.

## N143 (own idea; prospective, can fail): does J3's face exponent keep rising toward 2 from below? J3 + 0.035 → 0.03, from N130p, with e57 (checkpointing wrapper)
- **Why.**
  - On J3's face the J2-group multiplier (T1[J2]|E1/2, E1/2|A2, A2|T2[J3], equal) is 0.8311576 / 1.1764207 / 1.8074545 / 2.3476970 at 0.06 / 0.05 / 0.04 / 0.035. Values are re-read now with `lab3_frozen.py`; the 0.04 and 0.035 points are marginal (pg 2.3e−6 / 1.8e−6, structural, surviving polishing).
  - Local k is **1.905 / 1.925 / 1.958**: below 2 and rising, an accelerating approach to 2 from *below*. J0's face approaches 2 from *above* (k − 2 ≈ +0.5 f).
  - Does J3's exponent keep rising, fall back, or cross 2? No J3 run below 0.035 exists.
- **Run:** chain `k2/n143_chain_frozen.sh` (sha b849de5d2ed9945e024cb7ebbbb59851b47656e42c27755572c4afd831306bb9).
  - Settings: `N56_GAP=0.03 N36_OBJ=devc N36_DTARGET=-0.389 N36_C0=0.11405808`; start `n8_n36_3+_G035_devcm130p_14.json` (sha f2b94a8d…9978); suffix `_G03_devcm143`; MAXIT 400; CKPT_RESUME=1; log appended.
  - On a void (max|c − c₀| > 1e−3 over all segments), one scored restart `_G03_devcm143r` from the voided endpoint.
  - **L(0.03) ≈ −0.3749:** −0.320720 minus a trapezoid of Σλ 9.204 → ≈ 12.45 over 0.005. DTARGET 0.014 below it, as in N130.
  - N130's c peak was 2.5e−4.
- **Certificate rule for J3 (declared before the run, because of the documented structural floor):**
  - **Certified:** pg < 1e−6.
  - **Marginal-certified:** 1e−6 ≤ pg ≤ 1e−5, the pre-declared polishing restart `_G03_devcm143p` changes the J2-group λ by < 1e−6 relative, and all λ ≥ −1e−6. Scored, but flagged.
  - pg > 1e−5 → unscored.
  - The 0.04 / 0.035 reference points are themselves marginal under this definition.
- **H143a (face):** the J2 group intact (three binding, equal to 1e−3 relative) plus E|T2[J1].
  - G3/2|E1/2 or E1/2|T2 binding with λ ≥ 0.01 → face change; H143b then not scored.
  - Touching (λ < 0.01) is reported, not a face change.
- **H143b (primary): local k(0.035 → 0.03)** = ln(λ/2.3476970)/ln(7/6), in three bins:
  - "**falls back**": k < 1.958 (λ < 3.1751);
  - "**keeps rising below 2**": 1.958 ≤ k < 2.0 (λ in [3.1751, 3.1955));
  - "**crosses 2**": k ≥ 2.0.
  - Graded within 2e−3 of an edge.
  - Reference laws (descriptive; too close to score sharply): constant k 1.95846 (λ 3.17508); λf² linear in f, 2-point 1.96381 (3.17770); 4-point 1.93779 (3.16498); quadratic 1.95727; a + b/f² (0.04 / 0.035) 1.96865 (3.18007).
- **Secondary:** E|T2[J1] local k (1.935 at 0.04 → 0.035); Σλ; L at c₀; release count; J3 ω margin; (k − 2)/f_mid series (−1.71 / −1.68 / −1.12).
- **My prediction:** face intact; **keeps rising below 2, k ≈ 1.981 ± 0.015** (λ ≈ 3.188; the increments 0.019, 0.034 per falling step extrapolated linearly in f_mid); P(crosses 2) ≈ 10%, P(falls back) ≈ 15%; P(certified or marginal-certified) ≈ 75%.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*143*` outputs or checkpoints exist.
- **Review of N143 (fresh reviewer, read-only; re-read multipliers with lab3): go with amendments. Amendment 1 is essential.**
  - **Arithmetic** reproduces. Small fixes: λ 3.1751 corresponds to k 1.95846 (k 1.958 gives 3.17485); the third (k − 2)/f_mid is −1.11; 130p reads λ 2.3476981.
  - **DTARGET** is sensible (the target needs about 25% more mean Σλ: < 2% reachable). c peak 2.5–3e−4; P(void) ≈ 2%.
  - **Main flaw: the pin buffer.** The J2-group gaps sit at exactly 0.05 but at 0.0401 / 0.0401 / 0.04007 (at 0.04) and 0.0351 ×3 (at 0.035): e32 pins gaps anywhere within 1e−4 above the floor.
    - On the effective span Δ_N, k_eff = **1.905 / 1.944 / 1.967**: *decelerating*, not accelerating.
    - Nominal k at 0.03 could be shifted by −0.006 to +0.037 depending on where the gaps land, which is as wide as the middle bin. My "accelerating" rationale was this artefact.
  - **Marginal rule:** pg ≤ 1e−5 is defensible by error propagation (δk ≈ pg/(σ_min·λ·ln(Δ₀/Δ)) ≈ 2e−4 now, 1.2e−3 at 1e−5). But polishing-stability tests little; 0.04 was never polished; and polishing was not mandatory or automatic, with no 143rp suffix.
  - **Face:** G3/2|E1/2 and E1/2|T2 are adjacent to free levels, so their λ is zero by construction. "Binds" is impossible unless the T1[J0] → T2 span closes; face-change risk < 3%.
  - **Reviewer's predictions:** k_eff 1.981 ± 0.010. Amended bins: falls back 10%, keeps rising 78%, crosses 12%. P(score-eligible) ≈ 80% (fully certified ≈ 25%).
- **Amendments adopted (all five, before launch, 19:25 UTC):**
  1. **Score on k_eff** = ln(λ/2.3476981)/ln(0.1053000/Δ_N), where Δ_N = T1[J2]|E1/2 + E1/2|A2 + A2|T2[J3] at the scored endpoint (lab3 labels). Nominal k is reported.
     - **Bins:** "falls back" k_eff < **1.9669**; "keeps rising below 2" [1.9669, 2.0); "crosses 2" ≥ 2.0. Graded within 2e−3 of an edge.
     - **Reference laws in k_eff** (series on Δ_N 0.18 / 0.15 / 0.1202739 / 0.1053; descriptive): constant k_eff 1.9669; λf²-linear in f_eff (2-point) 1.9712; (4-point) 1.9440; a + b/f_eff² 1.9750.
  2. **Polishing is mandatory and automatic** if 1e−6 ≤ pg ≤ 1e−4: from the scored endpoint (143, or 143r after a void), suffix `…p`, same settings.
     - The chain reads pg from lab3 at 2e−4.
     - The polished endpoint is the scored one. Marginal-certified additionally requires the δk bound < 1e−3.
     - If polishing is skipped for any reason → unscored.
     - Chain `k2/n143_chain_frozen.sh` sha **66a8053dff54842297859f29f5df94f56a41aca606587fdceb048f5d08047cb1**.
  3. **Correction:** the 0.04 reference point (N127) was never polished; it does not meet the marginal-certified definition. It enters the references descriptively.
  4. **H143a rewritten as N130's structural check:** every gap adjacent only to free levels must have |λ| < 1e−8. Face classes:
     - "T1|E binds" or "T2[J3]|E binds" (λ ≥ 0.01);
     - "E|T2[J1] releases" (gap > floor + 2e−4);
     - "J2 group breaks" (any of the three > floor + 2e−4, or unequal λ beyond 1e−3 relative).
     - Any class → H143b not scored.
  5. **Rules restated:**
     - "Stuck" (an active λ < −1e−3) → unscored. "Target reached" → unscored.
     - KKT read at 2e−4, and it must agree with 1.5e−4.
     - Void check over all segments' logged iterates.
     - e49 at GAP 0.03 (serialised, n42 backup); J3 ω margin check.
     - Naming: the files carry sgn "+"; the history calls this J3's "−" face (devcm). Same face.
- **My prediction, revised in k_eff (disclosed: my registered "accelerating" basis was the pin artefact):** keeps rising below 2, **k_eff 1.980 ± 0.010** (k_eff increments 0.039 and 0.0225, ratio 0.58, give a next increment of ≈ 0.013). Falls back 12%, crosses 8%. Launched.

## Interim (2026-12-18 19:35 UTC; not a result)
- **N141 restart (`_G0175_devcm141r`):** 2 iterations, trust region collapsed. max|c − c₀| **6.36e−5** (valid). Logged r₀ 0.0224 < 0.04, so the bound holds. dev −2.16555343, c 0.11217330.
- **KKT (lab3, GAP 0.0175; 2e−4 / 1.5e−4 / 1e−4 agree):** pg **4.4e−6** (marginal, uncertified). Four face gaps at 0.0175000; λ 32.801181 (descriptive only); λ_c 4.5753.
- **E1/2|A2 at 0.0178411:** margin 3.41e−4, in the (2e−4, 2e−3] bin, not yet scored.
- **Polishing:** the pre-declared polishing restart `_G0175_devcm141p` (same settings, from the r endpoint, CKPT_RESUME=1) was launched at 19:34 UTC. Nothing is scored until it finishes.

## N141 result (`n36_0+_G0175_devcm141r.json` + polishing `…141p`, e57 via `ckpt_run.py`): valid but **uncertified after polishing → H141a and H141c unscored** (amendment 2)
- **Runs:**
  - First run voided (max|c − c₀| 1.30e−3).
  - Restart `…141r`: valid (6.36e−5; r₀ 0.0224), 2 iterations.
  - Polishing `…141p`: trust region collapsed at iteration 1 (rejects "no decrease" ×7), dev change 0. pg **4.4e−6** is unchanged. This repeats N137p exactly.
- **Descriptive only (lab3, GAP 0.0175; thresholds agree):**
  - Four face gaps at 0.0175000, λ **32.801181** each. λ_c 4.5753; σ_min 0.0397.
  - **E1/2|A2 at 0.0178411:** margin **3.41e−4**, which would fall in the (2e−4, 2e−3] bin I predicted, against the reviewer's centre +0.0008. A bind is not indicated.
  - k(0.0225 → 0.0175) = **2.00998**, nearest the trend reference (2.01023, −2.5e−4); Maxwell-corrected 2.00999. My k prediction (2.0101 ± 0.0006) is consistent, but unscored.
  - (k − 2)/f_mid = 0.499. Half-step from N140: k(0.019 → 0.0175) 2.00901.
- **Structural observation:** J0's endpoint pg is marginal at 0.02 (2.7e−6) and 0.0175 (4.4e−6) and survives polishing in both, yet certifies at 0.0225 (4.4e−7) and 0.019 (5.1e−7). So the marginal floor is not monotone in the gap; it may depend on the endpoint the void-restart lands on.
- **E1/2|A2 margin series** (0.025 / 0.0225 / 0.02 / 0.019 / 0.0175): 0.0193 / 0.0115 / 0.0059 (u) / 0.00141 / 0.00034 (u). ln(margin) falls ≈ 1440 per unit g, then ≈ 940: it is decelerating, consistent with an asymptotic approach (a touch) rather than a crossing.

## N144 (own idea; prospective, can fail): does E1/2|A2 cross into J0's face or approach the floor asymptotically? J0 + 0.0175 → 0.015, from N141r, with e57 (checkpointing wrapper)
- **Why.** The E1/2|A2 margin on J0's + face is 0.0193 / 0.0115 / 0.0059 (u) / 0.00141 / 0.00034 (u) at 0.025 / 0.0225 / 0.02 / 0.019 / 0.0175. Linear extrapolations of the last two predicted a bind before 0.0175, and that failed (descriptively).
  - The log-margin slope is decelerating (≈ 1440 → 940 per unit g), so the gap may *approach* the floor without crossing (a touch, λ ≈ 0) rather than bind with a positive multiplier.
  - At 0.015 the linear-in-g extrapolation gives −1.4e−3 (a clear bind); the log extrapolation gives ≈ +8e−5 (a touch).
- **Run:** chain `k2/n144_chain_frozen.sh` (sha c8a65d7012227a32154d45ccf3baf37899ebaad3243a4600f02d4f778c8813e0).
  - Settings: `N56_GAP=0.015 N36_OBJ=devc N36_DTARGET=-2.5675 N36_C0=0.11223692`; start `n8_n36_0+_G0175_devcm141r_14.json` (sha 227f0ed3…0ccc; valid, uncertified); suffix `_G015_devcm144`; MAXIT 400; CKPT_RESUME=1; appended log.
  - **Void and polishing:** on a void (max over all segments > 1e−3), one scored restart `…144r`. Polishing `…p` is mandatory and automatic if 1e−6 ≤ pg ≤ 1e−4 (pg read from lab3 at 2e−4). The polished endpoint is the scored one.
  - **L(0.015) at c₀ = −2.54824:** the certified 0.019 L (−1.98408) minus 4·∫λ dg, with λ ∝ f^−2.009 under a persisting face. DTARGET = L − 1.285 f = **−2.5675**. If E1/2|A2 binds, the target is further out of reach (harmless).
- **H144a (primary; E1/2|A2 at the scored endpoint, by label):**
  - "**binds**": within 2e−4 of the floor with λ ≥ 0.01 relative to the face λ → face change (all λ reported).
  - "**touches**": within 2e−4 with relative λ < 0.01 (including λ ≈ 0).
  - "**clear**": margin > 2e−4.
- **Score eligibility:** certified (pg < 1e−6, λ ≥ −1e−6), or marginal-certified as in N143 (1e−6 ≤ pg ≤ 1e−5 after the mandatory polishing, with a margin-error bound pg/σ_min < 1e−4). Otherwise unscored (descriptive).
- **Secondary (descriptive):** face λ and k(0.019 → 0.015) against trend 2.0088 / a + b/f² / constant (references to be computed from certified points only, at scoring time); (k − 2)/f_mid; G3/2|G3/2; L at c₀; J0 ω order; e49 at 0.015.
- **My prediction:** **touches** (P 0.45), binds 0.35, clear 0.20; P(score-eligible) ≈ 0.45 (J0's marginal pg recurred at 0.02 and 0.0175).
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*144*` outputs or checkpoints exist.
- **Review of N144 (fresh reviewer, read-only; lab3 re-reads): go with amendments. The primary as written cannot do its job.**
  - **Arithmetic** reproduces (L −2.548236; exact trend integral −2.548234; DTARGET −2.5675). First-run void risk ≈ 85% (3 of 3 recent J0 first runs voided); restarts were valid (r₀ ≈ 0.022–0.024, |Δc| ≤ 6e−4). The 141r start is fine.
  - **"Binds" is structurally impossible.** E1/2|A2 lies between two free levels. Forced into lab3's active set, its λ is 2.2e−8 (141r) / 6.4e−8 (140r) against a face λ of 32.8 / 27.8, with pg unchanged. The T1[J2] → T2[J3] span is 0.440 → 0.424 and would have to close to 0.045. G3/2|G3/2 already "touches" at every J0 point with λ ≈ 1e−7.
  - **My margin-series reading was wrong.** Log slopes 87 / 206 / 269 / 1432 / 944: the "deceleration" rests on one pair of points. My "+8e−5" needed an undisclosed slope of 580; a constant slope gives +3.2e−5. The series reflects where the optimizer leaves the free levels, not physics.
  - **My marginal rule** (pg/σ_min < 1e−4) has the units of a multiplier, not a gap, and would have failed 141r (1.11e−4). Free-level positions are not fixed by stationarity at all.
  - **Chain bugs:** `chk` crashes on a segment with zero accepted steps (as in 137p and 141p), which aborts before DONE, or before polishing after a void restart. Double void, maxit, pin cycling, target reached and stuck have no stated outcome.
  - **Reviewer's predictions:** binds < 1%, touches 0.80, clear 0.19; k 2.0084 ± 0.0005 (trend nearest ≈ 75%); P(score-eligible) ≈ 0.5.
- **Amendments adopted (all four, before launch, 19:59 UTC):**
  1. **H144a becomes a structural check** (as N130/N143): |λ(E1/2|A2)|/λ_face < 1e−6, plus whether e32 pinned it. Touch vs clear is **descriptive only**. My registered class prediction ("touches 0.45 / binds 0.35") is withdrawn as ill-posed; it is recorded here, not scored.
  2. **Primary H144c: k(0.019 → 0.015)**, nearest of three, with references frozen now from the certified points (0.03 / 0.025 / 0.0225 / 0.019):
     - a + b/f² (0.0225 / 0.019) **2.00699** (λ 44.687);
     - λf² linear in f (last three certified) **2.00859** (λ 44.704; the 4-point fit gives 2.00868, reported);
     - constant k **2.01046** (λ 44.723).
     - Midpoints **2.00779 / 2.00952**; graded within ±3e−4. Maxwell-corrected k reported.
     - Scored only if the four-gap face persists (G3/2|G3/2 and E1/2|A2 with relative λ < 1e−6).
  3. **Marginal rule** (N143's δk form): 1e−6 ≤ pg ≤ 1e−5 after the mandatory polishing, and pg/(σ_min·λ·ln(0.019/0.015)) < 1e−3. Otherwise unscored.
  4. **Chain fixed:** `chk` uses max(…, default=0). Chain sha **13c0a6da3c93e1030a9e56b23044c3d05641bf377e52b4baad3a6ae9cb3abcb5**. Unscored classes: double void, maxit without certification, target reached, stuck (an active λ < −1e−3); pin cycling is reported.
     - **Disclosure:** the running N143 chain has the same `chk` bug. If it triggers there, I will run the registered polishing manually from the scored endpoint.
- **My prediction (disclosed: I have seen N141's uncertified half-step k(0.019 → 0.0175) = 2.00901):** trend nearest, **k 2.0084 ± 0.0005** ((k − 2)/f_mid drifting from 0.504 to ≈ 0.49 at f_mid 0.017). P(score-eligible) ≈ 0.45. Launched.

## N143 result (`n36_3+_G03_devcm143.json`, e57 via `ckpt_run.py`): valid, **fully certified** KKT minimum (pg 4.9e−7, so no polishing); J3's face is intact. J2-group λ **3.1797592**, **k_eff(0.035 → 0.03) 1.97409: "keeps rising below 2"** (7.2e−3 above the 1.9669 edge; not graded). My prediction (k_eff 1.980 ± 0.010) and the reviewer's (1.981 ± 0.010) **met**.
- **Run:** 160 iterations, trust region collapsed. max|c − c₀| **3.17e−4** (valid). dev −0.32086 → −0.37432517, c 0.11410026. "E57 releases 24 [8, 13]" (cosmetic, free gaps).
- **KKT (`lab3_frozen.py`, GAP 0.03; 2e−4 and 1.5e−4 agree):** 5 active, pg **4.86e−7**, λ_c −4.59897, σ_min 0.0261, rank 6. **The first fully certified J3 point below 0.05.**
  - J2 group T1[J2]|E1/2, E1/2|A2, A2|T2[J3]: **3.1797592** each (equal to 3e−9), each gap at 0.0301000, so Δ_N = **0.0903000** (pin buffer +1e−4 each, as at 0.035).
  - E|T2[J1] **2.8638900** (still binding; no release).
- **H143a (structural check):** holds.
  - Free-adjacent gaps |λ| < 1e−8: E1/2|T2 at 0.0301481 has λ −2.1e−10.
  - G3/2|E1/2 0.0330, A1|G3/2 0.0314, E|E5/2 0.0308: inactive.
  - T1|E (0.0853) and T2[J3]|E (0.0966) do not bind. No face class applies.
- **H143b:** k_eff = ln(3.1797592/2.3476981)/ln(0.1053/0.0903) = **1.97409**. Nominal k 1.96801. δk bound 3.8e−5.
  - Reference laws in k_eff (descriptive): a + b/f_eff² 1.9750 (nearest, −0.9e−3); λf²-linear 2-point 1.9712; constant 1.9669; 4-point 1.9440.
- **Descriptive:**
  - **k_eff series** 1.9055 / 1.9444 / 1.9669 / **1.9741**. Increments 0.039 / 0.0225 / 0.0072 (per unit f_mid 3.9 / 3.0 / 1.5): rising, but decelerating sharply. That is consistent with leveling off below 2. (k_eff − 2)/f_eff_mid −1.72 / −1.23 / −0.88 / −0.79.
  - **E|T2[J1]** local k on the same span ratio: **1.833**, falling (1.935 at 0.04 → 0.035). The two J3-face multipliers move in opposite directions.
  - Σλ 12.4032. **L at c₀** = −0.374325 + 4.59897 × 4.22e−5 = **−0.374131** (expected ≈ −0.3749).
- **Checks:** e49 (GAP 0.03) running, serialised; appended when done.

## N145 (own idea; prospective, sharp): which law governs J3's face exponent? J3 + 0.03 → 0.025, from N143 (certified), with e57 (checkpointing wrapper)
- **Why.** On the effective span, J3's k_eff is 1.9055 / 1.9444 / 1.9669 / 1.9741 and decelerating. At the next step the candidate laws separate by ≈ 4e−3 in k_eff, as wide as J0's discriminations (N139/N140).
- **Run:** chain `k2/n145_chain_frozen.sh` (sha cab8a834a7372ff5e6e392f76c01486d105b1559aa49f14f2dd466c4c67e00d3; N143's chain with gap, target, start and names changed, and `chk` fixed with default=0).
  - Settings: `N56_GAP=0.025 N36_OBJ=devc N36_DTARGET=-0.463 N36_C0=0.11405808`; start `n8_n36_3+_G03_devcm143_14.json` (sha 1635bf38…d1b7); suffix `_G025_devcm145`; MAXIT 400; CKPT_RESUME=1; appended log.
  - **Void:** max over all segments > 1e−3 → one scored restart `…145r`.
  - **Polishing:** mandatory and automatic if 1e−6 ≤ pg ≤ 1e−4; the polished endpoint is scored.
  - **L(0.025) at c₀ ≈ −0.44927:** −0.374131 minus a trapezoid of Σλ 12.403 → ≈ 17.65 over 0.005. DTARGET 0.014 below, as N130/N143.
- **H145a (structural, as N143 amendment 4):** free-adjacent |λ| < 1e−8, and none of the classes "T1|E binds", "T2[J3]|E binds", "E|T2[J1] releases", "J2 group breaks". Any class → H145b not scored.
- **H145b (primary, sharp): nearest of three laws in k_eff** = ln(λ/3.1797592)/ln(0.0903/Δ_N), with Δ_N the measured three-gap span. References are evaluated at Δ_N = 0.0753 (the observed +1e−4 buffer); if Δ_N differs, the laws are recomputed at the measured Δ_N with the same formulas.
  - **constant k_eff 1.97409**;
  - **λf_eff² linear in f_eff** (0.035 / 0.03 certified pair) **1.97799**;
  - **a + b/f_eff²** (same pair) **1.98137**.
  - Midpoints **1.97604 / 1.97968**; graded within ±3e−4.
  - Also reported: the bin (falls back < 1.97409 / keeps rising [1.97409, 2.0) / crosses ≥ 2), nominal k, the quadratic-in-f_mid extrapolation of the k_eff series (1.97494), and the 3-point quadratic λf² law (1.98046).
- **Score eligibility:** certified; or marginal-certified (1e−6 ≤ pg ≤ 1e−5 after the mandatory polishing, with δk = pg/(σ_min·λ·ln(0.0903/Δ_N)) < 1e−3). Unscored classes: double void, maxit uncertified, target reached, stuck, polishing skipped.
- **Secondary:** E|T2[J1] local k (1.935 → 1.833: still falling?); Σλ; L at c₀; release count; J3 ω margin; e49 at 0.025.
- **My prediction:** k_eff **1.9765 ± 0.003**. Nearest law: trend 0.50, constant 0.40, a + b/f² 0.10. P(keeps rising) ≈ 0.75. P(score-eligible) ≈ 0.75.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*145*` outputs or checkpoints exist.
- **N143 checks (completes the N143 result):** e49 (`n143_verify.json`, GAP 0.03, CMIN 0.06, serialised; n42.json restored and verified identical) gave checks_ok True; retract_move 1.0e−13; min_gap 0.0301000; dev −0.37432517; eig vs e38 c3 6.4e−9; track_ok and band_ok True. J3 ω (lab3) −2.98843 / 0.01994 / 2.74460 / 2.83490.
- **Review of N145 (fresh reviewer, read-only; lab3 re-reads): go with amendments (1 and 3 required).**
  - **Arithmetic** reproduces: k_eff series, references 1.97409 / 1.97799 / 1.98137, midpoints, L −0.4492 (Simpson −0.4480). P(target reached) < 1%; P(void) ≈ 4%.
  - **Chain** correct. Caveat: the all-segment void check and the 1.5e−4 KKT agreement are done by hand.
  - **Recomputing at the measured Δ_N is robust:** over Δ_N 0.0750–0.0756 the references move ≤ 7e−5.
  - **Error from the marginal 0.035 point:** δλ/λ = pg/(σ_min·λ) = 3.3e−5 shifts the references by 2.3e−4 / 1.7e−4 / 1.3e−4, comparable to the ±3e−4 grading band.
  - **The marginal δk < 1e−3 test is vacuous** (pg 1e−5 gives δk ≈ 4.8e−4).
  - **Laws are 2-point extrapolations.** In backtests, a + b/f² was nearest three times, with residuals +0.0087 / +0.0061 / −0.0009. The 0.05/0.03 pair gives 1.9593 / 1.9710 / 1.9801.
  - **Face risk < 3%.** E|E5/2 is free-adjacent; T2[J1]|E5/2 is closing (0.067 now; watch it later).
  - **Reviewer's prediction:** k_eff 1.9748 ± 0.004; nearest: constant 0.62, trend 0.27, a + b/f² 0.11; keeps rising 0.57; P(score-eligible) ≈ 0.85.
- **Amendments adopted (all five, before launch, 20:25 UTC):**
  1. **Free-adjacent test made relative:** |λ|/λ_face < 1e−6 (130p's E1/2|T2 reads 9.0e−9 in absolute terms).
  2. **Catch-all face class:** any other gap within 2e−4 of the floor with λ ≥ 0.01 → face change; H145b not scored.
  3. **Grading band** ±max(3e−4, δk_end + 2.3e−4), with δk_end = pg/(σ_min·λ·ln(0.0903/Δ_N)) at the scored endpoint. Marginal-certified endpoints additionally need δk_end < 3e−4.
  4. **Correction:** E|T2[J1]'s effective-span series is 1.941 → 1.833 (1.935 was nominal).
  5. The 0.05/0.03-pair references (1.9593 / 1.9710 / 1.9801) are reported descriptively.
- **My prediction (unchanged):** k_eff 1.9765 ± 0.003; trend 0.50, constant 0.40, a + b/f² 0.10. Launched.

## N142 result (`n36_2+_G015_devcm142.json`, e57 via `ckpt_run.py`): valid, **not converged → H142a and H142b unscored**. Descriptively, the J0 group **released on this path too**, further than N136, and N136 is shown to be unconverged.
- **Run:** dev −0.248784 → −0.2625182 at maxit (400). "E57 releases 246 [4, 10, 11, 12]" (pin cycling). max|c − c₀| **2.85e−5** (valid; a void was impossible).
  - dev still falling: −1.0e−6 over the last 100 iterations, which fails amendment 2's < 2e−7 eligibility for H142b. N136p was −6.7e−8.
- **KKT (lab3, GAP 0.015; 2e−4 and 1.5e−4 agree):** pg **1.65e−4**, above the 1e−4 polishing band, so no polishing restart was eligible and the endpoint is uncertified. λ_c −2.848; rank 7. At 1e−4 the fit fails (pg 0.038).
- **Descriptive:**
  - **J0 group (labels):** T1[J0]|A1 0.0156731 (+6.7e−4), A1|G3/2 0.0150164, G3/2|E1/2 0.0150110, E1/2|T2 **0.0207570** (+5.76e−3). Multipliers on the floor gaps −2.8e−8 / −1.4e−7 (≈ 0).
  - **Span excess S − 4g = 6.46e−3**, against N136p's 3.36e−3: released, by span, on both paths.
  - **J2 group** 2.062054 / 2.062050 / 2.062048 (equal to 3e−6), against N136p's 2.019157 (+2.1%). T1|E 0.19000.
  - **dev_corr (penalty-identity λ_c):** N142 **−0.2624550**, N136p −0.2624387. N142 is lower by 1.63e−5 and still descending.
    - By amendment 6's sign reading, **N136 was unconverged**; this is not evidence for two minima. Both runs drift along the same released branch (span opening, J2 λ rising) under pin cycling.
- **Predictions:**
  - Mine: H142a "released", descriptively consistent but unscored; H142b "same", unscored (the endpoints differ, but neither is stationary).
  - Reviewer's: H142a released 0.55, consistent; H142b unscored 0.10, which is what happened.
- **Reading:**
  - The release of J2's J0 group by gap 0.015 is robust to the path: both a one-step and a short-step approach release it, against all smooth extrapolations of the certified path, which projected it still bound.
  - The released configuration is not reached within 400 e57 iterations. N136's J2 λ (2.019) and its descriptive k (2.208) are lower bounds on a still-moving value: N142 gives k(0.025 → 0.015) = 2.249 descriptively.
  - e57's pin cycling on the degenerate J0 span blocks certification here.

## N146 (own idea; prospective, can fail): where does J2's J0 group release? J2 + 0.0175 → 0.016, from N138 (certified, λ_J0 0.0607), with e57 (checkpointing wrapper)
- **Why.** On J2's face the J0-group multiplier is 0.1459 / 0.1297 / 0.0949 / 0.0607 (certified) at 0.03 / 0.025 / 0.02 / 0.0175. At 0.015, both paths (N136, N142) released the group (span excess 3.4e−3 / 6.5e−3, uncertified).
  - Smooth fits of the certified points project λ_J0(0.016) = **+0.040** (linear), +0.035 (quadratic), +0.032 (cubic), +0.030 (quadratic in 1/g): still bound.
  - The release evidence at 0.015 says it must vanish somewhere in (0.015, 0.0175]. So 0.016 splits the interval.
  - Not a reproduction: no J2 run at 0.016 exists.
- **Run:** chain `k2/n146_chain_frozen.sh` (sha 829e34bfb7547174c264cf1bf65bdcd357fb927b10482d032b3b9676f7665787; N145's chain with J2 settings).
  - Settings: `N56_GAP=0.016 N36_OBJ=devc N36_DTARGET=-0.2675 N36_C0=0.11381180334056562`; start `n8_n36_2+_G0175_devcm138_14.json` (sha 18d12189…4d965); suffix `_G016_devcm146`; MAXIT 400; CKPT_RESUME=1; appended log.
  - On a void, restart `…146r`. Mandatory polishing `…p` if 1e−6 ≤ pg ≤ 1e−4.
  - **L(0.016) ≈ −0.2568:** −0.24878 minus a trapezoid of Σλ 4.88 → ≈ 5.75 over 0.0015. DTARGET ≈ 0.011 below, as N136. Void bound ≈ ‖r₀‖/40 < 1e−3.
- **H146a (primary; N136's amended span classes, by label):**
  - **bound:** all four J0-group gaps within floor + 2e−4 and λ_J0 ≥ 0.01, at a certified or marginal-certified endpoint (δλ_J0 = pg/σ_min < 0.003).
  - **weak:** 1e−4 ≤ λ_J0 < 0.01 under the same conditions.
  - **released:** S − 4g > 8e−4, scored even if uncertified, provided the run is valid and S − 4g exceeds 8e−4 at each of the last 50 accepted iterates (span-based, as N142 amendment 3).
  - **at threshold / indeterminate:** otherwise, including uncertified with S − 4g ≤ 8e−4.
- **H146b (only if bound, sharp): λ_J0(0.016)** against the fits: below +0.031 → "accelerating" (toward release); [0.031, 0.037) → "quadratic"; ≥ 0.037 → "linear or slower". J2-group k(0.0175 → 0.016) reported against the last local k 2.168.
- **Secondary:** J2-group λ; T1|E; Σλ; dev_corr (penalty identity); release count; e49 at 0.016 (if certified).
- **My prediction:** **released** (P 0.55; the 0.015 release was large and still opening, which suggests the onset is well above 0.015), bound 0.35 (then λ_J0 ≈ 0.02, "accelerating"), other 0.10.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*146*` outputs or checkpoints exist.
- **Review of N146 (fresh reviewer, read-only): go with amendments.**
  - **Arithmetic** reproduces. Fits the text left out: quadratic in g on all 4 points 0.041; linear in 1/g 0.046.
    - Every smooth fit reaches λ_J0 = 0 only below 0.015 (0.0130–0.0150), so a continuous λ → 0 cannot explain the release at 0.015.
    - L(0.016) −0.2564 to −0.2568 (forward from N138 or back from N142). DTARGET is unreachable. A void is impossible (‖r₀‖ ≈ 0.0187, bound 4.7e−4).
  - **Chain** correct; shas match; no `*146*` files.
  - **Span history (hist T_omega):** in N136/N142 the span excess never closed (minima 2.2e−3 / 5.1e−3), then crept up while dev_corr fell. N138's bound face sits at ≈ 4.0e−4.
  - **The real confound runs the other way:** a 0.016 run starts at excess ≈ 6.4e−3 (N138's span against the lower floor). If it is still closing slowly at maxit, it would pass the last-50 rule and score "released" spuriously.
  - **Release estimate:** N142's excess ≥ 6.46e−3 and rising, with span slopes −2 to 1.4, puts g* ≈ 0.0161–0.0175. But a first-order or basin effect could leave a bound local minimum reachable from N138.
  - **Weak cannot be resolved** under marginal certification (δλ up to 0.003). H146b has no edge band, and the 1/g fit (0.0307) sits 3e−4 from the 0.031 edge.
  - **Reviewer's prediction:** released 0.50, bound 0.35 (λ_J0 0.028 ± 0.008, accelerating), other 0.15.
- **Amendments adopted (all five, before launch, 20:54 UTC):**
  1. **"Released"** additionally requires, over the last 100 accepted iterates: S − 4g at the end ≥ its value 100 iterates earlier (opening, not closing), and dev_corr decreasing.
  2. **At a released endpoint,** the J0-group gaps still on the floor must have |λ| < 1e−4 at lab3 thresholds 2e−4 and 1.5e−4; otherwise "partial release / other".
  3. **"Bound"** requires λ_J0 − δλ ≥ 0.01 (δλ = pg/σ_min). "Weak" and "at threshold" require full certification (pg < 1e−6).
  4. **H146b edge band** ±1e−3.
  5. **Stated limit:** "released" shows only that the N138 start is captured by the released branch at 0.016. It does not prove the bound face ceases to be stationary there.
- **My prediction (unchanged):** released 0.55, bound 0.35 (λ_J0 ≈ 0.02, accelerating), other 0.10. Launched.

## N145 result (`n36_3+_G025_devcm145.json` + mandatory polishing `…145p`, e57 via `ckpt_run.py`): valid, **marginal-certified** (pg 2.78e−6, δk 1.3e−4 < 3e−4); face intact. J2-group λ **4.548227**, **k_eff(0.03 → 0.025) 1.96494: "falls back"**, 9.2e−3 *below* the constant law and below all three references. **H145b: constant nearest** (formally; not graded). My prediction (k_eff 1.9765 ± 0.003, trend nearest) **failed** (−3.9σ, wrong law). The reviewer's nearest-law call (constant 0.62) was **met**; their k_eff 1.9748 ± 0.004 **failed** (−2.5σ).
- **Runs:**
  - First run: 112 iterations, trust region collapsed, dev −0.37432 → −0.44829634, "E57 releases 20 [8, 14]", pg 3.52e−6 (marginal).
  - Automatic polishing `…145p`: 3 iterations, dev change +3e−10, pg **2.78e−6**. λ changed by 1.1e−7 relative.
  - max|c − c₀| over both segments **3.88e−4** (valid).
- **KKT (lab3, GAP 0.025; 2e−4 and 1.5e−4 agree):** 5 active, λ_c −5.42252, σ_min 0.02666, rank 6.
  - J2 group **4.548227** each (equal to 4e−9). Gaps 0.0251 / 0.0251 / 0.0250622, so Δ_N = **0.0752622**.
  - E|T2[J1] **3.899877**.
- **H145a (structural check):** holds.
  - E1/2|T2 at 0.0251248 has λ −2.5e−8, relative 5.5e−9 < 1e−6.
  - No other gap within 2e−4 of the floor has λ ≥ 0.01. T1|E 0.0851, T2[J3]|E 0.0898 are clear.
- **H145b:** k_eff = ln(4.548227/3.1797592)/ln(0.0903/0.0752622) = **1.96494** (nominal 1.96319).
  - References recomputed at the measured Δ_N: constant **1.97409**, trend 1.97800, a + b/f² 1.98138. Midpoints 1.97604 / 1.97969.
  - Grading band ±3.56e−4: not graded. The value lies 9.2e−3 below the nearest law, so **no registered law describes it**.
  - The 0.05/0.03-pair references (descriptive): 1.9593 / 1.9710 / 1.9801.
- **Descriptive:**
  - **k_eff series** 1.9055 / 1.9444 / 1.9669 / 1.9741 / **1.9649**: the J3-face exponent **peaked between 0.035 and 0.025 and turned down**.
  - **E|T2[J1]** effective local k **1.941 → 1.833 → 1.695**, falling faster each step.
  - **T2[J1]|E5/2**, which shares the level T2[J1] with E|T2[J1], is closing: 0.0670 → **0.0487** (margin 0.0237). This is the reviewer's "watch it later" gap. Linearly it reaches the floor near g ≈ 0.019.
    - **Reading (descriptive, not proved):** the face is approaching a rearrangement on the T2[J1] side, and the J2-group exponent turned down as that gap closed.
  - Σλ 17.5446. **L at c₀** = −0.4482963 + 5.42252 × 4.98e−5 = **−0.448026** (expected ≈ −0.4492 trapezoid / −0.4480 Simpson).
- **Checks:** e49 (GAP 0.025) running, serialised; appended when done.
- **Reading:** the "approach to 2 from below" story (N143) does not continue: J3's exponent is non-monotone. Two-point laws extrapolated one step fail by 9e−3 here, even though they held to 1e−4 on J0. The J3 face is not in a scaling regime at these gaps.

## N147 (own idea; prospective, can fail): does J3's face exponent keep falling after its peak? J3 + 0.025 → 0.02, from N145p, with e57 (checkpointing wrapper)
- **Why.**
  - J3's k_eff peaked and turned down: 1.9741 → 1.9649.
  - E|T2[J1]'s effective k falls faster each step: 1.941 / 1.833 / 1.695.
  - Is the turn a one-step fluctuation (rebound), or the start of a decline? No J3 run below 0.025 exists.
  - The two candidate explanations disagree. A rearrangement on the T2[J1] side predicts a continued decline. A non-monotone wiggle of a near-scaling multiplier predicts a rebound toward ≈ 1.97.
- **Run:** chain `k2/n147_chain_frozen.sh` (sha f21c9c68536561c8cef50cda5ff32a2c05e4baf2501d0d17ad460a52c8598819).
  - Settings: `N56_GAP=0.02 N36_OBJ=devc N36_DTARGET=-0.5723 N36_C0=0.11405808`; start `n8_n36_3+_G025_devcm145p_14.json` (sha 99eb2128…2942); suffix `_G02_devcm147`; MAXIT 400; CKPT_RESUME=1; appended log.
  - On a void, restart `…147r`. Mandatory automatic polishing `…p` if 1e−6 ≤ pg ≤ 1e−4.
  - **L(0.02) ≈ −0.5583:** −0.448026 minus a trapezoid of Σλ 17.545 → ≈ 26.6 over 0.005. DTARGET 0.014 below, as N130/N143/N145.
  - c peaks have been growing: 2.5e−4 / 3.2e−4 / 3.9e−4.
- **H147a (structural; as N145 amendments 1–2):**
  - Free-adjacent |λ|/λ_face < 1e−6.
  - Face classes: T1|E, T2[J3]|E, **T2[J1]|E5/2** (margin 0.0237 at 0.025) or any other gap binding with λ ≥ 0.01; E|T2[J1] releases; J2 group breaks.
  - Any class → H147b not scored. A T2[J1]|E5/2 touch (λ ≈ 0) is reported, not a class.
- **H147b (primary): k_eff(0.025 → 0.02)** = ln(λ/4.548227)/ln(0.0752622/Δ_N), with Δ_N measured.
  - "**keeps falling**": k_eff < 1.96494 (λ < 7.039 at Δ_N 0.0602622).
  - "**rebounds**": k_eff ≥ 1.96494.
  - Graded within ±max(5e−4, δk_end + 2e−4) of the edge.
- **H147c (co-primary): E|T2[J1] effective local k** = ln(λ_E/3.8998772)/ln(0.0752622/Δ_N).
  - "**accelerating decline**": < 1.557, i.e. a drop larger than the last 0.138 (1.833 → 1.695).
  - "**steady/slowing decline**": [1.557, 1.695).
  - "**turns up**": ≥ 1.695.
- **Score eligibility:** as N145 (certified; or marginal-certified with δk_end < 3e−4 after polishing). Unscored classes: double void, maxit uncertified, target reached, stuck, polishing skipped.
- **Secondary:** T2[J1]|E5/2 margin; E|E5/2 and A1|G3/2 margins; Σλ; L at c₀; J3 ω margin; e49 at 0.02.
- **My prediction:**
  - H147b: **keeps falling**, k_eff ≈ **1.956 ± 0.006** (linear in f_mid of the last two values) (P 0.65).
  - H147c: **accelerating decline** (P 0.55).
  - P(score-eligible) ≈ 0.7.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*147*` outputs or checkpoints exist.
- **N145 checks (completes the N145 result):** e49 (`n145_verify.json`, GAP 0.025, CMIN 0.06, serialised; n42.json restored and verified identical) gave checks_ok True; retract_move 3.3e−12; min_gap 0.0250622; dev −0.44829634; eig vs e38 c3 8.1e−9; track_ok and band_ok True.
- **Correction to the N145 reading** (from the N147 review's read-only flatness and dec analysis at 145p):
  - E5/2 is a free spinor level: moving it alone costs nothing (d dev/d gap ≈ 2e−8). So **T2[J1]|E5/2 cannot bind**; it can only touch, and it closes passively as T2[J1] rises (E5/2 stays at ω ≈ 0.086–0.087).
  - Its margin series is 0.059 / 0.049 / 0.037 / 0.024, which reaches the floor near g ≈ 0.016–0.017, not ≈ 0.019 as I wrote.
  - **My "approaching face rearrangement" reading is withdrawn.**
  - dec shows J2's diagonal term scaling as Δ^−1.003 (pure k = 2). The sub-2, falling k_eff comes from cross terms with T2[J1], T2 and T1, each growing ≈ 10% per step as the E|T2[J1] pin drags T2[J1] upward: a smooth redistribution.
  - The downturn's sign holds on every abscissa (nominal 1.96319; uniform-buffer 1.97037), but its size depends on the abscissa.
- **Review of N147 (fresh reviewer, read-only): go with amendments.**
  - **Chain** correct (start 145p).
  - **L(0.02):** −0.5561 by the power-law integral (the trapezoid overshoots by 2.2e−3), so DTARGET −0.5723 is 0.016 below L: acceptable and unreachable.
  - **Void risk:** initial residual 0.124; c peak ≈ 4.5e−3 × residual ≈ 5.6e−4; P(void) ≈ 10%.
  - **H147b tests only a non-smooth rebound:** every smooth extrapolation falls below the edge (linear 1.9558, quadratic-5 1.9597, quadratic-4 1.9488, quadratic-3 1.9394; second differences ≈ −0.016).
  - **H147c** had no band and used the J2 span; on E|T2[J1]'s own gap the series is 1.9406 / 1.8329 / 1.6997.
  - **Reviewer's predictions:**
    - k_eff 1.950 ± 0.010; keeps falling 0.85; accelerating fall 0.45.
    - H147c accelerating 0.6 (k_E 1.54 ± 0.04).
    - T2[J1]|E5/2 clear 0.85, touch 0.15.
    - Face change < 3%; P(score-eligible) ≈ 0.8.
- **Amendments adopted (all four, before launch, 21:25 UTC):**
  1. **"Why" corrected as above.** T2[J1]|E5/2 moves into the free-adjacent structural check (a bind is impossible). The downturn is attributed descriptively to cross-term redistribution, not to a face change.
  2. **H147b in three bins** (k_eff, same band ±max(5e−4, δk_end + 2e−4)): **rebounds** ≥ 1.96494; **linear-or-slower fall** [1.9476, 1.96494); **accelerating fall** < 1.9476.
  3. **H147c on E|T2[J1]'s own gap:** k_E = ln(λ_E/3.8998772)/ln(g_E(0.025)/g_E(0.02)), with g_E the measured E|T2[J1] gap (0.0251 at 0.025). Edges **1.5664 / 1.6997**: accelerating decline < 1.5664; steady/slowing [1.5664, 1.6997); turns up ≥ 1.6997. Band ±0.005.
  4. Nominal and uniform-buffer k, the buffers and the c offset are reported. DTARGET −0.5723 is stated as 0.016 below the power-law L.
- **My prediction (updated to the new bins; the value is unchanged):** k_eff **1.956 ± 0.006**: linear-or-slower fall 0.60, accelerating 0.25, rebound 0.15. H147c accelerating 0.55. Launched.

## N147 result (`n36_3+_G02_devcm147.json` + mandatory polishing `…147p`, e57 via `ckpt_run.py`): valid, **marginal-certified** (pg 1.45e−6, δk 3.9e−5); face intact. J2-group λ **6.987714**, **k_eff(0.025 → 0.02) 1.93624: "accelerating fall"** (1.14e−2 below the 1.9476 edge; not graded). **H147c: E|T2[J1] own-gap k 1.54605: "accelerating decline"** (2.0e−2 below 1.5664; not graded).
- **Predictions:**
  - **H147b:** mine (k_eff 1.956 ± 0.006, linear-or-slower 0.60) **failed** (−3.3σ; the wrong bin). The reviewer's (1.950 ± 0.010, accelerating 0.45) value is −1.4σ off and their bin was right.
  - **H147c:** mine (accelerating 0.55) and the reviewer's (accelerating 0.6, k_E 1.54 ± 0.04) **met**.
- **Runs:**
  - First run: 100 iterations, trust region collapsed. dev −0.44830 → −0.55601825. max|c − c₀| **4.99e−4** (valid). "E57 releases 31 [12, 13, 14]" (free gaps).
  - Polishing `…147p`: no step accepted. The endpoint and pg are unchanged.
- **KKT (lab3, GAP 0.02; 2e−4 and 1.5e−4 agree):** 6 active, pg **1.45e−6**, λ_c −6.51712, σ_min 0.02428, rank 7.
  - J2 group **6.987714** each (equal to 3e−9). Gaps 0.0201 / 0.0201 / 0.020092, so Δ_N = **0.060292**.
  - E|T2[J1] **5.498070** (gap 0.0201).
- **H147a (structural):** holds.
  - G3/2|E1/2 (0.0201055) and E1/2|T2 (0.0201333) touch with λ −2.8e−8 / −2.5e−8 (relative 4e−9).
  - T2[J1]|E5/2 is **clear** at 0.0301764 (margin 0.0102; reviewer ≈ 0.009).
  - E|E5/2 0.0287, A1|G3/2 0.0221, T1|E 0.0842, T2[J3]|E 0.0798: clear. No class.
- **Abscissae:** k_eff 1.93624; nominal 1.92439; uniform-buffer 1.93302. All three fall, and fall faster.
- **Descriptive:**
  - **k_eff series** 1.9055 / 1.9444 / 1.9669 / 1.9741 / 1.9649 / **1.9362**: second differences −0.016 / −0.016 / **−0.020**, i.e. a smooth, slightly accelerating curvature.
  - **E|T2[J1] own-gap k** 1.9406 / 1.8329 / 1.6997 / **1.5461**.
  - Σλ 26.4612. **L at c₀** = −0.5560183 + 6.51712 × 6.63e−5 = **−0.555586** (power-law expectation −0.5561).
  - c offset 6.6e−5 at the endpoint.
- **Checks:** e49 (GAP 0.02) running, serialised; appended when done.
- **Reading:**
  - Below 0.03, J3's face is in a smooth crossover, not a scaling regime. The J2-group exponent curves down at a nearly constant rate (second difference ≈ −0.016 to −0.020 per step), while E|T2[J1]'s exponent falls by ≈ 0.11–0.15 per step.
  - The redistribution mechanism the reviewer identified (cross terms with T2[J1] growing as the E|T2[J1] pin drags T2[J1] upward) is consistent with both trends. It is not proved.
  - Twice in a row I underestimated the downturn. Linear-in-f_mid extrapolation of k_eff is biased upward here; a constant second difference (quadratic) did better.
- **N147 checks (completes the N147 result):** e49 (`n147_verify.json`, GAP 0.02, CMIN 0.06, serialised; n42.json restored and verified identical) gave checks_ok True; retract_move 4.1e−13; min_gap 0.0200920; dev −0.55601825; eig vs e38 c3 1.1e−8; track_ok and band_ok True.

## N148 (own idea; prospective, sharp): does J3's exponent follow constant curvature? J3 + 0.02 → 0.015, from N147p, with e57 (checkpointing wrapper)
- **Why.**
  - The k_eff series 1.90549 / 1.94438 / 1.96690 / 1.97409 / 1.96494 / 1.93624 has second differences ≈ −0.016 / −0.016 / −0.020.
  - Linear-in-f_mid extrapolation underestimated the downturn twice (N145, N147). Does the curvature stay constant (quadratic), or does the fall slow or steepen?
  - T2[J1]|E5/2 (free-adjacent; margin 0.0236 → 0.0102) is projected to reach the floor near 0.015–0.017, a touch.
  - No J3 run below 0.02 exists.
- **Run:** chain `k2/n148_chain_frozen.sh` (sha 30a6d0806629a9fc05583761cdbf9dae8cc236a26e89f50450372331f6eab5c8).
  - Settings: `N56_GAP=0.015 N36_OBJ=devc N36_DTARGET=-0.740 N36_C0=0.11405808`; start `n8_n36_3+_G02_devcm147p_14.json` (sha c6f84ce7…d91f); suffix `_G015_devcm148`; MAXIT 400; CKPT_RESUME=1; appended log.
  - On a void, restart `…148r`. Mandatory automatic polishing `…p` if 1e−6 ≤ pg ≤ 1e−4.
  - **L(0.015) ≈ −0.7239:** power-law integral per term from the 0.02 point with k_eff 1.888 and k_E 1.38. DTARGET 0.016 below, as N147.
  - c peaks are growing (2.5 / 3.2 / 3.9 / 5.0e−4). The expected residual is ≈ 0.17, giving a peak ≈ 7.6e−4: P(void) ≈ 25%.
- **H148a (structural; as N147):**
  - Free-adjacent |λ|/λ_face < 1e−6, including T2[J1]|E5/2 and E|E5/2.
  - Classes: T1|E, T2[J3]|E or any other gap binding with λ ≥ 0.01; E|T2[J1] releases; J2 group breaks. Any class → H148b/c not scored.
  - **"Squeeze":** if two gaps on opposite sides of a free level both reach the floor and that level acquires λ ≥ 0.01, it is a face change.
- **H148b (primary): k_eff(0.02 → 0.015)** = ln(λ/6.9877143)/ln(0.060292/Δ_N), with Δ_N measured.
  - References: constant second difference in step index **1.88799**; quadratic in f_mid (last 3) **1.88806**, (last 4) 1.89046, (last 5) 1.90105; linear in f_mid (last 2) **1.90757**.
  - Bins: "**steeper than quadratic**" < 1.8781; "**quadratic**" [1.8781, 1.8978); "**slower than quadratic**" [1.8978, 1.93624); "**rebound**" ≥ 1.93624.
  - Band ±max(5e−4, δk_end + 2e−4).
- **H148c (co-primary): E|T2[J1] own-gap k** = ln(λ_E/5.4980702)/ln(0.0201/g_E).
  - Series 1.9406 / 1.8329 / 1.6997 / 1.5461. Quadratic in mid-gap gives 1.372; linear 1.392.
  - Bins: < 1.36 / [1.36, 1.40) / ≥ 1.40; band ±0.005.
- **Score eligibility:** as N147 (certified; or marginal-certified with δk_end < 3e−4 after polishing). Unscored classes as N145/N147.
- **Secondary:** T2[J1]|E5/2 and E|E5/2 margins (touch?); nominal and uniform-buffer k; Σλ; L at c₀; J3 ω margin; e49 at 0.015.
- **My prediction:** H148b **quadratic**, k_eff **1.888 ± 0.008** (P 0.5; steeper 0.2, slower 0.25, rebound 0.05). H148c [1.36, 1.40), k_E ≈ 1.38 ± 0.03. T2[J1]|E5/2 touches (P 0.6). P(score-eligible) ≈ 0.7.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*148*` outputs or checkpoints exist.

## N144 result (`n36_0+_G015_devcm144.json` + mandatory polishing `…144p`, e57 via `ckpt_run.py`): valid, **marginal-certified** (pg 5.50e−6, δk 1.3e−5 < 1e−3); the four-gap face persists. Per-gap λ **44.699981**, **k(0.019 → 0.015) 2.008242: H144c trend nearest** (2.00859, −3.5e−4), not graded (4.5e−4 from the midpoint 2.00779). My prediction (trend, k 2.0084 ± 0.0005) and the reviewer's (k 2.0084 ± 0.0005, trend ≈ 75%) **met**.
- **Runs:**
  - First run: **no void** (max|c − c₀| 7.70e−4 < 1e−3; reviewer risk ≈ 85%). 294 iterations, trust region collapsed, "E57 releases 0". dev −2.16555 → −2.54847848; pg 5.74e−6 (marginal).
  - Automatic polishing `…144p`: 2 iterations, dev change −4.4e−10, pg **5.50e−6**.
  - max|c − c₀| over both segments 7.70e−4.
- **KKT (lab3, GAP 0.015; 2e−4, 1.5e−4 and 1e−4 agree):** 5 active, λ_c 5.34354, σ_min 0.03974, rank 6.
  - Four face gaps at 0.0150000, λ **44.699981** each (equal to 1e−8 relative).
  - G3/2|G3/2 at +1e−4 with λ 5.5e−8 (relative 1.2e−9).
- **H144a (structural check):** holds. E1/2|A2 at **0.0156256** (margin 6.3e−4) is inactive (relative λ 0). G3/2|G3/2 passes too.
- **H144c:** k = ln(44.699981/27.805872)/ln(0.019/0.015) = **2.008242**; Maxwell-corrected 2.008243. References: a + b/f² 2.00699, trend 2.00859, constant 2.01046.
- **Descriptive:**
  - (k − 2)/f_mid = 0.008242/0.017 = **0.485**. Series 0.515 / 0.513 / 0.504 / 0.485 (certified points): a slow downward drift.
  - The E1/2|A2 margin *widened* from 3.4e−4 (u, 0.0175) to 6.3e−4: free-level placement, as the N144 review said.
  - **L at c₀** = −2.5484785 + 5.34354 × 6.35e−5 = **−2.548139** (registered −2.548236).
- **Checks:** e49 (GAP 0.015) running, serialised; appended when done.
- **Reading:** this is the **fifth certified J0 step** where the λf²-linear trend is nearest, here over a 4e−3 extrapolation (0.019 → 0.015) with the laws 1.6e−3 / 1.9e−3 apart. The trend law has now beaten a + b/f² and constant k at every certified J0 step from 0.03 to 0.015. (k − 2)/f is not constant, though: −6% from 0.0262 to 0.017. So the trend law is a good local model with a slow second-order drift, not an exact law.
- **Review of N148 (fresh reviewer, read-only; lab3 on 147p/145p/143/130p/127): go with amendments (1 and 2 required).**
  - **Arithmetic** reproduces: second differences −0.0164 / −0.0153 / −0.0163 / −0.0195; constant second difference 1.88799.
    - The quadratic and linear references are on the **f_eff** (Δ_N/3) abscissa, not nominal f_mid; on nominal f the values are nearly the same.
    - L(0.015) = **−0.7262** by the per-term power law (not −0.7239); DTARGET is still 0.014 below and unreachable.
    - P(void) ≈ 15% (expected r₀ ≈ 0.175; c-peak/r₀ ratio falling).
  - **Chain** correct.
  - **Face:**
    - No E5/2 squeeze is possible: E|E5/2 and T2[J1]|E5/2 involve different E5/2 levels.
    - T2[J1]|E5/2 (0.0990 / 0.0841 / 0.0670 / 0.0487 / 0.0302) projects to ≈ 0.012, i.e. a touch: near-degenerate, a small certification risk.
    - **The real risk is the A1–G3/2–E1/2–T2 run** (G3/2 and E1/2 free; two gaps at the floor; A1|G3/2 0.0221). Its slack above 3×floor projects to ≈ 1e−3 at 0.015; P(face change) ≈ 10%.
  - **Design:** smooth extrapolations span 1.867–1.908 depending on the abscissa: quadratic in ln Δ 1.8727 (3-point) / 1.8667 (4-point); cubic 1.880–1.885; constant third difference 1.8848. My "quadratic" bin label was misleading (the 5-point quadratic lands in "slower").
  - **Reviewer's predictions:** k_eff 1.884 ± 0.010; k_E 1.380 ± 0.025; T2[J1]|E5/2 touch 0.85; face change 0.10; P(score-eligible) ≈ 0.70.
- **Amendments adopted (all four, before launch, 22:21 UTC):**
  1. **H148b re-binned as the nearest of three laws** (fixed numerically, not recomputed at the measured Δ_N):
     - **quadratic in ln Δ 1.8727** / **quadratic in f_eff 1.8880** / **linear in f_eff 1.9076**;
     - edges **1.8804 / 1.8978**; "rebound" ≥ 1.93624;
     - band ±max(5e−4, δk_end + 2e−4).
     - Other references (cubic, constant third difference, 4/5-point quadratics) are reported descriptively.
  2. **Squeeze rule rewritten:** a run of free levels whose bounding gaps all sit within 2e−4 of the floor, with any of them reaching λ ≥ 0.01, is a face change (H148b/c unscored, not invalid). The named candidate is the A1–G3/2–E1/2–T2 run. The E5/2 squeeze is dropped. A T2[J1]|E5/2 touch is reported only.
  3. **Corrections:** L(0.015) = −0.7262; "f_mid" in the references means f_eff.
  4. **H148c bins:** < 1.36 / [1.36, 1.382) "quadratic side" / [1.382, 1.40) "linear side" / ≥ 1.40; band ±0.005.
- **My prediction (in the new bins; the value is unchanged):** H148b **quadratic in f nearest**, k_eff 1.888 ± 0.008 (ln Δ 0.30, f-quadratic 0.50, linear 0.15, rebound 0.05). H148c quadratic side (k_E 1.38 ± 0.03). Launched.
- **N144 checks (completes the N144 result):** e49 (`n144_verify.json`, GAP 0.015, CMIN 0.06, serialised; n42.json restored and verified identical) gave checks_ok True; retract_move 1.3e−11; min_gap 0.0150000; dev −2.54847848; eig vs e38 c3 3.0e−8; track_ok and band_ok True.
  - J0 ω (lab3) −2.77726 / 0.87547 / 1.82624 / 2.24792: no swap.

## N149 (own idea; prospective, sharp): does the drift in (k − 2)/f carry J0's exponent off the trend law toward a + b/f²? J0 + 0.015 → 0.0125, from N144p, with e57 (checkpointing wrapper)
- **Why.**
  - The λf²-linear trend has been nearest at five certified J0 steps (0.03 → 0.015).
  - But (k − 2)/f_mid drifts 0.515 / 0.513 / 0.504 / 0.485, i.e. the local exponent is falling faster than the trend law assumes.
  - At 0.0125 the drift extrapolated linearly gives k ≈ 2.00656, close to the trend/a + b/f² midpoint. The next step either keeps the trend law nearest or hands the lead to a + b/f².
- **Run:** chain `k2/n149_chain_frozen.sh` (sha 4b2cead82015daefbd06da89a72afff1a37f09fdc2796eca2fc81940cde87628).
  - Settings: `N56_GAP=0.0125 N36_OBJ=devc N36_DTARGET=-3.1010 N36_C0=0.11223692`; start `n8_n36_0+_G015_devcm144p_14.json` (sha 1d1c73f4…e259); suffix `_G0125_devcm149`; MAXIT 400; CKPT_RESUME=1; appended log.
  - On a void, restart `…149r`. Mandatory automatic polishing `…p` if 1e−6 ≤ pg ≤ 1e−4.
  - **L(0.0125) at c₀ ≈ −3.08490:** N144's L −2.548139 minus 4·∫λ dg with λ ∝ f^−2.0072. DTARGET = L − 1.285 f = **−3.1010**.
  - N144's first run did not void (7.7e−4) on a 0.004 step; this step is 0.0025.
- **H149a (structural):**
  - Four-gap face persists: G3/2|G3/2 and E1/2|A2 relative λ < 1e−6. Any other gap with λ ≥ 0.01 relative → face change; H149c not scored.
  - Face gaps within 1e−7 of 0.0125, else corrected by (1 + kε/f).
- **H149c (primary, sharp): nearest of three in k(0.015 → 0.0125)**, references frozen from the certified points:
  - **a + b/f²** (0.019 / 0.015) **2.00539** (λ 64.4313);
  - **λf² linear in f** (last three certified: 0.0225 / 0.019 / 0.015) **2.00683** (λ 64.4482). The 5-point fit 2.00713 and the quadratic 2.00665 are reported.
  - **constant k 2.00824** (λ 64.4648).
  - Midpoints **2.00611 / 2.00754**; graded within ±3e−4. Maxwell-corrected k reported.
- **Score eligibility:** certified; or marginal-certified with pg ≤ 1e−5 after polishing and δk = pg/(σ_min·λ·ln(0.015/0.0125)) < 3e−4. Unscored: double void, maxit uncertified, target reached, stuck, polishing skipped.
- **Secondary:** (k − 2)/f_mid; E1/2|A2 margin; G3/2|G3/2; L at c₀; J0 ω order; e49 at 0.0125.
- **My prediction:** trend still nearest, **k 2.0066 ± 0.0005** (drift-extrapolated); trend 0.55, a + b/f² 0.35, constant 0.10. P(score-eligible) ≈ 0.6.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*149*` outputs or checkpoints exist.
- **Review of N149 (fresh reviewer, read-only; lab3 on 144p): go with amendments.**
  - **Arithmetic** reproduces (a −0.14394, b 0.0100899; trend 2.006829; 4-point 2.00694; constant 2.008242; L −3.084902; DTARGET −3.10096, unreachable).
  - **Void risk understated:** N139 voided on a 0.0025 step, and 4 of the last 5 J0 first runs voided: P(void) ≈ 60%. Restarts were always valid.
  - **Chain** correct. The last-three trend matches N140/N144 practice.
  - **Drift series:** all four values come from certified points without Maxwell corrections (0.513 used a geometric f_mid; the arithmetic f_mid gives 0.512).
    - The drift is accelerating (drops 0.003 / 0.008 / 0.019), so the linear extrapolation reads high: linear 2.00644–2.00659, quadratic 2.00633.
    - The linear version was +2.3e−4 high when backtested at N144.
  - **Face:** no visible risk (E1/2|A2 forced active gives λ ≈ 1e−8; next gap 0.0716; no ω crossing).
  - **Reviewer's prediction:** k 2.0064 ± 0.0004; trend 0.77, a + b/f² 0.23; P(score-eligible) ≈ 0.75; ≈ 45% chance of landing within the grading band of 2.00611.
- **Amendments adopted (all five, before launch, 22:35 UTC):**
  1. **Void risk restated:** ≈ 60% (the N139 precedent); the restart rule as registered.
  2. **N140's near-touch rule** applies to E1/2|A2 and G3/2|G3/2: if a margin is ≤ 2e−4, certify with KKT thresholds below that margin and report its λ.
  3. **δk includes the 144p endpoint term:** δk = pg_end/(σ_min·λ·ln(0.015/0.0125)) + 1.7e−5 < 3e−4.
  4. **Unscored outcomes written down:** a double void is unscored. The polishing segment must keep max|c − c₀| ≤ 1e−3 (checked by hand over all segments). pg is recomputed by hand on the polished endpoint.
  5. **Convention:** f_mid is the arithmetic midpoint. The drift series is 0.515 / 0.512 / 0.504 / 0.485.
- **My prediction (unchanged; registered before review):** trend nearest, k 2.0066 ± 0.0005. Launched.

## N148 result (`n36_3+_G015_devcm148.json`, e57 via `ckpt_run.py`): valid, **fully certified** (pg 6.8e−7; no polishing); face intact. J2-group λ **12.009777**, **k_eff(0.02 → 0.015) 1.87988: H148b "quadratic in ln Δ" nearest** (+7.2e−3 from 1.8727; −8.1e−3 from the f-quadratic 1.8880). It sits 5.2e−4 below the 1.8804 edge, just outside the ±5e−4 band, so it is not graded. **H148c: k_E 1.40278, bin "≥ 1.40", graded** (2.8e−3 inside the ±0.005 band of the 1.40 edge).
- **Predictions:**
  - Mine (f-quadratic nearest, k_eff 1.888 ± 0.008; H148c quadratic side, k_E 1.38 ± 0.03) **failed** on both classes, narrowly for H148b (−1.0σ in value; 5.2e−4 past the edge).
  - The reviewer's values (k_eff 1.884 ± 0.010, −0.4σ; k_E 1.380 ± 0.025, +0.9σ) were closer; their bin probabilities were given on the pre-amendment bins.
  - **Three J3 predictions in a row, I have extrapolated the downturn too shallow.**
- **Run:** 82 iterations, trust region collapsed. dev −0.55602 → −0.72794728. max|c − c₀| **7.01e−4** (valid). "E57 releases 15 [1, 12, 13, 14]".
- **KKT (lab3, GAP 0.015):** at 2e−4: 6 active, pg **6.76e−7**, λ_c −8.09712, σ_min 0.02249. At 1.5e−4, G3/2|E1/2 (λ 1.6e−9) drops from the active set with the same pg 6.76e−7.
  - J2 group **12.009777** each (equal to 1e−9). Gaps 0.0151 / 0.0151 / 0.0150007, so Δ_N = **0.0452007**.
  - E|T2[J1] **8.212254** (gap 0.0151).
- **H148a (structural):** holds.
  - G3/2|E1/2 (0.0151767) and E1/2|T2 (0.0151263) touch with relative λ ≤ 4e−9.
  - **T2[J1]|E5/2 is clear at 0.016305** (margin 1.3e−3; projected touch not reached).
  - **The A1–G3/2–E1/2–T2 run:** A1|G3/2 0.0219, slack above 3×floor 7.2e−3, *not* closing (the review projected ≈ 1e−3). No squeeze, no face change.
  - E|E5/2 0.0385, T2[J3]|E 0.0664, T1|E 0.0822: clear.
- **Abscissae:** k_eff 1.87988; nominal 1.88252; uniform-buffer 1.89343. The uniform-buffer value would fall in "quadratic in f", so the class depends on the abscissa at this level.
- **Descriptive:**
  - **k_eff series** … 1.9741 / 1.9649 / 1.9362 / **1.8799**: second differences −0.0153 / −0.0163 / −0.0195 / **−0.0277**. The curvature is itself steepening.
  - **E|T2[J1] own-gap k** 1.9406 / 1.8329 / 1.6997 / 1.5461 / **1.4028**: drops 0.108 / 0.133 / 0.154 / 0.143. The first non-increasing drop.
  - Σλ 44.2416. **L at c₀** = −0.7279473 + 8.09712 × 6.10e−5 = **−0.727453** (power-law expectation −0.7262).
- **Checks:** e49 (GAP 0.015) running, serialised; appended when done.
- **Reading:**
  - J3's face exponent falls with steepening curvature: 1.97 at 0.0325 → 1.88 at 0.0175 (f_eff mid), with no sign of leveling.
  - The ln Δ-quadratic (constant curvature in log-scale) is closest. A model with curvature growing in f would fit better, but that is post hoc.

- **N148 checks (completes the N148 result):** e49 (`n148_verify.json`, GAP 0.015, serialised, n42.json backed up and restored byte-identical) checks_ok True; retract_move 0.0; min_gap 0.0150007; dev_closed −0.72794728; eig_vs_e38_c3 3.8e−8; track_ok and band_ok True. The N148 certificate stands.

## N150 (own idea; prospective, can fail): does J3's face exponent keep curving down at a growing rate? J3 + 0.015 → 0.0125, from N148 (certified), with e57 (checkpointing wrapper)
- **Why.**
  - k_eff series (certified/marginal-certified, f_eff mid 0.0326 / 0.0276 / 0.0226 / 0.0176): 1.97409 / 1.96494 / 1.93624 / 1.87988. The second differences are steepening (−0.0153 / −0.0163 / −0.0195 / −0.0277).
  - Three J3 predictions in a row underestimated the downturn. This half step asks whether the ln Δ-quadratic (nearest at N148) still holds, or whether the fall is steeper than any constant-curvature law.
  - No J3 run below 0.015 exists.
- **Run:** chain `k2/n150_chain_frozen.sh` (sha 9f16e4ccba2a35c746a5a0ec5eb061ed7d6e17b038a3258ea175476d4f4e9333). It differs from the N148 chain only in labels, GAP, DTARGET, start and suffix.
  - Settings: `N56_GAP=0.0125 N36_OBJ=devc N36_DTARGET=-0.872 N36_C0=0.11405808`; start `n8_n36_3+_G015_devcm148_14.json` (sha 4003712c…136b); suffix `_G0125_devcm150`; MAXIT 400; CKPT_RESUME=1; appended log.
  - On a void, restart `…150r`. Mandatory automatic polishing `…p` if 1e−6 ≤ pg ≤ 1e−4.
  - **L(0.0125) ≈ −0.8566** (per-term power law from 0.015, k_J2 1.81, k_E 1.29). The same method gave −0.72612 at 0.015 against −0.727453 measured, so the expectation is ≈ −0.8579. DTARGET −0.872 is 0.014–0.015 below and unreachable, as before.
  - P(void) ≈ 20% (half step; c peak 7.0e−4 at N148).
  - Note: the N128 ladder has an unrelated rung `…128t150` (J1, G035); there is no name collision with `_G0125_devcm150`.
- **H150a (structural; as N148, amendment 2 squeeze rule):** free-adjacent |λ|/λ_face < 1e−6. Classes: T1|E, T2[J3]|E or any other gap binding with λ ≥ 0.01; E|T2[J1] releases; J2 group breaks; a free-level run squeeze (A1–G3/2–E1/2–T2 named). Any class → H150b/c unscored. A T2[J1]|E5/2 touch (projected margin ≈ 0.016305 − 0.0069 → touch near 0.0125) is reported only.
- **H150b (primary): k_eff(0.015 → 0.0125)** = ln(λ/12.009777)/ln(0.0452007/Δ_N), with Δ_N measured.
  - References (fixed numerically, computed at assumed Δ_N 0.0378, f_eff mid 0.013833):
    - **quadratic in ln Δ (last 3) 1.8086**; **quadratic in f_eff (last 3) 1.8196**; **linear in f_eff (last 2) 1.8377**.
    - Descriptive: cubic in f_eff (4) 1.8148; cubic in ln Δ (4) 1.8166; quadratic in f_eff (4) 1.8238.
  - Bins: "**steeper than all**" < 1.8031; "**ln Δ-quadratic**" [1.8031, 1.8141); "**f-quadratic**" [1.8141, 1.8287); "**linear or slower**" [1.8287, 1.87988); "**rebound**" ≥ 1.87988. (The lowest edge is the ln Δ-quadratic minus half the lnΔ–f-quadratic spacing.)
  - Band ±max(5e−4, δk_end + 2e−4). Note ln(Δ ratio) ≈ 0.18 (vs 0.29 for full steps), so δk is ≈ 1.6× larger per unit pg.
- **H150c (co-primary): E|T2[J1] own-gap k** = ln(λ_E/8.212254)/ln(0.0151/g_E).
  - Series 1.9406 / 1.8329 / 1.6997 / 1.5461 / 1.4028 (mid gaps 0.0376 … 0.0176). At mid 0.01385: linear 1.2953; quadratic 1.3021; cubic 1.3206.
  - Bins: < 1.29 "accelerating"; [1.29, 1.31) "polynomial"; [1.31, 1.36) "decelerating"; ≥ 1.36 "leveling"; band ±0.005.
- **Score eligibility:** as N148 (certified; or marginal-certified with δk_end < 3e−4 after polishing). Unscored classes as N145/N147/N148.
- **Secondary:** T2[J1]|E5/2 and E|E5/2 margins; A1-run slack; nominal and uniform-buffer k; Σλ; L at c₀; J3 ω margin; e49 at 0.0125.
- **My prediction (correcting for my shallow bias):** H150b **ln Δ-quadratic**, k_eff **1.806 ± 0.010** (steeper 0.30, ln Δ 0.35, f-quadratic 0.20, linear-or-slower 0.13, rebound 0.02). H150c "polynomial" [1.29, 1.31), k_E 1.30 ± 0.03. P(score-eligible) ≈ 0.7.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm150*` outputs or checkpoints exist.
- **Review of N150 (fresh reviewer, read-only; lab3 on 143/145p/147p/148): go with amendments (none strictly required; A1 and A2 strongly recommended).**
  - Chain, shas and absence of `*devcm150*` outputs and checkpoints verified. Arithmetic reproduces: references 1.80856 / 1.81963 / 1.83771; edges check.
  - **Convention:** the ln Δ-quadratic uses the mean of the ln Δ endpoints as the abscissa (as N148). Using ln of the arithmetic midpoint gives 1.8048.
  - **Sensitivity per +1e−4 in Δ_N:** ln Δ-quadratic +4.6e−4, f-quadratic +3.0e−4, linear +1.9e−4. Expected Δ_N is in [0.03770, 0.03780].
  - **Backtests:** at N147 and N148 the outcome fell between the two quadratics (weight 0.70 / 0.48 from the ln Δ-quadratic). Their midpoint is the 1.8141 edge itself, so the primary is near a coin flip.
  - **Margins:** T2[J1]|E5/2 0.0163 → linear 0.0094, so touch ≈ 90%. A1-run slack flat (no squeeze risk). T2[J3]|E safe. T1[J0]|A1 0.183 / 0.146 / 0.112 / 0.077, falling about 0.035 per step: watch it. The J3 ω top margin equals Δ_N (structural).
  - **Void risk** ≈ 5% (c-peak/r₀ falling). L(0.0125) −0.8561 per-term (≈ −0.8574 bias-corrected).
  - **Main failure mode:** "E5/2 free" has never been tested at contact; a relative λ in [1e−6, 0.01) is undefined (≈ 5%).
  - **Reviewer's predictions:** k_eff 1.813 ± 0.007. H150b bins: steeper 0.10 / ln Δ 0.45 / f-quadratic 0.38 / linear 0.06 / rebound 0.01. k_E 1.302 ± 0.012 (accelerating 0.16, polynomial 0.58, decelerating 0.26). Touch 0.90; binds 0.05. P(score-eligible) 0.75; P(void) 0.05.
- **Amendments adopted (all five, before launch, 23:13 UTC):**
  1. **References at the measured Δ_N:** the three references and the H150b edges are recomputed at the measured Δ_N with the frozen formulas: k_eff series from the five (λ, Δ_N) pairs above; ln Δ abscissa = mean of the endpoint ln Δ; f_eff mid = arithmetic mean of Δ/3; fits on the last 3 / last 3 / last 2 points. The lowest edge = ln Δ-quadratic − ½(f-quadratic − ln Δ-quadratic); the middle edges are the midpoints; rebound stays at 1.87988.
  2. **T2[J1]|E5/2 contact rule:** relative λ < 1e−6 → touch, reported only; 1e−6 ≤ relative λ and λ < 0.01 → "E5/2 not free", reported and still scored; λ ≥ 0.01 → face class, unscored. "2e−4 and 1.5e−4 agree" means pg and the face λ agree. Free-adjacent active-set membership may differ, as at N148.
  3. **As N149 amendments 3–4:** δk includes the N148 endpoint term (1.4e−5). The max|c − c₀| ≤ 1e−3 check is done by hand over all segments, since `chk` sees only the current one. pg is recomputed by hand on the polished endpoint.
  4. **Corrections:** P(void) ≈ 5–10%; L(0.0125) ≈ −0.8561 (−0.8574 bias-corrected).
  5. **Descriptive:** report w = (k − lnq)/(fq − lnq) against 0.70 / 0.48. T1[J0]|A1 is added to the secondary list.
- **My prediction stands (value and bins unchanged):** ln Δ-quadratic, k_eff 1.806 ± 0.010; H150c polynomial. Launched.

## N146 result (`n36_2+_G016_devcm146.json` + mandatory polishing `…146p`, e57 via `ckpt_run.py`): valid, **fully certified** after polishing (pg 5.4e−7). **H146a: bound** (λ_J0 **0.0289122**). **H146b: "accelerating"** (2.1e−3 below the 0.031 edge, outside the ±1e−3 band; not graded).
- **Predictions:**
  - My modal call ("released", P 0.55) **failed**. My conditional ("if bound, λ_J0 ≈ 0.02, accelerating", P 0.35) has the right class and bin, but the value is 0.009 low.
  - The reviewer's modal call ("released", 0.50) **failed**. Their conditional (bound, λ_J0 0.028 ± 0.008, accelerating) **met**.
- **Runs:**
  - First run: maxit (400 iterations, 28 releases). dev −0.25659615, pg 1.05e−5 (marginal band).
  - Automatic polishing `…146p`: trust region collapsed. dev change −2.1e−7; pg **5.36e−7**.
  - max|c − c₀| over both segments **2.04e−5** (valid).
- **KKT (lab3, GAP 0.016):** at 2e−4 and 1.5e−4 (they agree): 8 active, pg **5.36e−7**, λ_c −2.71663, σ_min 0.00932, rank 9. At 1e−4 the fit fails (pg 0.068): descriptive, as N138.
  - **J0 group** T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2: **0.0289122** each (equal to 1e−6 relative). Gaps 0.0161 / 0.0161 / 0.0160826 / 0.0161: all four within floor + 2e−4.
  - **J2 group** T1[J2]|E1/2, E1/2|A2, A2|T2[J3]: **1.7682065** each (equal to 6e−9).
  - T1|E **0.1877562**. Σλ 5.60802.
- **H146a:** δλ = pg/σ_min = 5.8e−5, so λ_J0 − δλ = 0.02886 ≥ 0.01: **bound**. Amendment 1 does not arise.
  - First-run descriptive: S − 4g closed from ≈ 6.4e−3 at the start to 3.8e−4; the polishing completed the closure.
- **H146b:** 0.02891 < 0.031: "accelerating". Not graded (|Δ| 2.1e−3 > 1e−3).
- **Secondary:**
  - J2-group k(0.0175 → 0.016), nominal: ln(1.7682065/1.4853871)/ln(0.0175/0.016) = **1.945** (2.168 at the previous step): a sharp fall.
  - J0-group local k **−8.27** (−3.35 at the previous step).
  - T1|E 0.18776 (0.17685 at 0.0175).
  - **L at c₀** = −0.2565964 + (−2.71663)(c₀ − c = −1.85e−5) = **−0.256546** (registered −0.2568; review −0.2564 to −0.2568).
  - ω_J −2.2278 / 0.2169 / 1.4541 / 1.5024.
- **Descriptive (post hoc):**
  - λ_J0 series 0.1459 / 0.1297 / 0.0949 / 0.0607 / **0.0289** (0.03 → 0.016).
  - Smooth fits through the newest points now reach zero at **0.01463** (linear, last 2), **0.01489** (quadratic, last 3) and **0.01494** (cubic, last 4). Before N146 the fits gave 0.0130–0.0150.
  - So a *continuous* vanishing of λ_J0 just below 0.015 is now nearly consistent with the uncertified releases at 0.015 (N136/N142). A first-order jump is not required, but the 0.015 runs' large span excess (3.4e−3 / 6.5e−3) is not explained.
  - The bound face persists through 0.016 from the N138 start.
- **Checks:** e49 (GAP 0.016) running, serialised; appended when done.
- **Reading:**
  - The release of J2's J0 group lies in (0.015, 0.016) on this path, or exactly at the near-continuous zero ≈ 0.0149, if the 0.015 runs are slow to converge.
  - Its multiplier falls with accelerating rate. The J2-group exponent dropped by 0.22 in one step as the J0 group weakens.
  - Both reviewers and I over-weighted the uncertified 0.015 evidence as indicating an onset well above 0.015.

## N151 (own idea; prospective, can fail): does J2's J0 group follow its smooth decline to 0.0155, or release early? J2 + 0.016 → 0.0155, from N146p (certified, λ_J0 0.0289), with e57 (checkpointing wrapper)
- **Why.**
  - λ_J0 0.1459 / 0.1297 / 0.0949 / 0.0607 / 0.0289 (0.03 → 0.016), falling at an accelerating rate.
  - Smooth fits project **λ_J0(0.0155)**: linear (last 2) 0.0183; quadratic (last 3) 0.0165; cubic (last 4) 0.0160; quadratic in 1/g (last 3) 0.0156. The zero crossing is projected at 0.0146–0.0149.
  - The uncertified 0.015 runs released with a large span excess.
  - A continuous (second-order) vanishing predicts λ_J0 ≈ 0.016 at 0.0155, still bound. A first-order release, or a release ahead of the smooth zero, predicts "released" or a much smaller λ.
  - Not a reproduction: no run at 0.0155 exists.
- **Run:** chain `k2/n151_chain_frozen.sh` (sha bc0024683c55657e38021cf234049cf76075c5cbba3c1ab232062d7d6785bf4a). It is N146's chain with labels, GAP, DTARGET, start and suffix changed.
  - Settings: `N56_GAP=0.0155 N36_OBJ=devc N36_DTARGET=-0.2701 N36_C0=0.11381180334056562`; start `n8_n36_2+_G016_devcm146p_14.json` (sha 6abbc7a9…c774); suffix `_G0155_devcm151`; MAXIT 400; CKPT_RESUME=1; appended log.
  - On a void, restart `…151r`. Mandatory polishing `…p` if 1e−6 ≤ pg ≤ 1e−4.
  - **L(0.0155) ≈ −0.25940:** −0.256546 minus Σλ ≈ 5.6–5.8 × 0.0005. DTARGET is 0.0107 below, as N146. A void is very unlikely (small step).
- **H151a (primary; N146's amended classes, by label):**
  - **bound:** all four J0-group gaps within floor + 2e−4, and λ_J0 − pg/σ_min ≥ 0.01, at a certified (pg < 1e−6) or marginal-certified (pg ≤ 1e−5) endpoint.
  - **weak:** 1e−4 ≤ λ_J0 < 0.01 at a fully certified endpoint.
  - **released:** S − 4g > 8e−4 at each of the last 50 accepted iterates of a valid run; over the last 100 accepted iterates S − 4g opening (end ≥ value 100 earlier) and dev_corr decreasing. Floor-remaining J0 gaps must have |λ| < 1e−4 at lab3 2e−4 and 1.5e−4, otherwise "partial / other".
  - **at threshold / indeterminate:** otherwise.
- **H151b (only if bound, sharp): λ_J0(0.0155)**:
  - < 0.0130 → "**faster than smooth**" (release ahead of the smooth zero);
  - [0.0130, 0.0174) → "**smooth**" (quadratic / cubic / 1/g);
  - ≥ 0.0174 → "**slower (linear)**";
  - band ±1e−3.
- **H151c (descriptive, sharp): J2-group k(0.016 → 0.0155)**, nominal, against 1.945 (previous step) and 2.168 (the one before).
- **Secondary:** J2-group λ; T1|E; Σλ; dev_corr (penalty identity); S − 4g history; release count; e49 at 0.0155 (if certified).
- **My prediction:** **bound** (P 0.55), λ_J0 0.016 ± 0.004 ("smooth" 0.65 given bound); released 0.25; weak 0.10; other 0.10. Reasoning: the certified 0.016 point brought the smooth zero right down to ≈ 0.0149, so at 0.0155 the face should still hold.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm151*` outputs or checkpoints exist.
- **N146 checks (completes the N146 result):** e49 (`n146_verify.json`, GAP 0.016, CMIN 0.06, serialised; n42.json restored and verified identical) checks_ok True; retract_move 9.9e−14; min_gap 0.0160826; dev −0.25659635; eig vs e38 c3 6.9e−9; track_ok and band_ok True. The N146 certificate stands.
- **Review of N151 (fresh reviewer, read-only): go with amendments (1 required).**
  - Chain, shas and absence of outputs verified. Projections reproduce (0.01833 / 0.01646 / 0.01598 / 0.01561). Omitted fits: linear in 1/g 0.01696; 4-point quadratic in g 0.0192 ("slower" bin).
  - The pin buffer does not matter: all points sit at floor + ≈1e−4.
  - The reviewer's dλ/dg power-law cross-check projects ≈ 0.0155, with a zero near 0.0150.
  - **Slow closure:** N146's S − 4g fell 6.4e−3 → 2.43e−3 in 20 iterates, then about 9e−6 per iterate; it first dropped below 8e−4 at iterate 204 and plateaued at 3.83e−4. N151 starts at ≈ 2.38e−3, so it needs ≈ 225 iterates; maxit is a risk if convergence slows near release.
  - "dev_corr decreasing" does no work in practice; the opening condition is the guard.
  - δλ at the marginal limit is ≈ 1.1e−3, larger than the ±1e−3 band.
  - **Path dependence:** the projected bound-branch L(0.015) ≈ −0.26245 ± 5e−5 is nearly equal to N142's released dev_corr −0.262455 (still falling), so the two branches may coexist (first-order) near 0.015.
  - **Reviewer's predictions:** bound 0.60 / released 0.15 / weak 0.07 / indeterminate 0.18. If bound, λ_J0 0.0158 ± 0.0025 (faster 0.12, smooth 0.76, slower 0.12).
- **Amendments adopted (1–4, and 5 by statement; before launch, 23:27 UTC):**
  1. **(required)** H151b is graded if within max(1e−3, pg/σ_min) of an edge.
  2. The scored endpoint is the polished `…151p` whenever it runs (otherwise the first run, or `…151r` after a void). Both pg values are reported.
  3. maxit with S − 4g still closing, or pg > 1e−4, counts as "indeterminate". Any continuation is a separate run, unscored unless newly registered.
  4. **Stated limit:** "bound" or "released" speaks only for the N146p start. Secondary: the bound-branch L(0.015) projection against N142's dev_corr −0.262455.
  5. "dev_corr decreasing" is kept but noted as non-binding. **The 0.0130 edge is kept deliberately:** "faster than smooth" means a decline clearly beyond every smooth fit (2.6e−3 below the lowest), not a 1σ deviation.
- **My prediction (unchanged):** bound 0.55, λ_J0 0.016 ± 0.004 (smooth 0.65 given bound); released 0.25; weak 0.10; other 0.10. Launched.

## Interruption note 4 (2026-12-18, 23:43 UTC; not a result)
- A container restart killed all four jobs. Each was resumed at 23:45 from its checkpoint (`ckpt_run.py`, CKPT_RESUME=1), with no change to settings:
  - N149 at accepted iterate 134;
  - N151 at 48;
  - N150 polishing `…150p` at 0 (N150's first run had finished: valid, max|c − c₀| 4.81e−4, pg 1.03e−6), via a polishing-only resume script;
  - the N128 ladder rung t200 at 73.
- The void check (max|c − c₀| ≤ 1e−3) for the resumed runs is done by hand over the pre-restart log lines plus the resumed segment, as for earlier resumes.

## N150 result (`n36_3+_G0125_devcm150.json` + polishing; e57 via `ckpt_run.py`): valid but **not score-eligible** (the polished endpoint's pg 1.039e−5 is above the 1e−5 marginal limit) → **H150b and H150c unscored.** Descriptively, k_eff **1.8332**, in the "linear or slower" bin, 4.5e−3 above its edge (1.8287). Both my 1.806 ± 0.010 and the reviewer's 1.813 ± 0.007 would have failed.
- **Runs:**
  - **First run:** trust region collapsed. dev −0.7279 → −0.85602350; max|c − c₀| **4.81e−4** (no void); pg **1.03e−6** (just inside the marginal band).
  - **Polishing**, interrupted by the 23:43 container restart: the resumed polishing (`…150p`) accepted no step. Its stored point (retracted from the it-0 checkpoint) has pg 1.04e−5.
  - I first logged that as a resume-path error and re-ran the polishing cleanly without resume (`…150p2`). It accepted a step (dev −2.5e−7 lower, −0.85602375; max|c − c₀| 9.2e−5) and also has pg **1.039e−5**.
  - So the pg rise is not a resume artefact. It is real sensitivity: a 1e−9-scale move of the point changes pg tenfold. The "implementation error" note in the log is withdrawn.
  - Per amendment 3 the polished endpoint is scored, so the run is not score-eligible.
- **KKT (lab3, GAP 0.0125; 2e−4 and 1.5e−4 agree on pg and face λ) at `…150p2`:** 6 active (5 at 1.5e−4), λ_c −9.18828, σ_min 0.02071, rank 7.
  - J2 group **16.668742** each (equal to 5e−9). Gaps 0.0125995 / 0.0126 / 0.0126, so Δ_N **0.0377995**.
  - E|T2[J1] **10.384226**.
  - The first-run endpoint has λ 16.668752 and E 10.384031, so k_eff differs by 4e−6.
- **H150a (structural):** holds.
  - G3/2|E1/2 and E1/2|T2 touch with relative λ ≤ 4e−9.
  - **T2[J1]|E5/2 stays clear at 0.016014** (projected touch near 0.0094; not reached). The A2 contact rule does not arise.
  - A1-run slack 7.5e−3 (flat). T1[J0]|A1 **0.0623** (falling ≈ 0.015 per half step). T2[J3]|E 0.0584, E|E5/2 0.0487, T1|E 0.0809: clear.
- **Descriptive values** (not scored):
  - k_eff = ln(16.668742/12.009777)/ln(0.0452007/0.0377995) = **1.83324**. δk at pg 1.04e−5 = 1.7e−4, small compared with the 4.5e−3 distance to the bin edge.
  - References at the measured Δ_N (amendment 1): ln Δ-quadratic 1.80856, f-quadratic 1.81963, linear 1.83771. Edges 1.8030 / 1.8141 / 1.8287. Interpolation weight w = 2.23 (vs 0.70 / 0.48).
  - Nominal k 1.7980; uniform-buffer k ≈ 1.833.
  - **k_E** = ln(10.384226/8.212254)/ln(0.0151/0.0126) = **1.2965** (would be the "polynomial" bin; reviewer 1.302 ± 0.012).
  - Σλ 60.3905. **L at c₀** = −0.8560237 + 9.18828 × 9.17e−5 = **−0.855181** (power-law expectation −0.8561; the c offset is larger than at N148).
- **Reading (descriptive):**
  - dk_eff/df_eff by step: 1.83 / 5.74 / 11.25 / **12.44**. The steepening of J3's exponent fall has *stopped*: below f_eff ≈ 0.016 the fall is close to linear in f, not accelerating.
  - Every constant- or growing-curvature extrapolation (including mine, corrected for my earlier shallow bias) overshot downward.
  - This is a single uncertified step, so a test at 0.01 is needed.
- **Checks:** e49 is not run (not score-eligible).

## N152 (own idea; prospective, can fail): has J3's exponent fall stopped accelerating? J3 + 0.0125 → 0.01, from N150p2, with e57 (checkpointing wrapper)
- **Why.**
  - k_eff 1.97409 / 1.96494 / 1.93624 / 1.87988 / 1.83324 (N150, descriptive). dk_eff/df_eff per step: 1.83 / 5.74 / 11.25 / **12.44**.
  - The steepening stopped at N150 (uncertified, but δk ≪ bin distances). Is that real, giving a steady roughly linear fall, or the start of leveling? Or was N150 a fluctuation, with acceleration resuming?
  - No J3 run below 0.0125 exists.
- **Run:** chain `k2/n152_chain_frozen.sh` (sha 21d0f7771f5b85a3771b60c111c21d6937dc80aa135a6b032396d6aa593ca7b2). It is N150's chain with labels, GAP, DTARGET, start and suffix changed.
  - Settings: `N56_GAP=0.01 N36_OBJ=devc N36_DTARGET=-1.052 N36_C0=0.11405808`; start `n8_n36_3+_G0125_devcm150p2_14.json` (sha f6824095…16dc; the lowest-dev N150 endpoint); suffix `_G01_devcm152`; MAXIT 400; CKPT_RESUME=1; appended log.
  - On a void, restart `…152r`. Mandatory polishing `…p` if 1e−6 ≤ pg ≤ 1e−4.
  - **L(0.01) ≈ −1.0373** (per-term power law from L(0.0125) −0.855181, k_J2 1.80, k_E 1.22). DTARGET is 0.015 below.
  - P(void) ≈ 15% (full step in GAP; c peak 4.8e−4 at the half step and 7.0e−4 at N148's full step).
- **H152a (structural):** as N150 (amendment 2 contact rule for T2[J1]|E5/2; squeeze rule; any other gap binding with λ ≥ 0.01, E|T2[J1] release or J2-group break → H152b/c unscored).
  - Watch T1[J0]|A1, at 0.0623 and falling ≈ 0.03 per 0.005: projected ≈ 0.032 at 0.01, still clear. If it reaches the floor, it extends the A1 run.
- **H152b (primary): k_eff(0.0125 → 0.01)** = ln(λ/16.668742)/ln(0.0377995/Δ_N), with Δ_N measured.
  - References, recomputed at the measured Δ_N with these frozen formulas (k_eff series of the six (λ, Δ_N) pairs including N150p2; f_eff mid = mean of Δ/3):
    - **constant ("leveling")** = 1.83324;
    - **linear in f_eff (last 2)** ≈ 1.8024 at Δ_N 0.0303;
    - **quadratic in f_eff (last 3)** ≈ 1.8002 (descriptive; nearly equal to linear).
  - Edges, from constant C and linear Lf: upper = (C + Lf)/2 ≈ 1.8178; lower = Lf − (C − Lf)/2 ≈ 1.7870.
  - Bins: "**renewed acceleration**" < lower; "**steady fall**" [lower, upper); "**leveling**" [upper, 1.84324); "**rebound**" ≥ 1.84324.
  - Band ±max(5e−4, δk_end + 2e−4).
- **H152c (co-primary): E|T2[J1] own-gap k** = ln(λ_E/10.384226)/ln(0.0126/g_E).
  - Series … 1.5461 / 1.4028 / 1.2965. At mid 0.01135: linear and quadratic both ≈ 1.226.
  - Bins: < 1.20 "accelerating"; [1.20, 1.25) "steady"; ≥ 1.25 "decelerating"; band ±0.005.
- **Score eligibility (new, motivated by N150's pg sensitivity, registered prospectively):**
  - The scored endpoint is the polished one if polishing runs.
  - Eligible if it is certified, or marginal-certified (pg ≤ 1e−5, δk_end < 3e−4).
  - **Or**, if the polished endpoint fails only by 1e−5 < pg ≤ 1e−4 while the first-run endpoint has pg ≤ 1e−5: scored if the two endpoints' k_eff agree within 1e−4, with δk computed at the larger pg and required < 3e−4.
- **Secondary:** T2[J1]|E5/2, E|E5/2, T1[J0]|A1, A1-run slack; nominal and uniform-buffer k; Σλ; L at c₀; e49 at 0.01 if eligible.
- **My prediction:** H152b **steady fall**, k_eff **1.806 ± 0.012** (renewed acceleration 0.15, steady 0.50, leveling 0.30, rebound 0.05). H152c steady (k_E 1.23 ± 0.03). P(score-eligible) ≈ 0.6.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm152*` outputs or checkpoints exist.
- **Review of N152 (fresh reviewer, read-only; lab3 on 147p/148/150p2): go with amendments (1 and 2 required).**
  - Chain, shas and absence of outputs verified. Arithmetic reproduces: C 1.83324, linear 1.80235, quadratic 1.80024; edges 1.81779 / 1.78690. Each +1e−4 in Δ_N moves linear +2.1e−4. All 4- and 5-point fits give 1.793–1.812 ("steady"). H152c ≈ 1.226. L(0.01) −1.0369 to −1.0382.
  - **N150's pg rise is real** (it is stable under lab3's dev step and gap-Jacobian step): the polisher lowered dev while worsening stationarity. Using N150 as a reference point is acceptable (≈ 1% of the bin widths).
  - **Abscissa dependence:** at N148, A2|T2[J3] sat ≈ 1e−4 below the other gaps. On the uniform-buffer abscissa dk/df is 0.7 / 7.5 / 7.9 / **21.9**; on the nominal one … 8.4 / **22.5**. So "steepening stopped" holds only on the measured-Δ_N abscissa (the better-justified and smoother one). dk_eff/dΔ_N ≈ 270.
  - **Margins:** T2[J1]|E5/2 nearly flat (0.0302 / 0.0163 / 0.0160), touch ≈ 5%. T1[J0]|A1 → ≈ 0.047 at 0.01 (my 0.032 applied a per-0.005 drop to a 0.0025 step). No squeeze. **P(void) 5–10%:** 0.0125 → 0.01 is the same 0.0025 step as N150, not a full step.
  - **Reviewer's predictions:** k_eff 1.805 ± 0.010 (renewed 0.10 / steady 0.72 / leveling 0.16 / rebound 0.02); k_E 1.228 ± 0.012 (steady 0.92); touch 0.05; P(score-eligible) 0.80; P(void) 0.07.
- **Amendments adopted (all five, before launch, 00:09 UTC):**
  1. **(required) Eligibility pinned down:**
     - The scored endpoint is the `…152p` output file whenever polishing runs, even if it accepts no step.
     - δk includes the N150p2 start-point term (≈ 1.4e−4), so in practice the alternate path accepts end pg up to only ≈ 1.6e−5.
     - H152c under the alternate path additionally requires the two endpoints' k_E to agree within 5e−4; otherwise H152c is unscored.
  2. **(required, disclosure) Abscissa:**
     - "Stopped accelerating" (and the N150 reading) holds on the measured-Δ_N abscissa only; on the uniform-buffer and nominal abscissae dk/df rose to ≈ 22 at N150.
     - The result will report uniform-buffer and nominal k and the individual J2 gaps. If |Δ_N − 0.0303| > 5e−5, it is flagged abscissa-sensitive.
     - Scoring stays on measured Δ_N.
  3. **Corrections:** T1[J0]|A1 projection ≈ 0.047; P(void) ≈ 5–10% (same 0.0025 step as N150).
  4. **Rebound edge kept at C + 0.01, deliberately:** with the fall stopped, k ≈ C is "leveling", and "rebound" means a clear rise, not noise around C.
  5. **Descriptive:** report dk/df and its ratio to 12.44, and the two-step k(0.015 → 0.01) from the certified N148.
- **Correction to the N150 reading (from amendment 2):** "the steepening stopped" is abscissa-dependent (measured Δ_N only). The FINDINGS entry is corrected accordingly.
- **My prediction (unchanged):** steady fall, k_eff 1.806 ± 0.012; H152c steady. Launched.
- **N149 operational note (2026-12-19 00:40 UTC; per interruption note 4's hand void check):**
  - N149's first run had max|c − c₀| **2.08e−3** in its pre-restart segment (135 accepted iterates). That is a void under the registered rule; the resumed segment is at 6.3e−5.
  - The frozen chain's `chk` sees only the resumed segment, so it would have skipped the registered restart.
  - I replaced the chain's parent process with `k2/n149_followup.sh` (sha cdbb0428…b5e0). It waits for the resumed first run to end, then runs exactly the chain's remaining registered steps: scored restart `…149r` from the voided endpoint, lab3, and mandatory polishing.
  - The N128 rung t200 was checked the same way: 6.8e−5 / 3.6e−5 across segments, valid. N151's two segments are at ≤ 1.9e−5.

## N151 result (`n36_2+_G0155_devcm151.json`, e57 via `ckpt_run.py`, resumed once after the 23:43 restart): valid, **not converged → H151a "indeterminate" (amendment 3), H151b unscored.**
- **Runs:**
  - First run: 48 accepted iterates before the restart, then 400 after resume, ending at **maxit**. dev −0.25944809. max|c − c₀| ≤ 1.9e−5 over both segments (valid).
  - pg **2.49e−4**, above 1e−4, so no polishing ran (the chain's registered rule).
- **KKT (lab3, GAP 0.0155; 2e−4 and 1.5e−4 agree):** 7 active, λ_c −2.76140, σ_min 0.01003. **δλ = pg/σ_min ≈ 0.025, so no multiplier is resolved to better than ±0.025.**
  - J2 group 1.87863 / 1.87863 / 1.87864. T1|E 0.18973.
  - J0 group: T1[J0]|A1 2.0e−5, A1|G3/2 1.7e−5, G3/2|E1/2 5.3e−6. E1/2|T2 is not in the active set; it sits at 0.0158341, 3.3e−4 above the floor and outside floor + 2e−4.
- **Span history (resumed segment, hist T_omega):** S − 4g 1.80e−3 → 1.55e−3 (100) → 1.20e−3 (200) → 8.16e−4 (300) → 7.20e−4 (350) → **6.41e−4** (400). It is still **closing** (8.2e−4 a hundred iterates earlier) at ≈ 1.6e−6 per iterate, so "released" is excluded by the opening guard.
- **Classification:** maxit with S − 4g still closing and pg > 1e−4 → **indeterminate** (amendment 3). Neither my prediction (bound 0.55, λ_J0 0.016) nor the reviewer's (bound 0.60, 0.0158) can be scored.
- **Descriptive:**
  - At 0.016 the closure to the bound baseline (≈ 3.8e−4) took ≈ 225 iterates from an excess of 2.4e−3. Here, from ≈ 2.4e−3, it is still 2.6e−4 above that baseline after 448 iterates. The closure slowed by ≳ 2× over a 5e−4 step, as expected near a vanishing multiplier.
  - The unconverged J0 multipliers are ≈ 0 (≤ 2e−5), but δλ ≈ 0.025, so this is no evidence on λ_J0.
  - dev −0.25944809 against L(0.0155) ≈ −0.25940 (registered); L at c₀ = −0.25944809 + 2.7614 × (−1.84e−5) ≈ −0.259499.
- **Reading:** at 0.0155 the J0 group sits at the edge of release: the face is nearly but not fully closed, with near-zero, unresolved multipliers. Whether a converged endpoint is bound (λ_J0 ≈ 0.016 by smooth extrapolation), weak, or released needs a continuation, registered separately (amendment 3).

## N153 (own idea; prospective, can fail): continued to convergence, is J2's J0 group at 0.0155 bound, weak or released? J2 + 0.0155, continuation from the N151 endpoint, with e57 (checkpointing wrapper)
- **Why.** N151 was indeterminate: maxit with S − 4g still closing (6.4e−4, against the ≈ 3.8e−4 bound baseline), pg 2.5e−4, and J0 multipliers ≈ 0 but unresolved (δλ ≈ 0.025). Amendment 3 requires a continuation to be registered separately. Here it is, with predictions made before it runs.
- **Run:** chain `k2/n153_chain_frozen.sh` (sha cba709aa9b8830cd3efd2976cc2e4b2808cc4a208c4ed48f474d6bd0bbd01a3b). It is the N151 chain with labels, start and suffix changed. Settings are identical: `N56_GAP=0.0155 N36_OBJ=devc N36_DTARGET=-0.2701 N36_C0=0.11381180334056562`. Start `n8_n36_2+_G0155_devcm151_14.json` (sha ba5a59f4…8098); suffix `_G0155_devcm153`; MAXIT 400; mandatory polishing if 1e−6 ≤ pg ≤ 1e−4.
- **H153a (primary):** N151's classes, unchanged, including N146's amendments and N151's amendments 1–3. The scored endpoint is the polished one if it runs.
  - bound: all four J0-group gaps within floor + 2e−4 and λ_J0 − pg/σ_min ≥ 0.01, certified or marginal (pg ≤ 1e−5).
  - weak: 1e−4 ≤ λ_J0 < 0.01, fully certified.
  - released: S − 4g > 8e−4 over the last 50 accepted iterates, and opening over the last 100.
  - indeterminate: otherwise, including maxit while still closing, or pg > 1e−4.
  - **Additional class "at threshold":** fully certified with λ_J0 < 1e−4 and all four gaps on the floor (a continuous release exactly at 0.0155).
- **H153b (only if bound):** N151's bins for λ_J0: < 0.0130 faster than smooth / [0.0130, 0.0174) smooth / ≥ 0.0174 slower. Graded within max(1e−3, pg/σ_min).
- **Secondary:** the S − 4g trajectory (continuing N151's); J2-group k(0.016 → 0.0155); dev_corr vs N142's released −0.262455 projected; T1|E; e49 at 0.0155 if certified.
- **Stated limit:** as N146/N151, the result speaks for this path (N138 → N146p → N151) only.
- **My prediction:** bound **0.40** (λ_J0 0.012 ± 0.005, so the "faster than smooth" bin is likely: the slow closure suggests λ well below the smooth 0.016); weak 0.15; at threshold 0.05; released 0.15; indeterminate 0.25 (maxit again).
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm153*` outputs or checkpoints exist.
- **Review of N153 (fresh reviewer, read-only; lab3 on the N151 endpoint reproduces): go with amendments (1 and 2 required).**
  - Chain and shas verified; no outputs.
  - The start file carries only p. The pin set and release logic are rebuilt every step, so nothing is lost. What resets: trust radius (1.25e−4 → 1e−3), the ω tracking reference, the path and release counters, U0perp and preflight. N151 already took the same reset at its resume.
  - In effect this is one ≈ 848-iterate run.
  - **My "slow closure means small λ_J0" reasoning is wrong:** the slowdown is the trust radius (sticky at 1.25e−4 for 94 of N151's last 100 iterates). Closure per unit path is ≈ 85% of N146's, and the ddev/dS proxy is not falling toward 0.
  - The J0 multipliers ≈ 0 are structural: with E1/2|T2 off the floor, the others must carry ≈ 0. pg stays > 1e−4 until E1/2|T2 is pinned.
  - **"At threshold" is ill-defined,** and there is a hole: certified with a J0 gap above floor + 2e−4 and S − 4g ≤ 8e−4.
  - **Projection:** ≈ 145 iterates to the pin, ≈ 250 left to converge. P(pg > 1e−4 at end) ≈ 20%, P(polishing fails) ≈ 20%.
  - **Reviewer's predictions:** bound 0.58 / weak 0.04 / at threshold 0.01 / released 0.03 / indeterminate 0.34. If bound, λ_J0 0.019 ± 0.006 (faster 0.15, smooth 0.50, slower 0.35).
- **Amendments adopted (all six, before launch, 01:19 UTC):**
  1. **(required) One basis for the classes:**
     - λ_J0 = the minimum of the four J0-group multipliers.
     - "On the floor" = within floor + 2e−4 and active at lab3 2e−4 and 1.5e−4.
     - Weak and at-threshold both require all four on the floor.
     - At threshold: |λ_J0| < max(1e−4, pg/σ_min).
     - Weak: λ_J0 − pg/σ_min ≥ 1e−4 and λ_J0 < 0.01.
  2. **(required)** A certified or marginal endpoint with any J0-group gap above floor + 2e−4, the remaining floor gaps at |λ| < 1e−4, and S − 4g ≤ 8e−4 is a new scored class, **"released (continuous)"**.
  3. **Reasoning corrected:** the slowdown is the trust radius, not geometry. **My prediction is revised before launch:** bound 0.50, with λ_J0 0.016 ± 0.006 (the smooth projection); weak 0.08; at threshold 0.02; released (either kind) 0.10; indeterminate 0.30. (The superseded 0.40 / 0.012 stays on record above.)
  4. **Disclosed:** the reset state as listed; the trust-radius history will be reported.
  5. If the container restarts again, the void check is done by hand across segments (interruption note 4).
  6. **Stated:** this is effectively one ≈ 848-iterate run on this path.
- Launched.

## N152 result (`n36_3+_G01_devcm152.json` + polishing `…152p`, e57 via `ckpt_run.py`): valid, **not score-eligible** → **H152b and H152c unscored.** The polished pg is 2.28e−5 and the first-run pg 2.69e−5, both above 1e−5, so neither the main nor the alternate eligibility path applies. **The result is also abscissa-sensitive** (Δ_N 0.030198, 1.0e−4 off 0.0303).
- **Runs:**
  - First run: trust region collapsed. dev −0.85602 → −1.04052039; max|c − c₀| **6.80e−4** (no void); pg 2.69e−5.
  - Polishing `…152p`: 40 accepted, trust region collapsed. dev −1.04056730; max|c − c₀| 7.7e−5; pg **2.28e−5**.
- **KKT (lab3, GAP 0.01, at `…152p`; 2e−4 and 1.5e−4 agree):** 4 active, λ_c −10.70978, σ_min 0.01976, rank 5.
  - J2 group **24.920116** each. Individual gaps: A2|T2[J3] **0.0100000** / E1/2|A2 0.010098 / T1[J2]|E1/2 0.0101, giving Δ_N **0.030198**.
  - E|T2[J1] **13.692849**.
- **H152a (structural):** holds. G3/2|E1/2 and E1/2|T2 have **left the floor** (0.01192 / 0.01133, inactive; they touched at 0.015 and 0.0125).
  - T2[J1]|E5/2 0.01318, clear (slack 3.2e−3).
  - A1|G3/2 0.0176; T1[J0]|A1 **0.0456** (reviewer projected 0.047); T2[J3]|E 0.0498; E|E5/2 0.0591; T1|E 0.0790. No class.
- **Descriptive values** (not scored):
  - k_eff = ln(24.920116/16.668742)/ln(0.0377995/0.030198) = **1.79111**. First-run endpoint 1.79117; the two agree to 6e−5.
  - At the measured Δ_N: C 1.83324, linear 1.80214. Edges 1.78658 / 1.81769. k_eff falls in "**steady fall**", 4.5e−3 above the "renewed acceleration" edge, with δk ≈ 3.5e−4.
  - Abscissae: nominal **1.8022**, uniform-buffer **1.8183**. The uniform-buffer value would be "leveling"; the measured-Δ_N value is "steady".
  - dk/df **16.85**, ratio to 12.44: 1.35. Two-step k(0.015 → 0.01) from the certified N148: **1.8098**.
  - **k_E** = ln(13.692849/10.384226)/ln(0.0126/0.0101) = **1.2506**: on the "steady"/"decelerating" edge (within ±0.005, so graded).
  - Σλ 88.453. **L at c₀** = −1.0405673 + 10.70978 × 7.65e−5 = **−1.039748** (power law −1.0373).
- **Predictions (for the record):** my k_eff 1.806 ± 0.012 (−1.2σ) and the reviewer's 1.805 ± 0.010 (−1.4σ). Both of us named the "steady" bin, which the measured-Δ_N value occupies. Unscored.
- **Reading:**
  - On measured Δ_N, dk/df went 11.25 → 12.44 → 16.85 over the last three steps. The N150 "stop" looks like a pause in a still-steepening fall, not a change of regime. The other abscissae show the same with dk/df ≈ 22.
  - The two-step k from certified N148 (1.810) avoids N150 entirely and is consistent with a steady-to-steepening fall.
  - pg certification gets harder below 0.015 on this face (N150 and N152 are both above 1e−5 after polishing). The J3 sequence is therefore ending its certifiable range.
- **Checks:** e49 not run (not eligible).

## N154 (own idea; prospective, can fail): hysteresis at J2 0.0155: does the released branch from 0.015 survive a step back up, or re-close onto the bound face? J2 + 0.015 → 0.0155, from the released N142 endpoint, with e57 (checkpointing wrapper)
- **Why.**
  - With the certified 0.016 point, smooth fits put λ_J0 = 0 at 0.0146–0.0149: a continuous (second-order) release just below 0.015.
  - The N151 review noted that the bound-branch L(0.015) ≈ −0.26245 nearly equals N142's released dev_corr (−0.262455, still falling), so the two branches may coexist (first order) near 0.015.
  - **A second-order release predicts no released branch at 0.0155.** Started from the released N142 configuration (E1/2|T2 +5.8e−3, S − 4g 6.5e−3), e57 should re-close onto the bound face. **A first-order release (hysteresis) predicts the released branch persists** at 0.0155.
  - This complements N153, which reaches 0.0155 from the bound side.
- **Run:** chain `k2/n154_chain_frozen.sh` (sha printed below). It is N151's chain with labels, start and suffix changed; GAP 0.0155, DTARGET −0.2701, C0 0.11381180334056562, MAXIT 400, void restart, polishing if 1e−6 ≤ pg ≤ 1e−4. Start `n8_n36_2+_G015_devcm142_14.json` (sha printed below); suffix `_G0155_devcm154`.
- **H154a (primary):** N153's amended classes (λ_J0 = min of the four; "on the floor" = within floor + 2e−4 and active at lab3 2e−4 and 1.5e−4).
  - bound (λ_J0 − pg/σ_min ≥ 0.01, certified or marginal);
  - weak;
  - at threshold;
  - **released**: S − 4g > 8e−4 over the last 50 accepted iterates and *not closing* over the last 100 (end ≥ value 100 earlier − 1e−5). The opening requirement is relaxed to "not closing", since the run starts released.
  - released (continuous): certified or marginal, a J0 gap above floor + 2e−4, the rest |λ| < 1e−4, S − 4g ≤ 8e−4;
  - **re-closing**: S − 4g decreasing over the last 100 and below its start value, but not yet bound. This is descriptive evidence against hysteresis, not scored as bound.
  - indeterminate: otherwise.
- **H154b (secondary, sharp, only if both N153 and N154 are bound):** the endpoints coincide: |Δλ_J0| ≤ max(1e−3, δλ₁ + δλ₂) and |Δdev_corr| ≤ 1e−6.
- **Secondary:** S − 4g trajectory; dev_corr (penalty identity) vs N153; J2-group λ; release count; trust-radius history.
- **Stated limit:** a released or re-closing outcome speaks for this one path, and an indeterminate outcome (pin cycling, as N136/N142) is likely. 400 iterates may not settle a degenerate span.
- **My prediction:** re-closes to **bound** 0.30; re-closing but not converged 0.25; released (hysteresis) 0.20; indeterminate 0.20; other 0.05. Basis: the smooth λ_J0 trend favors a continuous release below 0.015, so at 0.0155 the bound face should be the only minimum.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm154*` outputs or checkpoints exist.
- **N154 shas:** chain ca3d2e64fad32da6cf21080ae0d983fd2f9495cbdad769723292ad9c972d71d2; start 466474d38e9b78a36996bc3ec18b669edfe2c36e3c9dcb5f55ad38a7ee812b59.
- **Review of N154 (fresh reviewer, read-only; a scratch dry run of the frozen retract at GAP 0.0155): NO-GO.**
  - The N142 start has six gaps below 0.0155. retract's penalty max(0, GAP − g) moves p by 6.3e−3 in one LM iteration, while preflight (a) needs ≤ 1e−10. So the run voids at once, as N135 did: "climbing back up the floor is impossible with the frozen code".
  - Also noted:
    - The dichotomy is asymmetric: a spinodal in (0.015, 0.0155) makes re-closing non-diagnostic.
    - N142 is a descent-path point, not a branch point.
    - The "released" and "re-closing" classes overlap and are fragile under pin cycling.
- **N154 is WITHDRAWN (not launched, 01:26 UTC).** My predictions stay on record. The frozen chain file stays in the tree, unused.
- **My error, recorded:** I did not check start-point feasibility against the higher floor, although N135 had established the same failure.

## N155 (own idea; prospective, can fail; the feasible alternative from the N154 review): from a bound start one small step away, does J2's J0 group at 0.015 release (first order) or stay weakly bound (continuous)? J2 + 0.016 → 0.015, from N146p (certified, λ_J0 0.0289), with e57 (checkpointing wrapper)
- **Why.**
  - Smooth fits through the certified bound points project **λ_J0(0.015)** = linear 0.0077, quadratic 0.0031, cubic 0.0017, quadratic in 1/g 0.0006: weakly bound, a continuous release at ≈ 0.0146–0.0149.
  - The two earlier 0.015 runs (N136 from 0.025, N142 from 0.0175) started far away and released with large span excesses, uncertified.
  - A **continuous** release predicts that a start from 0.016 (excess ≈ 2.4e−3 at the new floor) closes to a weak or at-threshold bound face at 0.015.
  - A **first-order** release (the released branch lower in dev) predicts that this start also releases, with dev_corr below the bound-branch projection (≈ −0.26245) and near N142's −0.262455.
  - This start differs from N136/N142 (closest bound start). It is a different path, not a reproduction.
- **Run:** chain `k2/n155_chain_frozen.sh` (sha e465b70f7dc365d4895f123592cda1df9436def7046d65e5b51a27c2f322a788). It is N151's chain with labels, GAP 0.015, DTARGET −0.2732 (0.0107 below L ≈ −0.26245, as N146/N151) and suffix changed. Start `n8_n36_2+_G016_devcm146p_14.json` (sha 6abbc7a9…c774, as N151); suffix `_G015_devcm155`; MAXIT 400; void restart; polishing if 1e−6 ≤ pg ≤ 1e−4.
  - The start is feasible (all gaps ≥ 0.0160826 > 0.015), so it is not the N154 failure.
- **H155a (primary):** N153's amended classes (λ_J0 = min of four; "on the floor" = within floor + 2e−4 and active at 2e−4 and 1.5e−4):
  - bound (λ_J0 − pg/σ_min ≥ 0.01; certified or marginal);
  - weak (λ_J0 − pg/σ_min ≥ 1e−4, λ_J0 < 0.01, fully certified);
  - at threshold (|λ_J0| < max(1e−4, pg/σ_min), all four on the floor, certified);
  - released (S − 4g > 8e−4 over the last 50 accepted iterates and opening over the last 100: end ≥ value 100 earlier);
  - released (continuous) (certified or marginal, a J0 gap above floor + 2e−4, the rest |λ| < 1e−4, S − 4g ≤ 8e−4);
  - indeterminate (otherwise, including maxit while closing or pg > 1e−4).
- **H155b (descriptive, sharp):** dev_corr (penalty identity) against (i) the bound-branch projection −0.26245 ± 5e−5 and (ii) N142's released −0.262455 (an upper bound; still falling). A converged released endpoint with dev_corr < −0.2625 would show the released branch lower: first order.
- **Secondary:** the S − 4g trajectory (from ≈ 2.4e−3 at the new floor); J2-group k(0.016 → 0.015); trust-radius history; release count; e49 at 0.015 if certified.
- **Stated limit:** speaks for this path only. A weak or at-threshold outcome is evidence for a continuous release near 0.015 on this path; it does not exclude a lower released branch elsewhere.
- **My prediction:** weak 0.25 (λ_J0 ≈ 0.003); at threshold 0.10; bound 0.05; released 0.25; released (continuous) 0.05; indeterminate 0.30 (slow closure near a vanishing multiplier, as N151).
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm155*` outputs or checkpoints exist.
- **Review of N155 (fresh reviewer, read-only; retract check at GAP 0.015 moves p 9.9e−14, so preflight passes): go with amendments (1–3 required).**
  - Chain and shas verified; start feasible.
  - λ_J0 projections reproduce. Omitted fits: linear in 1/g 0.0042, 4-point quadratic 0.0079, quartic 0.0011. **A power law a(g − g*)^β fits the last three exactly with g* = 0.01545, β = 0.56:** a continuous release *above* 0.015, so released at 0.015.
  - L(0.015) −0.26242 to −0.26248.
  - **Start excess is 4.38e−3** at the new floor, not ≈ 2.4e−3 (that was N151's).
  - H155b as written cannot discriminate: N142's −0.262455 is 5e−6 from the projection.
  - **The inference does not follow:** first order with a metastable bound face predicts bound or weak from the closest start; continuous release above 0.015 predicts release. Bound or weak only shows the bound face is a local minimum at 0.015.
  - N136 passed near N146p's configuration (excess 2.19e−3 at iterate ≈ 100) and reopened.
  - "Weak" needs pg ≲ 1e−6. The biggest risk is maxit while closing (120–580 slow iterates projected).
  - **Reviewer's predictions:** indeterminate 0.45 / released 0.25 / weak 0.12 / at threshold 0.05 / released (continuous) 0.05 / bound 0.03 / other 0.05. If bound or weak, λ_J0 0.003 ± 0.003.
- **Amendments adopted (1–5; 6 answered; before launch, 01:30 UTC):**
  1. **Correction:** start excess **4.38e−3** (≈ 1.8× N151's closure). The maxit/indeterminate risk is raised accordingly.
  2. **Inference restated:**
     - Bound, weak or at threshold shows the bound face is a local minimum at 0.015 on this path.
     - Released shows it is not reached, or not a minimum, from this start.
     - Neither alone decides the order. The β ≈ 0.56 fit (g* ≈ 0.01545) is named as the continuous alternative that predicts release.
  3. **H155b sharpened** (for a certified bound, weak or at-threshold endpoint): compare dev_corr directly with N142's −0.2624550, a feasible point at 0.015 and so an upper bound on the released branch. λ_c is reported both ways.
     - N155 higher by > 2e−6 → a lower released point exists: **metastable bound face (first order)**.
     - Lower by > 2e−6 → no evidence of coexistence.
     - Otherwise → indeterminate.
  4. On a release, report max S − 4g and its trend. A large excess (≳ 3e−3) with a bound N153 is the first-order signature; a small excess points to continuous.
  5. **New class "bound face not a minimum":** all four certified on the floor with λ_J0 < −max(1e−4, δλ). N151's floor-gap check is restored: at a released endpoint, gaps still on the floor need |λ| < 1e−4, else "partial / other".
  6. Launched now: the fourth core is idle, so this is 4 jobs on 4 cores. N155's reading will be combined with N153's.
- **My prediction (revised before launch for the corrected excess; the original stays above):** weak 0.18; at threshold 0.07; bound 0.03; released 0.25; released (continuous) 0.05; bound face not a minimum 0.02; indeterminate 0.40.

## N149 result (scored endpoint `n36_0+_G0125_devcm149rp.json`: the registered restart after a first-run void, then mandatory polishing; e57 via `ckpt_run.py`): valid, **marginal-certified** (pg 1.016e−6, δk 1.9e−5 < 3e−4); the four-gap face persists. Per-gap λ **64.442412**, **k(0.015 → 0.0125) 2.006339: H149c graded** (2.3e−4 above the trend / a + b/f² midpoint 2.00611, inside ±3e−4). The nearest law is the trend (−4.9e−4); a + b/f² is +9.5e−4 away and constant −1.90e−3.
- **Predictions:**
  - Mine (trend nearest, k 2.0066 ± 0.0005): the value is **met** (−0.5σ). The class is graded, so "trend nearest" is not scored as a hit.
  - The reviewer's (k 2.0064 ± 0.0004; trend 0.77; ≈ 45% chance of landing in the grading band): value met (−0.15σ); the in-band outcome is what they flagged.
- **Runs:**
  - **First run:** 135 accepted iterates before the 23:43 restart, then 288 after resume. max|c − c₀| **2.08e−3** in the pre-restart segment, so a **void**, caught by hand (operational note). dev −3.08520956.
  - **Registered restart `…149r`:** trust region collapsed. max|c − c₀| 6.34e−5 (valid; r₀/40 = 4.0e−4). dev −3.08520957, pg 1.023e−6.
  - **Polishing `…149rp`:** 16 accepted. dev −3.08520957 (change −5e−10); max|c − c₀| 6.34e−5; pg **1.016e−6**.
- **KKT (lab3, GAP 0.0125, at `…149rp`):**
  - At 2e−4: 6 active, λ_c +6.42080, σ_min 0.03991, rank 7.
  - At 1.5e−4 and 1e−4: 5 active (E1/2|A2 drops), same pg 1.017e−6.
  - Four face gaps at 0.0125000, λ 64.442412 each (equal to 7e−9 relative).
- **H149a (structural, with amendment 2's near-touch rule):** holds.
  - G3/2|G3/2 at +1.08e−6 with λ 4.4e−8 (relative 7e−10).
  - E1/2|A2 at +1.77e−4 (margin ≤ 2e−4, so thresholds below it were used): λ −3.6e−8 at 2e−4 and inactive at 1.5e−4/1e−4.
  - Next gap 0.0585. Face persists.
- **H149c:** k = ln(64.442412/44.699981)/ln(0.015/0.0125) = **2.006339**.
  - **Maxwell-corrected** (λ_c +6.42, c₀ − c = 6.34e−5): λ 64.434275, k **2.005647**. That would be a + b/f²-nearest (+2.6e−4) and is reported only (the registered primary is uncorrected).
  - The correction is larger than at earlier J0 steps (positive λ_c and a 6.3e−5 c offset).
- **Descriptive:**
  - (k − 2)/f_mid = 0.006339/0.01375 = **0.461**. Series 0.515 / 0.512 / 0.504 / 0.485 / **0.461**: the drift continues and accelerates (drops 0.003 / 0.008 / 0.019 / 0.024).
  - The trend law's lead is now marginal: the outcome sits at the trend / a + b/f² midpoint.
  - **L at c₀** = −3.0852096 + 6.42080 × 6.34e−5 = **−3.084803** (registered −3.08490).
- **Checks:** e49 (GAP 0.0125) running, serialised; appended when done.
- **Reading:** this is the sixth certified J0 step. The λf²-linear trend law, nearest at every step from 0.03 to 0.015, now ties with a + b/f² within the grading band. The (k − 2)/f drift predicted the crossover, and both predictions were met in value. J0's exponent approaches 2 from above faster than the trend law.

## N156 (own idea; prospective, sharp, can fail): does the accelerating (k − 2)/f drift predict J0's exponent at 0.01? J0 + 0.0125 → 0.01, from N149rp, with e57 (checkpointing wrapper)
- **Why.**
  - (k − 2)/f_mid 0.515 / 0.512 / 0.504 / 0.485 / 0.461 (certified J0 steps 0.03 → 0.0125). The drops grow: 0.003 / 0.008 / 0.019 / 0.024.
  - At N149 the outcome landed at the trend / a + b/f² midpoint, as the drift extrapolation predicted.
  - **The drift law itself** (extrapolating (k − 2)/f to f_mid 0.01125) predicts **k(0.0125 → 0.01) ≈ 2.00485–2.00498**. That sits between the a + b/f² law (2.00423) and the trend law (2.00542).
  - This test scores the drift law's value against the two named laws, instead of another nearest-of-three that the N149 outcome makes likely to be graded.
- **Run:** chain `k2/n156_chain_frozen.sh` (sha 229266799b4b4812e5c179b488de9e750b37125af064f6ed42be78af51272371). It is N149's chain with labels, GAP, DTARGET, start and suffix changed.
  - Settings: `N56_GAP=0.01 N36_OBJ=devc N36_DTARGET=-3.9037 N36_C0=0.11223692`; start `n8_n36_0+_G0125_devcm149rp_14.json` (sha ca17727b…a6ac); suffix `_G01_devcm156`; MAXIT 400; CKPT_RESUME=1; appended log.
  - On a void, the registered restart `…156r`. Mandatory polishing if 1e−6 ≤ pg ≤ 1e−4.
  - **L(0.01) at c₀ ≈ −3.89085** (−3.084803 minus 4·∫λ dg, k 2.0055). DTARGET = L − 1.285 f = **−3.9037**, unreachable as usual.
  - P(void) ≈ 60% (the J0 record).
- **H156a (structural):** as N149, including the near-touch rule for G3/2|G3/2 and E1/2|A2. A face change → unscored.
- **H156b (primary, sharp): k(0.0125 → 0.01)** = ln(λ/64.442412)/ln(1.25) (uncorrected; Maxwell-corrected reported). References, frozen from certified points (no Maxwell):
  - a + b/f² (0.015 / 0.0125) **2.00423** (λ 100.7864);
  - trend λf² linear in f (0.019 / 0.015 / 0.0125) **2.00542** (λ 100.8130);
  - constant 2.00634;
  - **drift law** (linear extrapolation of (k − 2)/f) **2.00498**; quadratic 2.00493.
- **Bins:** "**a + b/f² side**" < 2.00455; "**drift law**" [2.00455, 2.00525); "**trend side**" [2.00525, 2.00588); "**constant or above**" ≥ 2.00588. Graded within ±max(1.5e−4, δk + 5e−5) of an edge.
- **Score eligibility:** as N149 (certified; or marginal pg ≤ 1e−5 after polishing with δk = pg/(σ_min·λ·ln 1.25) + start term < 3e−4). The start term is 1.9e−5 (N149rp). Void restart, polishing and the all-segment hand void check as N149. If the container restarts, follow interruption note 4.
- **Secondary:** (k − 2)/f_mid; Maxwell-corrected k; the E1/2|A2 and G3/2|G3/2 margins; L at c₀; e49 at 0.01.
- **My prediction:** **drift law**, k **2.0049 ± 0.0004** (a + b/f² side 0.25, drift 0.50, trend 0.20, constant 0.05). P(score-eligible) ≈ 0.65.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm156*` outputs or checkpoints exist.
- **N149 checks (completes the N149 result):** e49 (`n149_verify.json`, GAP 0.0125, CMIN 0.06, serialised; n42.json restored and verified identical) checks_ok True; retract_move 9.2e−14; min_gap 0.0125000; dev −3.08520957; eig vs e38 c3 1.8e−8; track_ok and band_ok True. The N149 certificate stands.
- **Review of N156 (fresh reviewer, read-only; lab3 on 149rp at 0.01 and 0.0125): go with amendments (1 and 2 required).**
  - Chain clean (sha 22926679…2371); start feasible (all gaps ≥ 0.0125).
  - References reproduce: a + b/f² 2.004233; trend 2.005415 (2-point 2.005174, 4-point 2.005593); constant 2.006339; drift linear 2.004981, quadratic 2.004930, cubic 2.004935. L(0.01) −3.890846.
  - The first drift point is (0.0275, 0.5151), not (0.0262, 0.515) (that was N132's Maxwell-corrected half step); no registered number changes.
  - **N149 record errors:**
    - The Maxwell-corrected k must be both-ended (N140 convention). Endpoint c offsets are 6.34–6.42e−5 at every J0 endpoint, so the corrected k is **2.006341**, not 2.005647. The one-ended −7e−4 shift was an artefact.
    - The G3/2|G3/2 margin is 1.08e−5, not 1.08e−6.
  - Bins are resolvable; keeping the primary uncorrected is fine. The registered edges lean toward the drift bin (midpoints 2.004607 / 2.005198).
  - **Distinctness:** the drift law is in effect λf² quadratic in f through the same three points: (k − 2)/f = p + qf, generalizing trend (q = 0) and a + b/f² (p = 0). It is a pre-declared curvature extrapolation, not an independent mechanism.
  - **Backtests:** linear drift read high by 1.0–1.5e−4 at three steps; quadratic drift −3e−5 / +1e−5; trend misses grew (−1.9 / −3.4 / −4.9e−4).
  - E1/2|A2 binding risk ≈ 10%.
  - **Reviewer's predictions:** k 2.00490 ± 0.00020 (a + b/f² 0.05, drift 0.88, trend 0.07); P(graded) ≈ 0.3; P(score-eligible) ≈ 0.6.
- **Amendments adopted (all five, before launch, 01:41 UTC):**
  1. **(required) N149 corrected:** both-ended Maxwell-corrected k = **2.006341**. The N149 sentences "would be a + b/f²-nearest" and "the correction is larger than at earlier J0 steps" are **withdrawn**. For N156 the corrected k is both-ended; if corrected and uncorrected k fall in different bins, the result counts as graded.
  2. **(required) N149 corrected:** G3/2|G3/2 margin **1.08e−5**.
  3. **Edges moved to the midpoints** between references: "a + b/f² side" < **2.00461**; "drift law" [2.00461, 2.00520); "trend side" [2.00520, 2.00588); "constant or above" ≥ 2.00588. Graded band as registered.
  4. **Start term 1.8e−6.** A relative λ in [1e−6, 0.01) on any non-face gap makes the outcome unscored.
  5. **Framing:** the hypothesis is "λf² quadratic in f (linear drift in (k − 2)/f)". Backtests as above; quadratic-drift value 2.00493. The first drift point is fixed to (0.0275, 0.5151).
- **My prediction (unchanged):** drift law, k 2.0049 ± 0.0004. Launched.

## N153 result (`n36_2+_G0155_devcm153.json`, e57 via `ckpt_run.py`; the continuation of N151): valid, **fully certified** (pg 5.8e−7; no polishing). **H153a: bound**, λ_J0 **0.0150556**. **H153b: "smooth"** (2.1e−3 above the 0.0130 edge; not graded).
- **Predictions:**
  - My revised prediction (bound 0.50, λ_J0 0.016 ± 0.006) **met** (−0.2σ). The superseded original (0.40, λ 0.012, "faster than smooth") would have failed on the bin.
  - The reviewer's (bound 0.58, λ_J0 0.019 ± 0.006; smooth 0.50) **met** (−0.7σ).
  - N151's registered predictions (bound, 0.016 / 0.0158) are consistent with the path they described, but stay unscored (N151 amendment 3).
- **Run:** 309 accepted iterates, trust region collapsed. dev −0.25944809 → −0.25946220; max|c − c₀| 1.84e−5 (valid).
  - S − 4g 6.36e−4 → 3.99e−4 (mid-run) → **3.98e−4** (plateau, the bound baseline).
  - Together with N151 that is ≈ 757 accepted iterates on this path (amendment 6).
- **KKT (lab3, GAP 0.0155; 2e−4 and 1.5e−4 agree):** 8 active, pg **5.83e−7**, λ_c −2.76580, σ_min 0.00917, rank 9. At 1e−4 the fit fails (pg 0.035): descriptive, as N138/N146.
  - **J0 group** T1[J0]|A1, A1|G3/2, G3/2|E1/2, E1/2|T2: **0.0150556** each (equal to 2e−6 relative). Gaps 0.0156 / 0.0156 / 0.015598 / 0.0156: all within floor + 2e−4.
  - J2 group **1.8730374** each. T1|E 0.19196. Σλ 5.87130.
- **H153a:** δλ = pg/σ_min = 6.4e−5, so λ_J0 − δλ = 0.01499 ≥ 0.01: **bound**.
- **Secondary:**
  - J2-group k(0.016 → 0.0155) **1.814** (1.945 / 2.168 before).
  - J0-group local k **−20.6**.
  - **dev_corr** = −0.2594622 − (−2.76580)(1.84e−5) = **−0.2594113**.
- **Descriptive (post hoc):**
  - λ_J0 series 0.1459 / 0.1297 / 0.0949 / 0.0607 / 0.0289 / **0.01506** (0.03 → 0.0155).
  - Fits through the newest points cross zero at **0.01496** (linear, last 2), **0.01501** (quadratic, last 3) and **0.01502** (cubic, last 4).
  - A power law a(g − g*)^β through the last three gives **g* = 0.01516, β = 0.72**. (The N155 review's version through 0.0175 / 0.016 / … gave 0.01545 / 0.56; the new point pulls g* down.)
  - The bound face therefore vanishes continuously at g* ≈ 0.0150–0.0152 on this path. A smooth zero is consistent with the uncertified releases at 0.015.
- **Checks:** e49 (GAP 0.0155) running, serialised; appended when done.
- **Reading:**
  - Approached through bound certified points 0.0175 → 0.016 → 0.0155, J2's J0-group multiplier falls smoothly and steeply toward zero. A continuous (second-order-like) vanishing at g* ≈ 0.0150–0.0152 is the simplest description.
  - N155 (0.015 from the 0.016 point) is now sitting essentially at g*. It reads as follows:
    - a weak or at-threshold endpoint fits the continuous picture;
    - a release with a small excess fits a g* just above 0.015;
    - a large-excess release with dev_corr below the bound-branch value would indicate coexistence (first order).

## N157 (own idea; prospective, sharp, can fail): just above the projected zero, is J2's J0 group weakly bound at the smooth-curve value? J2 + 0.0155 → 0.01525, from N153 (certified, λ_J0 0.01506), with e57 (checkpointing wrapper)
- **Why.**
  - After N153, smooth fits through the certified bound points cross zero at 0.0150–0.0152; the power law gives g* 0.01516, β 0.72.
  - At 0.01525 they project **λ_J0** = linear 0.0081, quadratic 0.0075, cubic 0.0074, power law **0.0058**.
  - A continuous vanishing predicts a weakly bound face there, with λ_J0 ≈ 0.006–0.008. An earlier (first-order) release would give "released" from this close start.
  - This complements N155 (0.015) and, unlike it, sits above every projected zero.
- **Run:** chain `k2/n157_chain_frozen.sh` (sha 72fe0414bf229883425923a0b7118ceb79de1e6cd8025f6dc4d1d0c2f82134cd). It is N151's chain with labels, GAP 0.01525, DTARGET −0.2716 (L ≈ −0.26089 − 0.0107), start and suffix changed. Start `n8_n36_2+_G0155_devcm153_14.json` (sha 18cd7307…74a7; feasible: all gaps ≥ 0.015598). Suffix `_G01525_devcm157`; MAXIT 400; void restart; polishing if 1e−6 ≤ pg ≤ 1e−4.
  - The start excess at the new floor is S − 4g ≈ 3.98e−4 + 4 × 2.5e−4 = **1.40e−3**.
- **H157a (primary):** N155's classes, as amended (λ_J0 = min of four; "on the floor"; bound; weak; at threshold; released; released (continuous); bound face not a minimum; indeterminate).
  - **One registered change:** "weak" is also scored at a marginal endpoint (pg ≤ 1e−5) when δλ = pg/σ_min < 5e−4 and λ_J0 − δλ ≥ 1e−4. A weak λ is otherwise unresolvable short of full certification.
- **H157b (if bound or weak; sharp): λ_J0(0.01525):**
  - < 0.0045 → "**faster than power law**";
  - [0.0045, 0.0067) → "**power-law (g* ≈ 0.0152)**";
  - [0.0067, 0.0095) → "**polynomial (zero ≈ 0.0150)**";
  - ≥ 0.0095 → "**slower**".
  - Graded within ±max(5e−4, δλ) of an edge.
- **Secondary:** S − 4g trajectory; J2-group k(0.0155 → 0.01525); dev_corr; the updated zero-crossing estimate from all certified points; e49 if certified.
- **Stated limit:** speaks for this path (N138 → N146p → N151 → N153) only.
- **My prediction:** weak (or bound) **0.55**, λ_J0 **0.007 ± 0.002** (power-law 0.40, polynomial 0.45, faster 0.10, slower 0.05). Released 0.15; at threshold 0.05; indeterminate 0.25.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm157*` outputs or checkpoints exist.
- **N153 checks (completes the N153 result):** e49 (`n153_verify.json`, GAP 0.0155, CMIN 0.06, serialised; n42.json restored and verified identical) checks_ok True; retract_move 2.1e−15; min_gap 0.0155980; dev −0.25946220; eig vs e38 c3 1.3e−8; track_ok and band_ok True. The N153 certificate stands.

## Interruption note 5 (2026-12-19, ≈ 02:21 UTC; not a result)
- A second container restart killed N155, N156 and the N128 rung t200. All three were resumed from their checkpoints at ≈ 02:22, unchanged: N155 at accepted iterate 238, N156 at 79, N128 t200 at 33.
- **Hand void check over the pre-restart segments:** N155 1.9e−5 (valid); N128 3.6e−5 (valid); **N156 3.07e−3: a void in its first run.**
  - As for N149, the chain's segment-only `chk` would miss it. The N156 chain parent was replaced by `k2/n156_followup.sh` (sha bcf53b7d…0dbd; N149's follow-up with N156 settings). It waits for the resumed first run, then runs the registered restart `…156r`, lab3 and polishing.
  - Its header comment still says "149r" (cosmetic; the commands use `_G01_devcm156r`).
- **Review of N157 (fresh reviewer, read-only): go with amendments (1 required).**
  - Chain and shas verified; start feasible. Projections reproduce (linear 0.00813, quadratic 0.00751, cubic 0.00738, power law 0.00582).
  - **Omitted:** the power-law family is unstable. Through (0.02, 0.016, 0.0155) it gives 0.0045 (on the "faster" edge); a 4-point power law gives 0.0035 ("faster"); **β = 1/2 through the last two points gives g* 0.01531, released at 0.01525.**
  - Polynomial fits overshot at each past step; corrected, they give ≈ 0.0066–0.0070, on the 0.0067 edge.
  - P(graded) ≈ 0.3. A smooth NLP sends a multiplier to zero linearly, so β < 1 would mean lost regularity.
  - The registered "weak at marginal" change is sound (it needs pg ≲ 4.6e−6). There is a seam: λ ∈ [0.01, 0.01 + δλ).
  - **Main risk: maxit** (≈ 40%): ≈ 1e−3 excess to close at ≈ 2.9e−6 per iterate, as N151.
  - **N155 interim, visible in its log when N157 was written (descriptive, unscored):** S − 4g fell 4.39e−3 → 3.59e−3 by iterate ≈ 30, then rose steadily to 4.03e−3 by iterate 232.
  - **Reviewer's predictions:** weak (incl. marginal) 0.33 / bound 0.02 / at threshold 0.03 / released 0.12 / released (continuous) 0.05 / not a minimum 0.02 / indeterminate 0.40 / other 0.03. λ_J0 0.0066 ± 0.0015 (faster 0.12, power law 0.45, polynomial 0.40, slower 0.03).
- **Amendments adopted (all five, before launch, 02:22 UTC):**
  1. **(required) MAXIT raised to 800.** Chain re-frozen: `k2/n157_chain_frozen.sh` sha **2eb4c32b5b77eba5a153d66a0b27a6f23606f522a57a8199d272aaeb3a81925f** (the only change from the registered sha 72fe0414… is MAXIT).
  2. **Disclosed** as above. The "faster" bin is relabelled "**faster than the 3-point power law**".
  3. **Seam closed:** λ_J0 ∈ [0.01, 0.01 + δλ) counts as bound-or-weak for H157b. The spread of the four J0 multipliers is reported; weak at a marginal endpoint additionally requires spread ≤ max(δλ, 1e−4).
  4. **N155 × N157 interpretation matrix (stated before launch):**
     - N155 released + N157 weak or bound → continuous release with g* ∈ (0.015, 0.01525).
     - Both released → g* > 0.01525 (the β ≈ ½ fit) or a first-order release (to be split by excess size and dev_corr).
     - N155 bound or weak + N157 released → path dependence (or a numerical artefact) to be investigated.
     - Both weak or bound → g* < 0.015, against all current fits.
  5. **Disclosure:** N155's live log (span re-opening) was visible when my N157 predictions were written. **My prediction, revised now after that interim and the review, and so labelled:** weak or bound 0.40, λ_J0 0.0065 ± 0.002 (power law 0.45, polynomial 0.35, faster 0.15, slower 0.05); released 0.15; at threshold 0.05; indeterminate 0.35. The original stays above.
- Launched.

## N156 result (scored endpoint `n36_0+_G01_devcm156rp.json`: the registered restart after a first-run void, then mandatory polishing, which accepted no step; e57 via `ckpt_run.py`): valid, **marginal-certified** (pg 1.75e−6, δk 3.7e−6 < 3e−4); the four-gap face persists. Per-gap λ **100.799724**, **k(0.0125 → 0.01) 2.004824: H156b "drift law"** (2.1e−4 above the 2.00461 edge, outside the ±1.5e−4 band; not graded). The both-ended Maxwell-corrected k is 2.004830, in the same bin.
- **Predictions:** mine (drift law, k 2.0049 ± 0.0004) **met** (−0.2σ); the reviewer's (k 2.00490 ± 0.00020; drift 0.88) **met** (−0.4σ).
- **Distances to the references:** linear drift 2.00498 (−1.6e−4); quadratic drift 2.00493 (−1.1e−4); a + b/f² 2.00423 (+5.9e−4); trend 2.00542 (−6.0e−4); constant 2.00634.
- **Runs:**
  - **First run:** 80 accepted iterates before the 02:21 restart, then 400 after resume, ending at maxit. Pre-restart max|c − c₀| **3.07e−3**, so a **void** (hand check, interruption note 5). dev −3.89120369.
  - **Registered restart `…156r`:** trust region collapsed. max|c − c₀| 6.28e−5 (valid; r₀/40 ≈ 3.2e−4). dev −3.89120848, pg 1.753e−6.
  - **Polishing `…156rp`:** no step accepted; the endpoint and pg are unchanged. Per N152 amendment 1's convention, the `…p` output file is the scored endpoint.
- **KKT (lab3, GAP 0.01; 2e−4, 1.5e−4 and 1e−4 agree on pg and face λ):** 6 active (5 at 1e−4), λ_c +8.03834, σ_min 0.04009, rank 7.
  - Four face gaps at 0.0100000, λ 100.799724 each (equal to 2.5e−9 relative).
- **H156a (structural, near-touch rule):** holds.
  - G3/2|G3/2 at +1.7e−5 with λ −2.1e−7 (relative 2.1e−9).
  - E1/2|A2 at +1.41e−4 with λ −8.8e−8 (relative 8.7e−10).
  - No non-face relative λ in [1e−6, 0.01) (amendment 4). Next gap 0.0360 (E5/2|T1[J0]). Face persists.
- **Descriptive:**
  - (k − 2)/f_mid = 0.004824/0.01125 = **0.429**. Series 0.515 / 0.512 / 0.504 / 0.485 / 0.461 / **0.429**; drops 0.003 / 0.008 / 0.019 / 0.024 / 0.032.
  - **L at c₀** = −3.8912085 + 8.03834 × 6.28e−5 = **−3.890704** (registered −3.890846).
  - c offset 6.28e−5 (steady, as at every J0 endpoint).
- **Checks:** e49 (GAP 0.01) running, serialised; appended when done.
- **Reading:**
  - The seventh certified J0 step. The pre-declared curvature extrapolation, λf² quadratic in f (linear drift of (k − 2)/f), predicted k to 1.6e−4; the overshoot-corrected quadratic drift to 1.1e−4. It cleanly beat both named two-parameter laws: a + b/f² by 5.9e−4 and the trend by 6.0e−4.
  - As the review noted, this is a curvature extrapolation through the same points, not an independent mechanism. J0's exponent keeps approaching 2 from above, with (k − 2)/f falling at an accelerating rate.

## N155 result (scored endpoint `n36_2+_G015_devcm155p.json`; e57 via `ckpt_run.py`, resumed once after the 02:21 restart): valid, uncertified (pg 9.5e−5). **H155a: released** (the class needs no certification: S − 4g > 8e−4 over the last 50 accepted iterates, opening over the last 100, and the J0 gaps still on the floor have |λ| < 1e−4).
- **Predictions:** neither modal call held. Mine was indeterminate (0.40, revised before launch), with released at 0.25. The reviewer's was indeterminate (0.45), with released also at 0.25. Both modal predictions **failed**; the outcome was each forecast's second choice.
- **Runs:**
  - **First run:** 239 + 400 accepted iterates (one resume), ending at maxit. max|c − c₀| 1.94e−5 over both segments (valid). pg 8.1e−5, which triggered polishing.
  - **Polishing `…155p`:** 400 iterates, maxit, 0 releases. max|c − c₀| 1.90e−5. dev −0.26247477 → **−0.26247729**, still descending (−2.5e−6 over 400 iterates).
- **Span history (amendment 4):**
  - S − 4g 4.39e−3 (start) → 3.59e−3 (iterate ≈ 30) → 4.04e−3 (iterate 239) → 4.35e−3 (end of first run) → **4.80e−3** (end of polishing).
  - That is the maximum, still rising at ≈ 1.1e−6 per iterate. **A large excess** (≳ 3e−3).
- **KKT (lab3, GAP 0.015, at `…155p`; 2e−4 and 1.5e−4 agree):** 6 active, pg 9.47e−5, λ_c −2.83863, σ_min 0.01021.
  - J2 group 2.03892 (± 1.5e−6); T1|E 0.19189.
  - **J0 group:**

    | Gap | Position | λ |
    |---|---|---|
    | A1\|G3/2 | 0.0151062 (floor) | −3.6e−8 |
    | G3/2\|E1/2 | 0.0151183 (floor) | −8.9e−8 |
    | T1[J0]\|A1 | **0.0158862** (+7.9e−4) | off the floor |
    | E1/2\|T2 | **0.0186858** (+3.6e−3) | off the floor |

  - So the same two J0 gaps open as in N142, which had E1/2|T2 +5.8e−3 and T1[J0]|A1 +6.7e−4.
- **Secondary:**
  - **dev_corr** = −0.2624773 − (−2.83863)(1.90e−5) = **−0.2624233**. N142: −0.2624550, i.e. 3.2e−5 lower and further along the same released branch.
  - Bound-branch projection L(0.015) ≈ −0.26245 ± 5e−5. N155 is 2.7e−5 above it and still descending, so this is not decisive.
  - J2-group λ 2.03892 vs N142's 2.06205: N155 is less advanced along the branch.
  - H155b is not applicable (no certified bound endpoint).
- **Reading (pre-declared):**
  - By N155 amendment 4, "a large excess (≳ 3e−3) together with a bound N153" is the **first-order signature**. Both hold: N153 is certified bound at 0.0155 with λ_J0 0.0151, and N155 released from the nearest bound start, with excess 4.8e−3 and growing.
  - Three paths to 0.015 (N136, N142, N155) all release, with the same two J0 gaps opening.
  - **Caveats:**
    - The released endpoint is neither converged nor certified.
    - The smooth bound-side fits still put the zero at 0.0150–0.0152, so "a continuous vanishing just above 0.015, followed by a large-amplitude released branch" is not excluded. The large, still-growing excess argues against a small continuous opening.
  - **N157 (0.01525) decides between these by the interpretation matrix:** weak or bound there means continuous with g* ∈ (0.015, 0.01525); released there means g* > 0.01525 or first order.
- **N156 checks (completes the N156 result):** e49 (`n156_verify.json`, GAP 0.01, CMIN 0.06, serialised; n42.json restored and verified identical) checks_ok True; retract_move 6.5e−12; min_gap 0.0100000; dev −3.89120848; eig vs e38 c3 4.0e−8; track_ok and band_ok True. The N156 certificate stands.
- **N157 interim (first run ended 05:07:48 UTC; not a result):** 800 iterates, maxit. S − 4g 1.41e−3 → **1.06e−3**, still closing at a slowing ≈ 4e−7 per iterate. pg 7.1e−5, so the registered polishing (MAXIT 800) started at 05:07:54. N157 is scored when the polishing ends.

## N158 (own idea; prospective, sharp, can fail): does the drift law predict J0's exponent again at 0.0075? J0 + 0.01 → 0.0075, from N156rp, with e57 (checkpointing wrapper)
- **Why.** The drift law (λf² quadratic in f, i.e. linear drift in (k − 2)/f) predicted N156 to 1.1–1.6e−4, against 6e−4 for both two-parameter laws. One success may be luck; this repeats the test one step further, with references frozen now.
- **Run:** chain `k2/n158_chain_frozen.sh` (sha 0f719308db40a1850d876304afff8f510e0e5b4e74a518e6983f6761d82ed620). It is N156's chain with labels, GAP 0.0075, DTARGET −5.2451, start and suffix changed. Start `n8_n36_0+_G01_devcm156rp_14.json` (sha 8fc8a670…6197; feasible: all gaps ≥ 0.01); suffix `_G00075_devcm158`; MAXIT 400; void restart; polishing if 1e−6 ≤ pg ≤ 1e−4.
  - **L(0.0075) at c₀ ≈ −5.23551** (−3.890704 minus 4·∫λ dg, k 2.0040). DTARGET = L − 1.285 f = **−5.2451**.
  - P(void) ≈ 60%. On a restart (interruption note 4/5), the void check is done by hand over all segments, with the follow-up-script procedure.
- **H158a (structural):** as N156, including the near-touch rule and N156 amendment 4 (a relative λ in [1e−6, 0.01) on a non-face gap → unscored). Watch E5/2|T1[J0] (0.0360 at N156, falling).
- **H158b (primary): k(0.01 → 0.0075)** = ln(λ/100.799724)/ln(4/3), uncorrected. Corrected k is both-ended; if the two fall in different bins, the result is graded. References frozen from certified points (no Maxwell):
  - a + b/f² (0.0125 / 0.01) **2.00291**;
  - **drift law**: linear (k − 2)/f, last 2, **2.00347**; quadratic, last 3, **2.00337**; cubic, last 4, 2.00331. λf² quadratic in f (0.015 / 0.0125 / 0.01) gives 2.00347.
  - trend λf² linear in f (0.015 / 0.0125 / 0.01) **2.00392**;
  - constant 2.00482.
- **Bins** (midpoints between the linear-drift value and its neighbours): "**a + b/f² side**" < 2.00319; "**drift law**" [2.00319, 2.00370); "**trend side**" [2.00370, 2.00437); "**constant or above**" ≥ 2.00437. Graded within ±max(1.5e−4, δk + 5e−5).
- **Score eligibility:** as N156. The start term is pg/(σ_min·λ·ln(4/3)) for N156rp = 1.7525e−6/(0.04009 × 100.80 × 0.28768) = 1.5e−6.
- **Secondary:** (k − 2)/f_mid; both-ended Maxwell k; G3/2|G3/2, E1/2|A2 and E5/2|T1[J0] margins; L at c₀; e49 at 0.0075.
- **My prediction:** drift law, k **2.00337 ± 0.00030** (the quadratic drift, since linear drift read high at four of five steps). a + b/f² side 0.20, drift 0.60, trend 0.15, constant 0.05. P(score-eligible) ≈ 0.6.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm158*` outputs or checkpoints exist.

## N159 (own idea; prospective, can fail): is the release at 0.015 path-independent, or does the bound branch nearest the transition persist (hysteresis)? J2 + 0.0155 → 0.015, from N153 (certified bound, λ_J0 0.01506), with e57 (checkpointing wrapper)
- **Why.**
  - N155 (from N146p at 0.016), N142 and N136 all released at 0.015.
  - A first-order transition with hysteresis would let the bound face survive as a local minimum below g*, most plausibly when started from the bound point nearest the transition, which is N153.
  - Under a continuous vanishing, a bound face below g* is not a minimum, so the run must release.
  - The test is sharp only in one direction: "bound or weak at 0.015" would show coexistence with N155's released branch, which is a first-order signature. "Released" is the continuous-compatible outcome, and on its own it is not decisive.
- **Run:** chain `k2/n159_chain_frozen.sh` (sha 1f43eb480212375e184d2bb006b156e22417386c6cec994ad9b80f1aef614ab5).
  - It is N157's re-frozen chain (MAXIT 800) with labels, GAP 0.015, DTARGET −0.2732 (= N155's), suffix `_G015_devcm159` and lab3 gap changed.
  - Start `n8_n36_2+_G0155_devcm153_14.json` (sha 18cd7307…74a7; feasible: all gaps ≥ 0.015598, above the new floor).
  - Void restart; polishing (MAXIT 800) if 1e−6 ≤ pg ≤ 1e−4. The start excess at the new floor is S − 4g ≈ 3.98e−4 + 4 × 5e−4 = **2.40e−3**.
- **H159a (primary):** N157's amended classes, with N157's amendments 1 and 3 (the weak-at-marginal rule and the seam).
  - **"Coexistence"** = bound or weak here while N155 is released.
- **H159b (if released): branch identity.** Do the same two J0 gaps open (E1/2|T2 and T1[J0]|A1, as in N142 and N155)?
  - "Same branch" if both are off the floor by > 2e−4 and the other two J0 gaps are on it; otherwise "different branch".
- **H159c (if both released): end-state comparison.** dev_corr is compared with N155's −0.2624233.
  - |Δ| < 5e−5 → "same basin";
  - otherwise, the lower value is reported as the better minimum. Both endpoints are unconverged, so this is descriptive.
- **Secondary:** S − 4g trajectory (does it first close, as N155's did to iterate ≈ 30, then open?); λ_J0 trajectory sign; J2-group λ vs N155's 2.03892; e49 if certified.
- **Interpretation, with N157 (stated now):**
  - N159 released + N157 weak or bound → continuous with g* ∈ (0.015, 0.01525), with no hysteresis seen on this path.
  - N159 bound or weak (with N155 released) → coexistence: first order with a metastable bound branch, whatever N157 shows.
  - N159 released + N157 released → g* > 0.01525 or first order without visible hysteresis. Excess size and dev_corr are reported.
- **Stated limits:** one path, one start, finite iterations. "Released" can also mean the bound face became unstable along this path. An indeterminate (maxit) end is likely: the excess must close by ≈ 2e−3 or open.
- **My prediction:** released 0.45 (same branch 0.40); bound or weak 0.15; at threshold 0.05; indeterminate 0.35.
  - Reason: N155 from a bound 0.016 start already released, and N157's excess is closing slowly toward a small baseline, which argues mildly against strong metastability.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm159*` outputs or checkpoints exist.
- **Review of N158 (fresh reviewer, read-only): no-go as registered; go with amendment 1 (required).**
  - Chain, shas, start feasibility and all arithmetic reproduce (a + b/f² 2.002908; trend 2.003918; drift linear 2.003471, quadratic 2.003367, cubic 2.003306; λf² quadratic 2.003467; L −5.235511; start term 1.51e−6).
  - **Face risk (decisive):** lab3 on the certified chain shows E5/2|T1[J0] at 0.1309 / 0.1135 / 0.0969 / 0.0691 / 0.0360 (f = 0.0225 / 0.019 / 0.015 / 0.0125 / 0.01). Its fall is speeding up: −0.0253, then −0.0306 per 0.0025 step. Every fit puts the margin at −0.001 to −0.018 at 0.0075 (zero at f ≈ 0.0079–0.0082). So P(face change, unscored) ≈ 0.8.
  - **Informativeness:** the drift bin is bracketed by a + b/f² (missed low) and the trend (missed high), so landing between them is close to forced. The value is the informative part. Shrinking a + b/f² misses put k near the low edge; P(graded) ≈ 0.35. P(void) ≈ 60–65%.
  - Wording: linear drift read high at **4 of 4** testable steps, not 4 of 5.
  - **Reviewer's predictions:** as registered, P(score-eligible) ≈ 0.15. At 0.009: k **2.00375 ± 0.00012**; a + b/f² side 0.25 / drift 0.70 / trend 0.05; P(graded) ≈ 0.45; P(score-eligible) ≈ 0.6.
- **Amendments adopted (before launch, 05:12 UTC):**
  1. **(required) GAP 0.01 → 0.009** (step ln(10/9)). Chain re-frozen: `k2/n158_chain_frozen.sh` sha **d11003b6dea84538808a785d0225670640a79912c1938d9a51e2e171d2e16ef1**. The only changes from the registered 0f719308… are GAP 0.009, DTARGET −4.3504, suffix `_G0009_devcm158` and the lab3 gap. The start is unchanged and feasible (all gaps ≥ 0.01).
     - **Primary H158b:** k(0.01 → 0.009) = ln(λ/100.799724)/ln(10/9).
     - **References (reviewer's, checked):** a + b/f² **2.00345**; drift linear **2.00386**, quadratic **2.00379**; λf² quadratic 2.00388; trend **2.00436**; constant 2.00482.
     - **Bins:** "a + b/f² side" < 2.003655; "drift law" [2.003655, 2.00411); "trend side" [2.00411, 2.00459); "constant or above" ≥ 2.00459. Graded band as registered.
     - L(0.009) ≈ −4.3388 (−4.3386 at k 2.0038; DTARGET is unreachable either way). Start term 4.1e−6.
  2. **(required) Sharp secondary:** the E5/2|T1[J0] margin above the floor at the endpoint, projected at **0.012–0.016** (registered range [0.008, 0.020]). If it becomes active (within 2e−4 with λ ≥ 1e−6 relative), that is a face change and H158b is unscored.
  3. The drift bin is bracketed by two laws that miss in opposite directions. The informative score is therefore also the value: **|k − 2.00379| ≤ 1.5e−4** is reported as "quadratic drift met".
  4. "4 of 5" corrected to "4 of 4" (the original line stays).
  5. Cosmetic L/DTARGET point noted. No change.
- **My prediction, revised for 0.009 (the original for 0.0075 stays above):** drift law, k **2.0038 ± 0.0002**; a + b/f² side 0.25, drift 0.60, trend 0.10, constant 0.05. E5/2|T1[J0] margin 0.014 ± 0.003. P(score-eligible) ≈ 0.6.
- Launched.
- **Review of N159 (fresh reviewer, read-only): go with amendments (A1, A2, A3, A5 required).**
  - Chain, sha, start sha and feasibility verified: lab3 at 0.015 gives min gap 0.015598 with nothing active. Start excess 2.398e−3 (J2-group excess 1.8e−3). DTARGET equals N155's.
  - **The saddle concern is handled.** Bound and weak need a certified or marginal endpoint with λ_J0 − δλ > 0, which makes the face a local minimum in the J0-opening directions. Lingering near an unstable face is "indeterminate", and a certified λ < 0 is "not a minimum".
  - **The "Why" conflates g* with g_b.** g* is the dev crossing of the branches; g_b is where λ_J0 → 0, the bound face's stability limit. No bound face survives below g_b in either picture. So "bound at 0.015" means g_b < 0.015 while N155's state coexists, which contradicts every fit except the linear one (0.01496).
  - **Matrix row 1 does not follow.** With g_b ∈ (0.015, 0.01525), the order is set by the size of the released excess below g_b. A missing bound-side hysteresis says nothing.
  - **Closure rates:** N151 ≈ 3e−6 per iterate; N157 ≈ 4e−7 per iterate and slowing (its polishing was at 1.049e−3 after 26 iterates). To score bound, N159 must close ≈ 2.0e−3, which is practically unreachable within 800 + 800 iterates. So **P(bound or weak) ≈ 0.03**, and the run is effectively released vs indeterminate.
  - N136 reached 2.19e−3 (below N159's start) at iterate 100 and still reopened. N155 bottomed at iterate 29 (3.53e−3), then opened at ≈ 6.5e−7 per iterate. Void risk ≈ 2% (max|c − c₀| 1.9e−5 in N155 and N157).
  - My reason "N157 closing argues against metastability" is weak: slow closure above g_b is expected in both pictures.
  - **Reviewer's predictions:** released 0.65 (same branch 0.85 given release; "same basin" 0.6); indeterminate 0.26; bound or weak 0.03; partial or other 0.03; released (continuous) 0.01; at threshold 0.01; not a minimum 0.01.
- **Amendments adopted (all six, before launch, 05:15 UTC):**
  1. **(A1, required) "Why" restated:** "bound or weak at 0.015" would mean that the bound face's stability limit g_b lies below 0.015 while N155's large-excess released state coexists at the same gap. That is a first-order signature, against every bound-side fit but the linear one. **The test cannot be sharp toward coexistence within 800 + 800 iterates.** Its real information is whether the released state is path-independent (H159b/c), now the primary reading.
  2. **(A2, required) Matrix row 1 replaced:** N159 released + N157 weak or bound → g_b ∈ (0.015, 0.01525). The order is judged by excess size (N155 amendment 4), not by N159.
  3. **(A3, required) Rows added:**
     - N157 indeterminate + N159 released → g_b not located further. N159 gives path-independence evidence only.
     - N159 indeterminate → no reading on hysteresis. Trajectories are reported only.
  4. **(A4) On bound or weak:** dev_corr is reported against N142 (−0.2624550) and N155 (−0.2624233). "Metastable" stays undetermined unless the difference exceeds 2e−6 plus the uncertainty.
  5. **(A5, required) Opening guard tightened:** "opening" requires the end value minus the value 100 accepted iterates earlier to be ≥ 1e−5. The last-50 and last-100 windows are computed across the first run plus polishing (N157 is scored the same way, since its polishing is already running and it shares the class).
  6. **(A6) Void check:** after a container restart, the void check is done by hand across all segments (interruption note 5), with the follow-up-script procedure.
- **My prediction, revised after the review (the original stays above):** released 0.60 (same branch 0.50 overall; "same basin" 0.35 overall); indeterminate 0.33; bound or weak 0.03; other 0.04.
- Launched.
- **N128 interim (not a result):** rung t200 ended "bar met" (dev −2.0000) at 05:49 UTC after three restarts. Across all segments max|c − c₀| is 6.8e−5 / 3.6e−5 / 1.46e−5, so it is valid. The level is already inside the reviewer's modal bin (−2.3, −2.0]. Rung t210 (target −2.1) started from the t200 endpoint. Nothing is scored until a rung ends without "bar met".

## N157 result (scored endpoint `n36_2+_G01525_devcm157p.json`, sha of n8 65f17217…7cd1; e57 via `ckpt_run.py`, no restart): valid, uncertified (pg 6.4e−5). **H157a: indeterminate.** H157b not applicable.
- **Runs:**
  - First run: 800 iterates, maxit, max|c − c₀| 1.9e−5.
  - Registered polishing `…157p`: 800 iterates, maxit, max|c − c₀| 1.86e−5. Trust radius 3.1e−5 throughout, with 7 pins. dev −0.26094276.
- **Span (first run plus polishing, per N159 amendment 5):** S − 4g 1.41e−3 (start) → 1.06e−3 → **7.62e−4** (end).
  - It is still closing: −2.06e−5 over the last 100 iterates, ≈ −2.1e−7 per iterate over the last 200, slowing.
  - Not "released": the minimum over the last 50 is 7.62e−4 < 8e−4, and the span is closing.
  - Not bound or weak: pg > 1e−5. The J2-group excess is pinned at 3.0e−4 (bound baseline).
- **KKT (lab3, GAP 0.01525; 2e−4 and 1.5e−4 agree; 1e−4 fails):** 7 active, pg 6.42e−5, λ_c −2.78655, σ_min 0.00984.
  - J2 group 1.92845 (± 1e−6); T1|E 0.19323.
  - **J0 group:** T1[J0]|A1, A1|G3/2 and G3/2|E1/2 on the floor, with λ 1.5e−6, 1.4e−6 and 4.2e−7 (unresolved: δλ = pg/σ_min ≈ 6.5e−3). **E1/2|T2 is still off the floor at 0.0157089 (+3.6e−4 above the pinned others).** The face is incomplete, so these multipliers are not λ_J0.
- **Predictions:**
  - Mine, revised before launch (weak or bound 0.40, modal), **failed**. My indeterminate was 0.35.
  - The reviewer's modal indeterminate (0.40) **met**.
  - The review's main risk (maxit ≈ 40%) was realised, even with MAXIT 800 + 800.
- **Secondary:**
  - **dev_corr** = −0.26094276 − (−2.78655)(1.857e−5) = **−0.2608910**. This equals the bound-branch projection L ≈ −0.26089 used for DTARGET (registered in the prereg).
  - J2-group λ 1.92845 (N153 at 0.0155: see N153 result).
- **Reading:**
  - **Interpretation matrix (N159 amendment 3):** N157 indeterminate → g_b not located further by N157.
  - **Descriptive only:** the span closed throughout 1600 iterates with no sign of reopening, and dev_corr sits on the bound-branch projection. That leans toward "g_b < 0.01525" (as every smooth fit says) and against the β = ½ fit (g* 0.01531, release at 0.01525). It is not a certificate: the closure is trust-radius-limited.
  - Stated limit: this path only.

## N160 (own idea; prospective, sharp, can fail): which side of g_b is 0.0151? The polynomial fits say bound; the power law and β = ½ fits say released. J2 + 0.01525 → 0.0151, from N157p, with e57 (checkpointing wrapper)
- **Why.**
  - The certified bound points (λ_J0 0.1459 / 0.1297 / 0.0949 / 0.0607 / 0.0289 / 0.01506 at 0.03 / 0.025 / 0.02 / 0.0175 / 0.016 / 0.0155) give two families of fits that disagree at 0.0151.
  - The polynomial fits put g_b at 0.01496 / 0.01501 / 0.01502 (linear, quadratic, cubic) and predict a bound face at 0.0151 with λ_J0 **0.0040 / 0.0028 / 0.0026**.
  - The power law (g* 0.01516, β 0.72) and the β = ½ fit (g* 0.01531) put 0.0151 below g_b, so the face must release.
  - N157 (0.01525) closed for 1600 iterates without certifying. A step to 0.0151 separates the families by the *sign* of the span trend, which is readable within one 800-iterate run even when certification is out of reach.
- **Run:** chain `k2/n160_chain_frozen.sh` (sha 911f3e4b2bc031b1ce516676a39d03952714accfade4367afebde2d9ebcddd0b).
  - It is N159's chain (MAXIT 800) with labels, GAP 0.0151, start, suffix and lab3 gap changed. DTARGET −0.2725 is L − 0.0107, with L ≈ −0.26178 extrapolated linearly from N153 → N157 dev_corr (unreachable either way).
  - Start `n8_n36_2+_G01525_devcm157p_14.json` (sha 65f17217…7cd1; feasible: all gaps ≥ 0.01535, a downward step). Suffix `_G0151_devcm160`.
  - Void restart; polishing (MAXIT 800) if 1e−6 ≤ pg ≤ 1e−4. The start excess at the new floor is S − 4g ≈ 7.62e−4 + 4 × 1.5e−4 = **1.36e−3**.
- **H160 (primary): span trend in the first run.** S − 4g (J0 span, from the n8 hist, as the N159 reviewer's script) is read over accepted iterates **200 → 800 of the first run** (or of the restart, if the first run voids). Iterates before 200 are excluded as the start transient: N155 bottomed at 29 and N159 at 8.
  - "**Opening → g_b > 0.0151 (power-law / β = ½ side)**": end − value at 200 ≥ +1e−5 **and** end − value 100 earlier ≥ +1e−5.
  - "**Closing → g_b < 0.0151 (polynomial side)**": both ≤ −1e−5.
  - "**Flat or mixed**": otherwise; unscored.
- **H160b (classes, as N157 with N159 amendment 5, at the scored endpoint after any polishing):** reported. If certified bound or weak, λ_J0 is compared with the polynomial values: < 0.0021 "below the polynomials"; [0.0021, 0.0045] "on them"; > 0.0045 "above".
- **Interpretation (stated now):**
  - Closing here plus N157 closing → g_b < 0.0151 on this path. Then N155/N159's releases at 0.015 sit within ≈ 1e−4 of g_b, and the excess size (≈ 4.8e−3) argues for a first-order release just below a nearly vanished bound face.
  - Opening → g_b ∈ (0.0151, 0.01525). The power-law family is favoured over the polynomials.
- **Stated limits:** the trend is trust-radius-limited, so it gives a sign, not a rate. One path. "Closing" could in principle be slow relaxation of a face that later reopens (as N155's span closed until iterate 29). The 200-iterate exclusion and the two-window rule are the guard.
- **My prediction:** closing 0.50, opening 0.35, flat or mixed 0.15. Classes: indeterminate 0.60, released 0.30, bound or weak 0.05, other 0.05.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm160*` outputs or checkpoints exist.
- **Review of N160 (fresh reviewer, read-only): go with amendments (1–3 required).**
  - Chain, shas, feasibility (min gap 0.0153498, nothing active) and DTARGET (−0.272479) verified. Start excess 1.3619e−3 (J2-group excess 7.5e−4).
  - Fits reproduce: polynomial zeros 0.014956 / 0.015012 / 0.015023 (5-point 0.015026), with λ(0.0151) 0.00399 / 0.00282 / 0.00256. Power law g* 0.015156 (β 0.727); β = ½ g* 0.015314.
  - **Omitted:** power laws through (0.02, 0.016, 0.0155) give g* 0.015201, and through 0.025… give 0.015257; β 0.8 gives 0.015103. The polynomials overshot at every past step (corrected zero ≈ 0.01505–0.0151). So 0.0151 sits mid-bracket.
  - **What the sign measures:** the slope at the current excess, not λ at the face. Closing means a stable face unless a small released minimum lies below (continuous, g_b just above 0.0151). Opening means unstable unless there is a barrier.
  - **Rates (accepted-row windows):**

    | Run | 200 → end | Last 100 |
    |---|---|---|
    | N157 first run | −2.71e−4 | −3.8e−5 |
    | N157p | −2.13e−4 | −2.1e−5 |
    | N159 (first run, 800 rows) | +1.56e−4 | +2.3e−5 |
    | N155 | +3.4e−4 | +9.5e−5 |

    Step noise is ≈ 1e−6, so ±1e−5 is safe.
  - **Main risk:** interpolating the N157 and N159 rates in g puts the null at **0.01509–0.01513**, so the last-100 rule likely sits at threshold. P(flat or mixed) ≈ 0.35.
  - **Pin premise wrong:** N159 began opening at iterate 8 while J2 was still closing (≈ 3e−6 per iterate over 10–50), and slowed when J2 pinned at ≈ 50. The early transient ends by ≈ 60, so the 200 exclusion is sensible.
  - "Released" is near-automatic, since the start is already above 8e−4. "Bound" is unreachable.
  - **Reviewer's predictions:** H160 opening 0.40, closing 0.30, flat or mixed 0.30. Classes: indeterminate 0.62, released 0.33, bound or weak 0.02, other 0.03.
- **Amendments adopted (all six, before launch, 07:40 UTC):**
  1. **(required) Index:** accepted rows of the n8 hist, row 0 = start, counted across resumed segments; end = the first run's (or the restart's) last accepted row. If that run has fewer than 300 accepted rows, H160 is scored from H160b: certified bound or weak → closing; released → opening; otherwise unscored.
  2. **(required) The late-window rule is now "end − value 200 rows earlier"** (≥ +1e−5 or ≤ −1e−5). 200 → end is kept at ±1e−5.
  3. **(required) Labels restated as the slope at the current excess.**
     - Closing → the face is stable on this path (g_b < 0.0151), unless the closure stalls above the bound baseline (≈ 4e−4).
     - Opening → unstable (g_b > 0.0151), unless there is a barrier.
     - Added to the stated limits.
  4. **Secondary guards:** the J2 excess must stay ≤ 3.1e−4 from row 200 on (flagged if it unpins). n_pinned over 200–800 is reported. Endpoint per-gap lab3 is reported, with whether T1[J0]|A1 is > 2e−4 above the floor (the released-branch signature, as H159b).
  5. **"Flat or mixed"** is read descriptively as "g_b ≈ 0.0151 within a few e−5". The rate interpolation (null at 0.01509–0.01513) and the extra power-law fits come from this review, as disclosed above.
  6. **The first-order reading keeps N155's caveat:** a continuous vanishing followed by a large released branch is not excluded, and 4.8e−3 is a lower bound. The pin premise is corrected as above.
- **My prediction, revised after the review (the original stays above):** closing 0.40, opening 0.35, flat or mixed 0.25. Classes unchanged.
- Launched.

## N158 result (scored endpoint `n36_0+_G0009_devcm158rp.json`, n8 sha 40984284…96ed6: the registered restart after a first-run void, then mandatory polishing, which accepted one step; e57 via `ckpt_run.py`, no container restart): valid, **marginal-certified** (pg 2.78e−6, δk 5.3e−6 including the start term 4.1e−6 → ≤ 9.4e−6). The four-gap face persists.
- **Headline:** per-gap λ **124.493968**, **k(0.01 → 0.009) 2.003802: H158b "drift law"** (1.5e−4 above the 2.003655 edge, outside the ±1.5e−4 band; not graded).
  - **Quadratic drift met:** |k − 2.00379| = **1.2e−5** (amendment 3).
  - Both-ended Maxwell-corrected k (local slope −λ_c/(4f) at each end, N140 convention) is **2.003817**, in the same bin.
- **Predictions:**
  - Mine, revised for 0.009 (drift law, k 2.0038 ± 0.0002): **met** (+0.0σ).
  - The reviewer's (k 2.00375 ± 0.00012, drift 0.70): **met** (+0.4σ).
  - My original (0.0075) prediction is moot: the gap was changed before launch.
- **Distances to the references:**

  | Reference | Value | Distance |
  |---|---|---|
  | Quadratic drift | 2.00379 | **+1.2e−5** |
  | Linear drift | 2.00386 | −5.8e−5 |
  | λf² quadratic | 2.00388 | −7.8e−5 |
  | a + b/f² | 2.00345 | +3.5e−4 |
  | Trend | 2.00436 | −5.6e−4 |
  | Constant | 2.00482 | — |

- **Runs:**
  - **First run:** 400 iterates, maxit. max|c − c₀| **1.95e−3** → **void** (by the chain's `chk`, no restart).
  - **Registered restart `…158r`:** 276 accepted iterates, trust region collapsed. max|c − c₀| 6.20e−5. pg 2.19e−6.
  - **Polishing `…158rp`:** one step accepted, trust region collapsed. max|c − c₀| 6.20e−5. dev −4.33929479. No e57 releases in any segment.
- **KKT (lab3, GAP 0.009; 2e−4, 1.5e−4 and 1e−4 agree):** 6 active (5 at 1e−4), pg 2.78e−6, λ_c **+8.93753**, σ_min 0.04019, rank 7.
  - Four face gaps at 0.0090000, with λ 124.4939674–124.4939677 (equal to 3e−9 relative).
- **H158a (structural, near-touch rule):** holds.
  - G3/2|G3/2 at +5.3e−5 with λ +1.7e−7 (relative 1.4e−9).
  - E1/2|A2 at +1.01e−4 with λ −2.8e−7.
  - No non-face relative λ in [1e−6, 0.01).
- **Amendment 2 (sharp secondary): the E5/2|T1[J0] margin is 0.0099042.** That is inside the registered [0.008, 0.020], but **below the projected 0.012–0.016 and below my 0.014 ± 0.003**: the fall keeps accelerating.
  - Margins by f: 0.0566 / 0.0260 / **0.0099** at 0.0125 / 0.01 / 0.009.
  - Per 0.001: −0.0122, then **−0.0161**.
  - Projected activation at f ≈ **0.0084–0.0086**, so the four-gap J0 face ends just below this gap.
- **Descriptive:**
  - (k − 2)/f_mid = 0.003802/0.0095 = **0.400**. Series 0.515 / 0.512 / 0.504 / 0.485 / 0.461 / 0.429 / **0.400**; the drops (per f_mid unit) keep growing.
  - **L at c₀** = −4.3392948 + 8.93753 × 6.20e−5 = **−4.338740** (registered −4.3388).
  - c offset 6.20e−5 (steady).
- **Checks:** e49 (GAP 0.009) running, serialised; appended when done.
- **Reading:**
  - The eighth certified J0 step, and the second in a row where the pre-declared curvature extrapolation (quadratic drift of (k − 2)/f) predicted k: to 1.1e−4 at N156 and **1.2e−5** here. Both two-parameter laws missed by 3.5–5.6e−4, in opposite directions.
  - As both reviews stressed, the drift law is a curvature extrapolation through the same points, not a mechanism. Its value-level success is the informative part.
  - The four-gap face is about to end: E5/2|T1[J0] activates near f ≈ 0.0085.

## N161 (own idea; prospective, sharp, can fail): does J0's four-gap face end at the projected point, and what does the face change do to the exponent? J0 + 0.009 → 0.008, from N158rp, with e57 (checkpointing wrapper)
- **Why.**
  - E5/2|T1[J0]'s margin above the floor fell 0.0566 → 0.0260 → 0.0099 (f 0.0125 / 0.01 / 0.009), accelerating (−0.0122, then −0.0161 per 0.001).
  - Projected to 0.008, it would be ≈ −0.006 to −0.010, so it becomes active between 0.0086 and 0.0084.
  - The drift law (quadratic drift of (k − 2)/f) has predicted the last two exponents to 1.1e−4 and 1.2e−5, for the four-gap face. A fifth binding gap is the first structural change on this path since N139. Whether the law survives it says whether the law describes the face or the family.
- **Run:** chain `k2/n161_chain_frozen.sh` (sha 381983fc0df7ea9d654ac509981c63a843a2a327bf4db82d4b7f7262742ed49d). It is N158's re-frozen chain with labels, GAP 0.008, DTARGET −4.9094, start, suffix and lab3 gap changed.
  - Start `n8_n36_0+_G0009_devcm158rp_14.json` (sha 40984284…96ed6; feasible: all gaps ≥ 0.009). Suffix `_G0008_devcm161`; MAXIT 400; void restart; polishing if 1e−6 ≤ pg ≤ 1e−4.
  - **L(0.008) at c₀ ≈ −4.89908** (−4.338740 minus 4·∫λ dg at k 2.0034; four-gap face assumed). DTARGET = L − 1.285 f = **−4.9094**.
  - P(void) ≈ 60%. On a container restart, the void check is done by hand across all segments, with the follow-up-script procedure.
- **H161a (primary, structural): does E5/2|T1[J0] bind at 0.008?** Read from lab3 at the scored endpoint (thresholds 2e−4 and 1.5e−4):
  - "**binds**": within floor + 2e−4 and active with λ ≥ 1e−6 relative to the face λ, i.e. a five-gap face;
  - "**touches**": within 2e−4 with |λ| < 1e−6 relative (reported; it counts as "not binding" for H161b);
  - "**stays open**": margin > 2e−4. The margin is reported against the projection [−0.010, −0.006] → active. A margin > 0.002 would mean the fall decelerated sharply.
  - Any other newly active gap is reported by label (a face change of another kind).
  - Certification as N156/N158: certified pg < 1e−6; marginal 1e−6 ≤ pg ≤ 1e−5 with δk < 3e−4. An uncertified endpoint scores H161a descriptively from geometry (margin) only.
- **H161b: k of the four original face gaps**, k = ln(λ̄₄/124.493968)/ln(9/8), with λ̄₄ the mean λ of T1[J0]|A1, A1|G3/2, G3/2|E1/2 and E1/2|T2.
  - **No-change references (four-gap face, frozen now):**

    | Reference | k |
    |---|---|
    | a + b/f² | **2.00304** |
    | Drift law, linear / quadratic / cubic | **2.00326** / 2.00324 / 2.00325 |
    | λf² quadratic | 2.00326 |
    | Trend | **2.00367** |
    | Constant | 2.00380 |

    The a + b/f² backtest at 0.009 was 2.00345, against 2.003802 measured.
  - **If "binds":** "**below the drift law**" k < 2.00294; "**on it**" [2.00294, 2.00354]; "**above**" > 2.00354 (±3e−4 around 2.00324). Graded within ±max(1e−4, δk) of an edge.
  - **If not binding:** the N158 bins are re-centred: "a + b/f² side" < 2.00315; "drift law" [2.00315, 2.003455); "trend side" [2.003455, 2.003735); "constant or above" ≥ 2.003735. Graded within ±max(1e−4, δk + 5e−5).
- **H161c (if binds): load share.** λ(E5/2|T1[J0])/λ̄₄ is reported, together with Σλ and λ_c against the four-gap extrapolation (λ_c 8.04 → 8.94 → ≈ 9.95).
- **Secondary:** G3/2|G3/2 and E1/2|A2 margins (near-touch at 5e−5 and 1.0e−4); (k − 2)/f_mid; both-ended Maxwell k; L at c₀; e49 at 0.008.
- **My prediction:**
  - **H161a: binds 0.70**, touches 0.10, stays open 0.15, other 0.05.
  - **H161b, if binds:** below 0.50, on 0.35, above 0.15. A fifth multiplier should share the load and slow the four-gap λ.
  - If not binding: drift law, k 2.00325 ± 0.0002.
  - P(score-eligible) ≈ 0.55.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm161*` outputs or checkpoints exist.
- **N158 checks (completes the N158 result):** e49 passed: checks_ok True; track_ok and band_ok True; the N158 certificate stands.
  - Run: `n158_verify.json`, GAP 0.009, CMIN 0.06, serialised; n42.json restored and verified identical.
  - retract_move 1.1e−12; min_gap 0.0090000; dev −4.33929479; eig vs e38 c3 5.3e−8.
- **Review of N161 (fresh reviewer, read-only): go with amendments (1 and 2 required).**
  - Chain, sha, start sha and feasibility verified (nothing active at 0.008; min gap 0.009). No `*devcm161*` or `*G0008*` files exist.
  - **All references reproduce:** a + b/f² 2.003042; drift 2.003263 / 2.003244 / 2.003247; λf² quadratic 2.003256; trend 2.003674 (2-point 2.003400, 4-point 2.003938); constant 2.003802. L −4.89906 to −4.89909; DTARGET correct.
  - **Bin edges mix two drift variants:** 2.00315 uses linear drift, 2.003455 quadratic.
  - **E5/2|T1[J0] margin series** (f 0.03 → 0.009): 0.1327 / 0.1190 / 0.1084 / 0.0945 / 0.0819 / 0.0566 / 0.0260 / 0.0099.
    - Every fit projects a negative margin at 0.008, from −0.002 to −0.009 (zero at f* 0.0082–0.0085). The registered [−0.010, −0.006] is too narrow on the open side.
    - P(binds) ≈ 0.85. At 0.0085 every fit stays open, and 0.00825 sits inside the f* band, so 0.008 is the right step.
  - **Well-posedness:** the E5/2|T1[J0] gradient lies 98.5% outside the active span, so rank goes 7 → 8 with σ_min ≈ 0.04 (well conditioned).
    - Risks are a first active-set kink (slower convergence, pin cycling, early collapse) and G3/2|G3/2 / E1/2|A2 picking up multipliers. N156 amendment 4 was not restated.
    - At a marginal endpoint, the noise on a just-active multiplier, pg/σ_min, reaches ≈ 2.5e−4, comparable to the 1e−6 relative threshold (≈ 1.5e−4 absolute).
  - **Mechanism:** "load sharing" is the wrong argument. The **envelope bound** is the right one:
    - D5 ≥ D4 for f < f*, with equal value and slope at f*, and dD/df = Σλ_active. So Σ₄λ′ ≤ Σ₄λ_cf − λ5 − κ(f* − f), with κ ≥ 0, and λ̄₄ falls at least λ5/4 below the counterfactual.
    - The static decomposition alone points the other way. The E5/2 gradient projects on the face gaps with −0.29 / −0.25 / −0.09 / −0.02 and on c with +0.45.
    - **Size:** Δk ≈ −0.0135·λ5. "On" needs λ5 ≲ 0.022, while the would-be violation suggests λ5 much larger. So the binds branch is mostly a sign test.
  - **Reviewer's predictions:**
    - H161a: binds 0.83, touches 0.04, stays open 0.09, other 0.04.
    - H161b if binds: below 0.80, on 0.17, above 0.03.
    - If not binding: k 2.00325 ± 0.00015 (drift 0.65, a + b/f² side 0.15, trend side 0.15, constant 0.05).
    - P(void) ≈ 0.7; P(score-eligible) ≈ 0.45.
- **Amendments adopted (all six, before launch, 08:59 UTC):**
  1. **(required) Mechanism replaced by the envelope bound.** Pre-registered consistency checks for the binds branch:
     - (i) λ̄₄ + λ5/4 ≤ λ̄₄_cf + tol, where λ̄₄_cf = 157.5994 (quadratic drift; the trend gives 157.6081), tol = 0.01 + 3·pg/σ_min;
     - (ii) L_obs(0.008) at c₀ ≥ −4.89908 − 1e−5;
     - (iii) **k_tot** = ln((Σ_all face λ/4)/124.493968)/ln(9/8) is reported against the drift law, as the family-level test.
     - "Below" is expected whenever λ5 ≳ 0.022. A failure of (i) or (ii) is reported as an inconsistency (implementation or non-minimum), not as physics.
  2. **(required) "Binds" requires** λ5 ≥ max(1e−6·λ̄₄, 3·pg/σ_min), with lab3's 2e−4, 1.5e−4 and 1e−4 thresholds agreeing; otherwise the outcome is "**indeterminate**".
     - N156 amendment 4 is restated for every gap other than E5/2|T1[J0]: a relative λ in [1e−6, 0.01) there counts as "**other**", and H161b is then unscored.
  3. **Margin projection corrected** to [−0.009, −0.002], with the zero at f* 0.0082–0.0085.
  4. **Sharp secondaries (binds branch):**
     - the four face λ split in the order T1[J0]|A1 > A1|G3/2 > G3/2|E1/2 > E1/2|T2 (from the projection coefficients −0.29 / −0.25 / −0.09 / −0.02);
     - λ_c against the four-gap extrapolation 9.84–10.06 (the direct term is −0.45·λ5, so λ_c is expected below).
  5. **Bin edges use the quadratic drift (2.003244) throughout:**
     - if not binding: a + b/f² side < 2.003143; drift law [2.003143, 2.003459); trend side [2.003459, 2.003738); constant or above ≥ 2.003738;
     - if binds: below < 2.002944; on [2.002944, 2.003544]; above > 2.003544.
  6. **P(void) raised to ≈ 0.7.**
- **My prediction, revised after the review (the original stays above):**
  - H161a: binds 0.80, touches 0.05, stays open 0.10, other 0.05.
  - H161b if binds: below 0.75, on 0.20, above 0.05. The split order holds (0.6).
  - P(score-eligible) ≈ 0.45.
- Launched.
- **Correction to amendment 1 (made at 09:00:18 UTC, ≈ 1 min after launch, before any iterate was readable; arithmetic slip, mine):** λ̄₄_cf is **157.6229** (quadratic drift k 2.003244: 124.493968 × (9/8)^2.003244), not 157.5994. The trend value is **157.6309**, not 157.6081. Check (i) uses 157.6229. The reviewer's "≈ 157.6" agrees.

## N128 result (scored stage `n36_1+_G035_devcm128t210.json`, n8 sha 9c2f0eaa…b9b3; the first rung not ending "bar met"): valid, **certified KKT minimum**. Level at c₀ **−2.091782**: H128 bin **(−2.3, −2.0]**.
- **Predictions:**
  - **My registered "moderate" (−1.30, −1.12] failed.** It was kept on record after the probe made it near-impossible.
  - **The reviewer's modal bin (−2.3, −2.0], 43%: met.** Their projection −2.2 (80% [−2.05, −2.6]) contains the result.
  - Disclosure (amendment 6): levels down to ≈ −2.0 were known feasible from the review's probe. The test is prospective only for the certified minimum and its active set.
- **Ladder:** rungs t120–t200 all ended "bar met", with no voids and no half rungs. Rung t200 was resumed three times across container restarts; it is valid across all segments (≤ 6.8e−5).
  - **t210 (target −2.10):** 104 accepted iterates, trust region collapsed at dev −2.09178899. max|c − c₀| 8.2e−5 (single segment, no restart).
  - "E57 releases 30 [4, 5]" (E1/2|A2, A2|T2[J3]).
- **KKT (lab3, J1, GAP 0.035; 2e−4 and 1.5e−4 agree):** 10 active, **pg 1.30e−7**, λ_c +1.17644, σ_min 0.0456, rank 11. All λ ≥ −4e−8, so it is a KKT minimum.
  - At 1e−4 the fit fails (pg 2.85): several active gaps sit at floor + 1e−4 (pin buffer). Descriptive, as before.

  | Gap | λ |
  |---|---|
  | J0 group (T1[J0]\|A1, A1\|G3/2, G3/2\|E1/2, E1/2\|T2) | **2.147593** each |
  | T1\|E | **30.4408** |
  | E\|T2[J1] | **30.3387** |
  | E\|E5/2 | 0.091139 |
  | E5/2\|T1[J0] | 0.091139 |
  | E1/2\|A2, A2\|T2[J3] | ≈ 0 (−1.5e−8, −3.7e−8; touching) |

  Σλ **69.5522**.
- **Amendment 3 (span class):**
  - The N → J1 span is T1|E + E|T2[J1] = 0.0351 + 0.0351 = **0.0702 = 2·floor + 2e−4**: the "N-span wall" geometry the reviewer projected (Δ_N ≈ 0.070).
  - Both span gaps bind strongly (λ ≈ 30), so this is a certified minimum on the wall, not a crawl. The registered class's "in-band |λ| < 1e−3" condition has no in-band gap to apply to, so I report the class as **"N-span wall (both span gaps binding)"**.
- **Secondary:**
  - Level at c₀ = −2.0917890 + 1.17644 × 6.04e−6 = **−2.091782**.
  - ω_J −2.4717 / −0.0539 / 1.8545 / 1.9835.
  - Active set: the J0 group, the N-span pair, and the E|E5/2 – E5/2|T1[J0] pair (equal λ 0.0911), plus two touching gaps. That is the J0 group and T1|E as expected, with E|T2[J1] replacing the J2 span as the reviewer projected.
- **Checks:** e49 (GAP 0.035, J1) running, serialised; appended when done.
- **Reading:**
  - J1's − level at gap 0.035, after the J2-group release, has a certified minimum at −2.0918, about twice as deep as N125's stopping point (−1.07).
  - The minimum sits on the geometric wall where the unmatched T1 cluster N and J1 are separated by exactly two floor gaps (E in between), with both gaps carrying large multipliers (≈ 30).
  - So "unbounded" does not apply at fixed gap: the descent ends on the floor geometry. The level is set by the floor (a wall), not by a smooth balance.

## N162 (own idea; prospective, can fail): how does J1's wall-set minimum move with the floor? J1 − at GAP 0.035 → 0.03, from N128's certified minimum (t210), with a pinned descent ladder (N128 design)
- **Why.**
  - N128 found J1's − minimum at 0.035 on a geometric wall. N and J1 are exactly two floor gaps apart (T1|E and E|T2[J1], λ ≈ 30.4 / 30.3), with the J0 group (λ 2.148 each) and the E|E5/2–E5/2|T1[J0] pair (0.091 each) also active; Σλ 69.552.
  - By the envelope theorem dL/dg = Σλ_active, so lowering the floor must lower the level by ≈ Σλ·Δg at first order. The second-order term (how fast the multipliers grow as the wall moves) is the open question.
  - It says whether J1's − level deepens like a fixed-wall force or with the f^−1 / f^−2 growth seen in the J0/J2 faces.
- **Run:** ladder `k2/n162_ladder_frozen.sh` (sha 64a238551b312771a0e338cb7caa37569c4315ed9714b4db24cbb7dccbdea026).
  - It is N128's RESUME3 launcher with GAP 0.03, log `n162_ladder.log`, start `n8_n36_1+_G035_devcm128t210_14.json` (sha 9c2f0eaa…b9b3; feasible: all gaps ≥ 0.035), prevmag 2.0918, rungs DTARGET −2.20, −2.30, …, −3.00 (suffix `_G003_devcm162t<NNN>`), pin 0.11176961, e57, MAXIT 400, checkpointing wrapper.
  - The ladder stops at the first rung not ending "bar met"; that rung is scored.
  - On a void: a half rung (target −(prevmag + 0.05)), then the voided rung is retried (`…b`). A second void is final, and the deepest valid level is reported as an upper bound (N128 amendment 4).
  - After a container restart, the void check is done by hand across segments.
- **H162a (structural): does the wall face persist?** At the scored endpoint (lab3, J1, GAP 0.03; thresholds 2e−4 and 1.5e−4):
  - "**wall persists**": T1|E and E|T2[J1] both active with λ ≥ 1, their span ≤ 2·floor + 2e−4, and the J0 group active.
  - "**wall face changed**": otherwise, with the new active set reported by label.
- **H162b (primary, if a certified KKT minimum with the wall persisting): level at c₀, L(0.03) = dev + λ_c(c₀ − c).** References from Σλ(0.035) = 69.552 by trapezoid over Δg = 0.005:

  | Reference | L(0.03) |
  |---|---|
  | Constant multipliers (first-order envelope) | **−2.4396** |
  | Σλ ∝ f^−1 | **−2.4685** |
  | Σλ ∝ f^−2 | **−2.5023** |

  - **Bins:** "**flat or slower**" > −2.454; "**≈ f^−1**" (−2.485, −2.454]; "**≈ f^−2**" (−2.520, −2.485]; "**faster than f^−2**" ≤ −2.520. Graded within ±0.004 of an edge.
  - A level above −2.4396 + 0.004 (shallower than the first-order envelope) would contradict the envelope bound (D convex in the floor along a fixed face is not guaranteed, but a shallower level means the face changed or the result is a non-minimum). It is reported as an inconsistency.
- **Secondary:** per-group λ at 0.03 and local exponents vs 0.035 (wall pair, J0 group, E|E5/2 pair); Σλ; λ_c; the N-span; ω_J; e57 releases; e49 at GAP 0.03.
- **Rules as N128:** void if max|c − c₀| > 1e−3 within a rung; certificate pg < 1e−6 and λ ≥ −1e−6; a crawl stop (maxit, or collapse with pg > 1e−5) is reported as an upper bound.
- **My prediction:** wall persists 0.75. If so: ≈ f^−1 0.35, ≈ f^−2 0.30, flat or slower 0.15, faster 0.10, uncertified or void 0.10. Point estimate L(0.03) ≈ −2.48 ± 0.03.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm162*` outputs exist.
- **N128 checks (completes the N128 result):** e49 (`n128_verify.json`, J1, GAP 0.035, CMIN 0.06, serialised; n42.json restored and verified identical) checks_ok True; retract_move 5.0e−15; min_gap 0.0350000; dev −2.09178899; eig vs e38 c3 3.3e−9; track_ok and band_ok True. The N128 certificate stands.
- **Review of N162 (fresh reviewer, read-only): go with amendments (1 and 2 required, 3–5 recommended).**
  - **Launcher:** sha and frozen shas verified. The diff against n128_resume3.sh is only labels, the log, the start, prevmag, GAP, the rungs and the suffix. st/dc/dv propagate (`read` runs in the current shell), and the void branch is correct.
    - On a crash, dc is empty and the ladder ends with an empty status, so it must be checked by hand.
  - **Start:** feasible at 0.03 (min gap 0.035; nothing within 2e−4; pg 3.44, so there is a real descent direction). No `*devcm162*` outputs or stale checkpoints exist.
  - **Arithmetic:** the trapezoid references check out (constant −2.43954). Exact power-law integrals give constant −2.4395, f^−1 −2.4670, f^−2 −2.4975 and f^−3 −2.531.
    - The trapezoid overstates f^−2 by 0.0048, which is more than the grading band.
    - My −2.520 edge was underived.
  - **Envelope sign is right** (dL/dg = +Σλ; λ_c does not enter dL/dg).
  - **But "shallower than first order ⇒ inconsistency" is wrong.** Along a branch, ΔL = −∫Σλ dg, so a shallower level only means Σλ fell. The J0 group's λ fell 26 → 3.47 → 2.15 along t190–t210, and convexity would make first order a lower bound, not an upper one.
  - **Wall-pair scaling, measured on N128 rungs t120–t180:** the path slope fits span^−1.94, extrapolating to 27 at span 0.0702 (λ_wall 30.4). So the wall force is ≈ f^−2.
    - The reviewer's model: L ≈ −2.48 to −2.50, or ≈ −2.47 if the J0 group keeps falling.
  - **Face:** the gap ordering cannot change, so there is no swap. The main risk is the J0 group releasing, which H162a would count as "face changed".
    - **Knife-edge:** t210's span already exceeds 2·floor + 2e−4 by 1.4e−8.
  - **Void risk ≈ 5–8%.** Runtime: wall rungs take hours (t210 took 3.3 h), so expect 10–20 h, with likely ≥ 1 restart.
  - **Reviewer's predictions:** wall persists 0.85; ≈ f^−1 0.36, ≈ f^−2 0.34, faster 0.06, flat or slower 0.07, uncertified, void or face-changed 0.17. Point estimate −2.488 ± 0.02. P(certified) ≈ 0.75.
- **Amendments adopted (all five, before launch, 09:17 UTC):**
  1. **(required) Span test tolerance:** span ≤ 2·floor + 2e−4 + 1e−6.
  2. **(required) The "inconsistency" label is withdrawn.** L > −2.4355 is the ordinary class "**slower than constant (Σλ decreasing)**", reported with the face.
  3. **Exact power-law integrals and derived edges:**
     - "slower than constant" > −2.4355;
     - "≈ constant" (−2.4533, −2.4355];
     - "**≈ f^−1**" (−2.4823, −2.4533];
     - "**≈ f^−2**" (−2.514, −2.4823];
     - "**faster than f^−2**" ≤ −2.514 (the f^−2 / f^−3 midpoint).
     - Graded within ±0.004 of an edge. The trapezoid values are kept above for the record; the exact edges govern.
  4. **H162b is scored whenever the wall pair persists** (both λ ≥ 1 and the span test), whatever the J0 group does. The J0 group's status (bound, released, λ) is a secondary.
  5. **Two-ended check:** ΔL is compared with −½(Σλ₀.₀₃₅ + Σλ₀.₀₃)·Δg. A residual > 0.01 flags a branch jump. e49 runs with an explicit n42.json backup and restore, serialised, as before.
- **My prediction, revised after the review (the original stays above):** wall persists 0.85; ≈ f^−2 0.40, ≈ f^−1 0.35, ≈ constant 0.05, slower 0.02, faster 0.05, other 0.13. Point estimate −2.485 ± 0.02.
- Launched.

## N160 H160 result (first run `n36_2+_G0151_devcm160`, 800 accepted rows, maxit, max|c − c₀| 1.9e−5, valid; H160b follows after the registered polishing, pg 1.02e−5 → `…160p` running): **H160 "flat or mixed" (unscored)**
- **Span trend** (J0 span S − 4g per accepted row of the first run; the n8 hist holds 800 accepted rows, with the start not stored as a row, so row 200 is the 200th accepted iterate; a one-row offset is immaterial):
  - row 200 **1.4815e−3** → end **1.4580e−3**: 200 → end = **−2.35e−5** (meets "closing", ≤ −1e−5);
  - end − value 200 rows earlier = **−7.7e−6** (misses "closing" by 2.3e−6).
  - So per amendment 2 the class is **flat or mixed**, read descriptively (amendment 5) as "**g_b ≈ 0.0151 within a few e−5**".
- **Descriptive:** the closure is slow and very steady: −3.9e−6 per 100 rows, constant within ±1e−7 from row 200 to 800 (1.4815 / 1.4776 / 1.4735 / 1.4696 / 1.4657 / 1.4618 / 1.4580e−3). It is a genuine slow closing, below the registered resolution of the late-window rule.
  - The early transient rose 1.357e−3 → 1.485e−3 by row ≈ 100, during the J2 closure, as the review described.
- **Guards (amendment 4):** J2 excess ≤ 3.0003e−4 from row 200 on (pinned); n_pinned 4–7 over rows 200–800.
- **Predictions on H160:**
  - Mine, revised (closing 0.40, flat or mixed 0.25), failed: the modal call missed.
  - The reviewer's (opening 0.40 modal) failed too. Their flat or mixed was 0.30, and their prediction that the null sits at 0.01509–0.01513, so the late rule would hit its threshold, was borne out.
- **Rate comparison (descriptive, post hoc; the states differ in excess level, and rates are trust-radius-limited):** last-200 rates per row are N159 (0.015) ≈ +2.3e−7 (100-window), N160 (0.0151) **−3.9e−8**, N157p (0.01525) −2.1e−7.
  - Linear interpolation puts the zero of the drift at **g ≈ 0.01509**, just below 0.0151.
  - With N157, this puts the bound face's stability limit on this path at 0.0150–0.0151, as the polynomial fits (0.01496–0.01502, overshoot-corrected 0.01505–0.0151) said. It disfavours the power-law (0.01516) and β = ½ (0.01531) fits.
  - This reading is descriptive: the registered rule did not resolve it.

## N162 result (scored rung `n36_1+_G003_devcm162t250.json`, n8 sha abf74056…c7a; the first rung not ending "bar met"): valid, **certified KKT minimum**, wall persists. Level at c₀ **−2.496958**: H162b **"≈ f^−2"** (0.015 inside the −2.4823 edge; not graded)
- **Predictions:**
  - Mine, revised (≈ f^−2 0.40 modal; point −2.485 ± 0.02): **met** (point −0.6σ).
  - My original (≈ f^−1 0.35 modal; −2.48 ± 0.03): the modal bin **failed**; the point estimate is consistent (−0.6σ).
  - The reviewer's (≈ f^−1 0.36, ≈ f^−2 0.34; point −2.488 ± 0.02): the modal bin **failed** narrowly; the point estimate is consistent (−0.4σ). Their measured wall scaling (span^−1.94) is what the result shows.
- **Ladder:** t220, t230 and t240 all ended "bar met" (5–6 min each, maxdc ≤ 1.44e−4, no voids). **t250** (target −2.50): 74 accepted iterates, trust region collapsed at dev −2.49696220. max|c − c₀| 9.8e−5. No e57 releases. No container restart.
- **KKT (lab3, J1, GAP 0.03; 2e−4 and 1.5e−4 agree):** 8 active, **pg 2.04e−7**, λ_c +1.40548, σ_min 0.0445, rank 9. All λ > 0, so it is a KKT minimum. At 1e−4 the fit fails (pin buffer), descriptive as before.

  | Gap(s) | λ |
  |---|---|
  | T1\|E / E\|T2[J1] (wall pair) | **42.1254 / 42.1113** |
  | J0 group | **2.541877** each (T1[J0]\|A1 at floor + 8.6e−5) |
  | E\|E5/2 and E5/2\|T1[J0] | 0.049854 each |

  - E1/2|A2 and A2|T2[J3], which were touching at 0.035, are now off the floor (0.0333 and 0.0381).
  - Σλ **94.5039**.
- **H162a: wall persists.** Both wall gaps are active with λ ≥ 1. Their span is 0.0301000 + 0.0301000 = 0.0602000 ≤ 2·floor + 2e−4 + 1e−6. The J0 group is still bound (secondary, amendment 4).
- **Level at c₀** = −2.4969622 + 1.40548 × 2.67e−6 = **−2.496958**. Against the exact references: constant −2.4395, f^−1 −2.4670, **f^−2 −2.4975** (+5e−4), f^−3 −2.531.
- **Two-ended check (amendment 5):** ΔL = −0.405176, against −½(69.552 + 94.504) × 0.005 = −0.410140. The residual is +0.0050 < 0.01, so there is no branch jump.
- **Local exponents (0.035 → 0.03):**
  - Σλ **1.99**: Σλ ∝ f^−2;
  - wall pair 2.12;
  - J0 group 1.09;
  - E pair −3.91 (releasing);
  - λ_c 1.17644 → 1.40548.
- **Checks:** e49 (J1, GAP 0.03) running, serialised; appended when done.
- **Reading:**
  - J1's wall-set − minimum deepens by 0.405 for a 0.005 floor drop, and the total multiplier scales as f^−1.99. The wall pair, which carries 89% of Σλ, scales as f^−2.1.
  - So the J1 − level on this face follows the same f^−2 force law as the J0 face (where k → 2 from above), although here the active structure is a two-gap geometric wall (N and J1 two floor gaps apart) rather than J0's four-gap face.
  - One step; whether the exponent drifts toward 2 as J0's does needs a further step.

## N163 (own idea; prospective, can fail): does J1's wall-set force stay f^−2 one step further? J1 − at GAP 0.03 → 0.025, from N162's certified minimum (t250), with the N128-design ladder
- **Why.** N162 gave Σλ ∝ f^−1.99 over 0.035 → 0.03, but the parts differ: the wall pair goes as f^−2.12, the J0 group as f^−1.09, and the E|E5/2 pair is releasing (−3.9). As the wall's share grows (89% at 0.03), Σλ's exponent should move toward the wall's. A second step tests whether J1's − level keeps an f^−2 force law, as J0's face does (k → 2), or drifts.
- **Run:** ladder `k2/n163_ladder_frozen.sh` (sha a6a1cdb0729ad14777f00d7d741b567177a58a839dcd22cfe7e1f1282bf811dd). It is N162's launcher with GAP 0.025, log `n163_ladder.log`, start `n8_n36_1+_G003_devcm162t250_14.json` (sha abf74056…c7a; feasible: all gaps ≥ 0.03), prevmag 2.497, rungs −2.60 … −3.40 (suffix `_G0025_devcm163t<NNN>`). Void handling, stopping rule, pin, e57, MAXIT 400 and the checkpointing wrapper are as N128 and N162. After a restart, the void check is done by hand.
- **H163a (structural):** as N162 with its amendments 1 and 4. The wall persists if T1|E and E|T2[J1] are both active with λ ≥ 1 and span ≤ 2·floor + 2e−4 + 1e−6; the J0 group's status is a secondary.
- **H163b (primary, certified minimum with the wall): k_Σ** = ln(Σλ(0.025)/94.5039)/ln(1.2).
  - "**slowing**" < 1.90; "**≈ f^−2**" [1.90, 2.10); "**steepening**" ≥ 2.10. Graded within ±0.03 of an edge.
- **H163c (level at c₀, exact power-law references from Σλ(0.03) = 94.504):**

  | Σλ law | L(0.025) |
  |---|---|
  | Constant | −2.9695 |
  | f^−1 | −3.0139 |
  | f^−2 | **−3.0640** |
  | f^−3 | −3.1207 |

  - Bins at the midpoints: −2.9917 / −3.0389 / −3.0923. L moves only ≈ 0.0054 per 0.1 in exponent, so H163b is the sharp test.
- **Checks:** the two-ended envelope check (ΔL vs −½(Σλ₀.₀₃ + Σλ₀.₀₂₅)·Δg, residual > 0.01 flags a branch jump); per-group λ and local exponents (wall pair, J0 group, E pair); λ_c; e49 at GAP 0.025.
- **My prediction:** wall persists 0.85. k_Σ **2.05 ± 0.07** (≈ f^−2 0.60, steepening 0.30, slowing 0.10). L ≈ −3.066 ± 0.01. P(certified) ≈ 0.75.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm163*` outputs exist.

## N159 result (scored endpoint `n36_2+_G015_devcm159p.json`, n8 sha 9dec3c1f…aa36; e57 via `ckpt_run.py`, no restart): valid, uncertified (pg 4.5e−5). **H159a: released. H159b: same branch. H159c: same basin** (descriptive)
- **Runs:**
  - First run: 800 iterates, maxit, max|c − c₀| 1.92e−5, pg 4.3e−5. That triggered the registered polishing.
  - Polishing `…159p`: 800 iterates, maxit, max|c − c₀| 1.90e−5. dev −0.26246894.
- **Span (first run plus polishing, amendment 5):** S − 4g 2.41e−3 (start) → 2.36e−3 (row 8) → 2.62e−3 (200) → 2.78e−3 (800, end of first run) → **3.04e−3** (end).
  - Last-50 minimum 3.02e−3 > 8e−4. End − 100 earlier **+3.4e−5** (≥ 1e−5); end − 200 earlier +7.6e−5. **Opening, and accelerating:** per 200 rows +2.6 / +3.2 / +3.6 / +3.4 / +3.0 / +4.6 / +5.0 / +7.5e−5.
- **KKT (lab3, GAP 0.015; 2e−4 and 1.5e−4 agree):** 6 active, pg 4.49e−5, λ_c −2.82928, σ_min 0.0101.
  - J2 group 2.01612 (± 5e−7); T1|E 0.19378.
  - **J0 group:**

    | Gap | Position | λ |
    |---|---|---|
    | A1\|G3/2 | 0.015104 (floor) | −1.4e−8 |
    | G3/2\|E1/2 | 0.0151115 (floor) | −9.0e−9 |
    | T1[J0]\|A1 | **0.0155134** (+5.1e−4) | off the floor |
    | E1/2\|T2 | **0.0173129** (+2.3e−3) | off the floor |

  - So "released": the J0 gaps still on the floor have |λ| < 1e−4.
- **H159b: same branch.** The same two J0 gaps open as in N142 and N155, both > 2e−4 off the floor, while the other two stay on it.
- **H159c:** dev_corr = −0.26246894 − (−2.82928)(1.897e−5) = **−0.2624153**, against N155's −0.2624233. |Δ| = 8.0e−6 < 5e−5, so "**same basin**". Both endpoints are unconverged, so this is descriptive. J2-group λ 2.01612 (N155 2.03892).
- **Predictions:**
  - Mine, revised (released 0.60, same branch 0.50 overall, same basin 0.35 overall): **met** on all three.
  - The reviewer's (released 0.65; same branch 0.85 given release; same basin 0.6): **met**.
- **Interpretation (amendments 2 and 3):** N159 released and N157 indeterminate, so g_b is not located further by this pair. N159 gives **path-independence evidence**:
  - Four paths to 0.015 (N136, N142, N155 and now N159 from the nearest certified bound point N153) all release.
  - Three of them open the same two J0 gaps, and the two read here end in the same basin within 8e−6.
  - Starting from the bound branch nearest the transition, no hysteresis was seen. The test could not be sharp toward coexistence within 800 + 800 iterates (amendment 1).
- **With N160's descriptive null (drift zero at g ≈ 0.01509) and N157's closure:** on this path the bound face loses stability at g_b ≈ 0.0150–0.0151, and below it the system goes to one released branch whatever the start. The released excess is large (≥ 3e−3 to 4.8e−3) and still growing, with N159's opening accelerating.
  - Whether that is a first-order jump or a continuous opening with a steep amplitude is not settled. The excess being ≥ 3e−3 within ≈ 1e−4 of g_b argues for the former (N155 amendment 4), with N155's caveat that the released states are unconverged.

## N164 (own idea; prospective, can fail): does the span open just below the descriptive drift null? J2 + 0.0151 → 0.01505, from N160's first-run endpoint, with e57 (checkpointing wrapper)
- **Why.**
  - N160's H160 was "flat or mixed" (unscored). Descriptively, the drift rates of N159 (0.015, opening), N160 (0.0151, slowly closing) and N157p (0.01525, closing) interpolate to a zero at g ≈ 0.01509.
  - If that null is real, 0.01505 lies below it and the span should **open** at ≈ +1e−7 per row (linear interpolation in g). A closing span would put g_b below 0.01505 and contradict the interpolation.
  - This turns N160's descriptive reading into a registered, failable sign test.
- **Run:** chain `k2/n164_chain_frozen.sh` (sha b4ff65081a205e29e125dca08b10e5ebf103da49c3e1728b2da7339a291984e9).
  - It is N160's chain (MAXIT 800) with labels, GAP 0.01505, start, suffix and lab3 gap changed.
  - DTARGET −0.2728 is L − 0.0107, with L ≈ −0.26208 extrapolated linearly from N153 → N157 dev_corr (unreachable).
  - Start `n8_n36_2+_G0151_devcm160_14.json` (sha 9e89ae66…b902; feasible: all gaps ≥ 0.0151, a downward step). The start excess at the new floor is S − 4g ≈ 1.458e−3 + 4 × 5e−5 = **1.658e−3**.
  - Void restart; polishing (MAXIT 800) if 1e−6 ≤ pg ≤ 1e−4.
- **H164 (primary): the span trend, exactly as N160's H160 with N160's amendments 1–3** (accepted rows of the first run or restart; 200 → end and end − 200 rows earlier, both ≥ +1e−5 for "**opening → g_b > 0.01505**", both ≤ −1e−5 for "**closing → g_b < 0.01505**", otherwise "**flat or mixed**").
  - Expected under the interpolation: 200 → end ≈ +6e−5; end − 200 earlier ≈ +2e−5.
- **H164b:** N157's classes at the scored endpoint after polishing, with N159 amendment 5 and N160 amendment 4's guards (J2 excess ≤ 3.1e−4 from row 200; T1[J0]|A1 > 2e−4 off the floor as the released-branch signature).
- **Stated limits:** rates are trust-radius-limited and depend on the current excess level (N159 at ≈ 2.6e−3, N160 at ≈ 1.46e−3, N157 at ≈ 0.8e−3), so the interpolation mixes states. One path. The start is N160's first-run endpoint, not its polished one (`…160p` is still running), for timeliness.
- **My prediction:** opening 0.55, flat or mixed 0.25, closing 0.20. Classes: released 0.35, indeterminate 0.55, other 0.10.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm164*` outputs or checkpoints exist.
- **N162 checks (completes the N162 result):** e49 passed: checks_ok True; track_ok and band_ok True. The N162 certificate stands.
  - Run: `n162_verify.json`, J1, GAP 0.03, CMIN 0.06, serialised; n42.json restored and verified identical.
  - retract_move 0.0; min_gap 0.0300000; dev −2.49696220; eig vs e38 c3 5.8e−9.
- **Review of N163 (fresh reviewer, read-only): go with amendments (1 and 2 required, 3–5 recommended).**
  - Launcher, shas, start (feasible at 0.025: min gap 0.0300, pg 4.20) verified. No `*devcm163*` outputs or checkpoints exist.
  - References and N162 exponents confirmed: Σλ 1.989; wall 2.117 (2.107 / 2.127); J0 1.093; E pair −3.914. Shares at 0.03: wall 89.1%, J0 10.8%, E pair 0.11%.
  - N162's ΔL matches the exact power law at k = 1.989 to 1.8e−4. **So its +0.0050 two-ended residual was trapezoid curvature, not a branch effect.**
  - **Composition:** k_Σ ≈ 0.91·k_wall + 0.09·k_J0. With fixed components, k_Σ = 2.014 (wall share +0.02). An E-pair release changes it by ≤ 0.006.
  - **The material risk is a J0 release:** it would give k_Σ ≈ 1.49, "slowing" by composition, not force law.
  - Face risks are low (T1[J2]|E1/2 ≈ 0.040 at 0.025). Void ≈ 3%. ≈ 1 h.
  - **Reviewer's predictions:**
    - H163a wall persists 0.88; P(certified) 0.80; J0 release ≈ 0.08.
    - H163b ≈ f^−2 0.72 / steepening 0.18 / slowing 0.10; k_Σ 2.02 ± 0.07.
    - L −3.065 ± 0.008.
- **Amendments adopted (all five, before launch, 10:09 UTC):**
  1. **(required) Two-ended check:** ΔL is compared with the exact integral of Σλ₀.₀₃·(g/0.03)^−k_Σ over [0.025, 0.03], using the measured k_Σ. A residual > 0.003 flags a branch jump.
  2. **(required) Composition rule.**
     - H163b is scored as a force law only if all four J0 gaps are still active at 2e−4. Otherwise the class is "**face changed (J0 released)**", and k_Σ and k_W are reported descriptively.
     - Σλ is lab3's 2e−4 "sum" over all active gaps; newly touching gaps are included and reported by label.
     - An E-pair release is allowed and does not affect scoring.
  3. **Co-primary, the wall-pair exponent** k_W = ln(λ̄_W(0.025)/42.1184)/ln(1.2) (N162: 2.117):
     - "**drifting toward 2**" < 2.06;
     - "**steady**" [2.06, 2.18);
     - "**steepening**" ≥ 2.18.
     - Graded within ±0.02.
  4. Exponents are also reported with effective floors, ln(0.0301/0.0251) (≈ +0.007).
  5. **My prediction, revised (the original stays above):** k_Σ **2.02 ± 0.07** (≈ f^−2 0.65, steepening 0.20, slowing 0.15); k_W 2.12 ± 0.06 (steady 0.6, drifting 0.25, steepening 0.15). The original 2.05 assumed a steepening wall.
  - e49 at 0.025 runs serialised after the ladder.
- Launched.
- **Review of N164 (fresh reviewer, read-only): go with amendments (A1 and A2 required).**
  - Chain, shas and start verified. Lab3 at 0.01505 gives a printed min gap of 0.0152 (5e−5 above the new printed floor), so it is feasible. Start excess 1.658e−3; J2 excess at the new floor 4.5e−4, giving an early transient of ≈ +4–5e−5.
  - It is safe to run alongside `…160p`: separate files and checkpoints.
  - An empty `n164_chain.log` exists, created by my monitor's `touch` at 10:09:35 (disclosed; no N164 output).
  - **Rates (last 200 rows):** N159 +2.29e−7 (N159p +3.79e−7); N160 −3.84e−8; N157 −3.84e−7; N157p −2.10e−7.
    - g-only interpolation at 0.01505 gives 200 → end +4.8e−5 to +1.2e−4 and end − 200 +1.6e−5 to +3.9e−5. **The N157p → N160 extrapolation alone gives +1.1e−5 / +3.8e−6, which is flat or mixed.** The zero falls at 0.01508–0.01514.
  - **The rate depends on the excess S, not only on g:**
    - At 0.01525 the closing rate shrinks as S falls.
    - At 0.0151 it is flat in S (|b| ≲ 1e−4).
    - **At 0.015, the late rates of five runs lie on one line in S (2.7 / 3.0 / 3.3 / 4.3 / 6.1e−3 → +2.3 / 3.8 / 3.5 / 9 / 20e−7), extrapolating to zero near S ≈ 2.2e−3. No run at 0.015 has been measured below S ≈ 2.6e−3 after its transient,** so path-independent release at 0.015 is shown only from high excess.
    - Using that line, rate(0.015, S ≈ 1.7e−3) ≈ −2.2e−7, and N164 would close. Using the S-matched N157 → N160 slope gives +7.7e−8, so opening, with end − 200 ≈ 1.5 × threshold. The sign is genuinely uncertain.
  - **Reviewer's predictions:** H164 opening 0.45, flat or mixed 0.30, closing 0.25. Classes: released 0.25, indeterminate 0.65, other 0.10.
- **Amendments adopted (all six, before launch, 10:11 UTC):**
  1. **(A1, required) Reading of "closing" restated:** at S ≈ 1.7e−3, closing means either g_b < 0.01505 or a state-dependent (low-excess, barrier) basin. It does not by itself refute "g_b ≈ 0.01509", since at 0.015 the rate-vs-S line also extrapolates to closing at this excess. **N160 + N164 matrix:**
     - N164 opening → the drift null lies in (0.01505, 0.0151) at S ≈ 1.5–1.7e−3; the polynomial-fit reading is supported.
     - N164 closing → either g_b < 0.01505, or release at 0.015 requires high excess (a barrier), which would favour first order. Follow-up 6 decides.
     - N164 flat or mixed → no reading beyond N160.
  2. **(A2, required) Expected range disclosed** as above. The 0.01509 null mixes S levels (it is not defined independently of S).
  3. **Secondaries:** S at row 200; the late rate per row; the null with the S-matched N157-first-run → N160 slope; N164's within-run rate-vs-S slope; the `…160p` trend at the time of scoring.
  4. **Rows** are taken from the log (accepted rows with T_omega, as N160's H160 result); the difference from the n8 hist is ≈ 4e−8.
  5. **Feasibility wording corrected** (printed min 0.0152, 5e−5 above the floor). The empty log is noted above.
  6. **Follow-up registered as an intent:** if N164 closes, a run at 0.015 from a low-excess start (S ≲ 1.8e−3) tests release at low excess.
- **Correction to the N159 reading (from this review):** "four paths to 0.015 all release" holds only from high excess (S ≳ 2.6e−3 after transients). Path-independence below that is untested. The N159 F98 entry is amended accordingly.
- **My prediction, revised after the review (the original stays above):** opening 0.45, flat or mixed 0.30, closing 0.25.
- Launched.

## N163 result (scored rung `n36_1+_G0025_devcm163t310.json`, n8 sha 8eed9554…b37b): valid, **certified KKT minimum**, wall persists, all four J0 gaps active
- **Headline:** **H163b k_Σ 2.0917: "≈ f^−2", graded** (8e−3 below the 2.10 edge, inside ±0.03). **Co-primary k_W 2.1100: "steady"** (not graded).
- **Predictions:**
  - Mine, revised (k_Σ 2.02 ± 0.07, ≈ f^−2 modal; k_W 2.12 ± 0.06, steady modal): **met** (k_Σ +1.0σ, graded; k_W −0.2σ).
  - The reviewer's (k_Σ 2.02 ± 0.07, ≈ f^−2 0.72): **met** (graded). Their L −3.065 ± 0.008 **missed** (1.6σ deeper).
  - My original (k_Σ 2.05 ± 0.07): met (+0.6σ).
- **Ladder:** t260–t300 all ended "bar met" (6–7 min each, maxdc ≤ 1.57e−4). **t310** (target −3.10): 89 accepted iterates, trust region collapsed at dev −3.07766999. max|c − c₀| 7.5e−5. "E57 releases 3 [7]" (E|E5/2). No restart.
- **KKT (lab3, J1, GAP 0.025; 2e−4 and 1.5e−4 agree):** 9 active, **pg 3.43e−7**, λ_c +1.73279, σ_min 0.0389, rank 10. All λ ≥ 0, so it is a KKT minimum.

  | Gap(s) | λ |
  |---|---|
  | Wall pair T1\|E / E\|T2[J1] | **61.6104 / 62.1485** |
  | J0 group (all four active) | **3.655219** each |
  | T1[J2]\|E1/2, E1/2\|A2, E5/2\|T1[J0] | 1.7e−7, 4.7e−8, 8.5e−8 (touching, newly at the floor; included in Σλ per amendment 2) |

  - E|E5/2 released (0.184 off the floor); the E-pair release is allowed.
  - Σλ **138.3797**. Shares: wall 89.4%, J0 10.6%.
- **H163a: wall persists.** Span 0.0250000 + 0.0251000 = 0.0501 ≤ 2·floor + 2e−4 + 1e−6. All four J0 gaps are active, so the composition rule is met and H163b is scored.
- **Exponents (0.03 → 0.025, ln 1.2):**
  - k_Σ **2.0917**;
  - k_W **2.1100** (N162 2.117);
  - k_J0 **1.992** (N162 1.093);
  - with effective floors (amendment 4) k_Σ 2.0993, k_W 2.1177.
- **H163c:** level at c₀ = −3.0776700 + 1.73279 × 2.419e−5 = **−3.077628**. That is in the "≈ f^−2" L bin (−3.0923, −3.0389], but 0.0136 deeper than the f^−2 reference −3.0640.
- **Two-ended check (amendment 1): flag fires.** ΔL = −0.580670, against the exact integral at k_Σ 2.0917 of −0.571935. The residual is **−0.0087**, beyond the 0.003 threshold. Under the registered rule this flags a possible branch jump.
  - **Descriptive decomposition (post hoc):** at 0.03 both wall gaps sat at the pin buffer (floor + 1e−4). At 0.025, **T1|E sits exactly on the floor** (0.0250000), so its effective floor dropped by 0.0051, not 0.005. At λ ≈ 62 that adds ≈ −0.0062.
  - The remaining ≈ −0.0026 is within 0.003, plus the E|E5/2 release (negligible λ at release).
  - So the flag is mostly pin-buffer bookkeeping, not evidence of a different branch. That reading is post hoc and recorded as such; the registered flag stands.
- **Checks:** e49 (J1, GAP 0.025) running, serialised; appended when done.
- **Reading:**
  - Over two steps (0.035 → 0.03 → 0.025), J1's wall-set − minimum has Σλ exponents 1.99 and 2.09, and a steady wall-pair exponent of 2.12 and 2.11. The force law at the wall is ≈ f^−2.1, steady, not drifting toward 2 over this range.
  - The J0 group's exponent jumped from 1.09 to 1.99 as the E|E5/2 pair released.

## N165 (own idea; prospective, can fail): is J1's wall force exponent steady at ≈ 2.11, or drifting? J1 − at GAP 0.025 → 0.02, from N163's certified minimum (t310), with the N128-design ladder
- **Why.** The wall-pair exponent was 2.117 and then 2.110 over two steps. J0's exponent drifts toward 2 from above at an accelerating rate. A third J1 point separates "steady ≈ 2.11" from a drift toward 2 or a steepening. It is cheap (≈ 1 h).
- **Run:** ladder `k2/n165_ladder_frozen.sh` (sha 80b7d4402ecc7b1d4b36b695ec0451d25f3ccb72152d746ecf7f57269c8fe809). It is N163's launcher with GAP 0.02, log `n165_ladder.log`, start `n8_n36_1+_G0025_devcm163t310_14.json` (sha 8eed9554…b37b; feasible: all gaps ≥ 0.025), prevmag 3.0777, rungs −3.20 … −4.20 (suffix `_G002_devcm165t<NNN>`). Everything else as N163; hand void check after any restart.
- **H165a (structural):** as N163 (wall persists if both wall gaps are active with λ ≥ 1 and span ≤ 2·floor + 2e−4 + 1e−6). Composition rule as N163 amendment 2: H165b is scored as a force law only if all four J0 gaps are active at 2e−4. Newly touching gaps (T1[J2]|E1/2, E1/2|A2 and E5/2|T1[J0] already touch at 0.025) are included in Σλ and reported by label. **A newly binding gap with λ ≥ 1** is reported as "face extended" and H165b is still scored on the wall pair.
- **H165b (primary): k_W** = ln(λ̄_W(0.02)/61.8794)/ln(1.25):
  - "**drifting toward 2**" < 2.06;
  - "**steady**" [2.06, 2.16);
  - "**steepening**" ≥ 2.16.
  - Graded within ±0.02. Effective-floor exponents are also reported.
- **H165c: k_Σ** = ln(Σλ(0.02)/138.3797)/ln(1.25), bins as N163 ("slowing" < 1.90; "≈ f^−2" [1.90, 2.10); "steepening" ≥ 2.10; graded ±0.03).
  - Level references (exact, from Σλ(0.025)): k 2.0 **−3.9425**; 2.1 −3.9526; 2.2 −3.9628; k 1 −3.8496; k 3 −4.0506.
- **Two-ended check (lesson from N163):** per active gap, ΔL_i = −∫λ_i dg_i over that gap's own effective-floor change (power law per gap between its endpoint λ). Gaps active at only one end are counted with zero λ at the other. ΔL is compared with ΣΔL_i; a residual > 0.003 flags a branch jump.
- **Secondary:** per-group λ and exponents; shares; λ_c; e57 releases; e49 at GAP 0.02.
- **My prediction:** wall persists 0.85. k_W **2.11 ± 0.05** (steady 0.65, drifting 0.20, steepening 0.15). k_Σ 2.10 ± 0.07. L ≈ −3.955 ± 0.015.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm165*` outputs exist.
- **N163 checks (completes the N163 result):** e49 passed: checks_ok True; track_ok and band_ok True. The N163 certificate stands.
  - Run: `n163_verify.json`, J1, GAP 0.025, CMIN 0.06, serialised; n42.json restored and verified identical.
  - retract_move 4.5e−14; min_gap 0.0250000; dev −3.07766999; eig vs e38 c3 1.6e−8.
- **Review of N165 (fresh reviewer, read-only): go with amendments (1–3 required, 4–6 recommended).**
  - Launcher, shas, start (feasible at 0.02: min gap 0.025, pg 5.29) and rung coverage verified (t400 expected to be scored). No `*devcm165*` outputs or checkpoints exist.
  - References and N163 exponents confirmed.
  - **The registered per-gap two-ended method does not close N163.** Per-gap power laws on exact gap values give ΣΔL_i −0.57639, so the residual is **−0.0043 > 0.003**: the N165 check would have fired on N163. My N163 decomposition does not reproduce: bookkeeping removes −0.0045, not −0.0062.
    - Calibration: N162 closes to −1.4e−4. Per-gap trapezoids give +0.0048 (N162) and +0.0062 (N163), so the true ΔL lies between the per-gap power-law and trapezoid values.
    - The method is also ill-posed for gaps touching at one end: the fitted exponent reaches ≈ 73, and the trapezoid differs by 0.0045.
  - **N163's "effective-floor" k_W 2.1177 had the correction in the wrong direction.** On the true wall span (0.0602 → 0.0501) k_W is **2.095**, and N162 is 2.124 on the same basis. So the span-effective series drifts −0.03 per step, projecting ≈ 2.065 at the 2.06 edge.
    - The pin state at 0.02 alone rescales nominal k_W by ±0.02–0.03. Per-gap wall exponents diverge: T1|E 2.114 → 2.048, E|T2[J1] 2.134 → 2.143.
  - **Face at 0.02:** E5/2|T1[J0] is releasing (λ 0.091 → 0.050 → 8.5e−8). T1[J2]|E1/2 and E1/2|A2 fell faster than the floor and may bind. Neither is adjacent to the wall or the J0 group, so the effect on k_W is small, but the effect on k_Σ is large (+X/45 for a new λ X). The J0 release risk is ≈ 4%.
  - **Reviewer's predictions:** wall persists 0.92; certified 0.80. Effective k_W 2.08 ± 0.04; nominal k_W 2.085 ± 0.045 (steady 0.60, drifting 0.30, steepening 0.10). k_Σ 2.10 ± 0.05; L −3.955 ± 0.012. A new gap binds with λ > 0: 0.5 (λ ≥ 1: 0.2). E5/2|T1[J0] releases: 0.6.
- **Amendments adopted (all six, before launch, 11:25 UTC):**
  1. **(required) Two-ended check:**
     - ΔL is flagged only if it falls outside the per-gap [power-law, trapezoid] bracket widened by 0.003 at each end.
     - Gaps with λ < 1e−3 at either end use a trapezoid over their own floor change.
     - Disclosed: N163 fails the per-gap power-law rule at 0.003 (residual −0.0043) but lies inside the bracket.
  2. **(required) Primary is the span-effective k_W:** k_W,eff = ln(λ̄_W(0.02)/61.8794)/ln(0.0501000/span₀.₀₂), with span₀.₀₂ = T1|E + E|T2[J1] at the endpoint.
     - Bins unchanged in value: "drifting toward 2" < 2.06; "steady" [2.06, 2.16); "steepening" ≥ 2.16; graded ±0.02.
     - Nominal k_W is reported too. Prior series: span-effective **2.124 / 2.095**; nominal 2.117 / 2.110.
     - The "steady ≈ 2.11" framing in the Why is withdrawn: on the span basis the exponent may be drifting.
  3. **(required) N163 record corrected** (below).
  4. **H165c** is scored as a force law only if no newly binding gap has λ ≥ 0.5; otherwise k_Σ is also reported without the new gaps. The fixed-composition prediction (2.097) sits inside the graded zone at 2.10.
  5. Per-gap wall exponents, the pin state of each wall and J0 gap, and the touching gaps' λ are reported.
  6. e49 at 0.02 runs serialised after the ladder, with the n42.json backup and restore.
- **Correction to the N163 result (from this review; mine):**
  - (i) The effective-floor k_W was computed with the correction in the wrong direction. On the true wall span (0.0602 → 0.0501), **k_W,eff = 2.095** (not 2.1177), and N162's is 2.124. The reading "steady, not drifting toward 2" is withdrawn: on the span basis the series drifts −0.03 per step, while the nominal series (2.117 / 2.110) looks steady.
  - (ii) The post hoc decomposition of the −0.0087 residual is withdrawn. Per-gap power-law bookkeeping removes −0.0045, leaving **−0.0043**. ΔL lies inside the per-gap [power-law, trapezoid] bracket.
  - (iii) e49 passed (recorded above). The N163 F98 entry is amended.
- **My prediction, revised after the review (the original stays above):** span-effective k_W **2.075 ± 0.04** (drifting 0.40, steady 0.55, steepening 0.05). k_Σ 2.10 ± 0.06. L −3.955 ± 0.012.
- Launched.
- **N160 H160b (completes N160; scored endpoint `n36_2+_G0151_devcm160p.json`, n8 sha 7ec52931…0f28; polishing 800 iterates, maxit, max|c − c₀| 1.87e−5): indeterminate.**
  - pg 9.98e−6 (marginal). But E1/2|T2 is still 1.0e−3 above the other J0 gaps (0.0162187 vs 0.0152), so the face is incomplete and not bound or weak.
  - S − 4g = 1.419e−3 > 8e−4, but the span is closing, so not released.
  - **KKT (lab3, GAP 0.0151):** 7 active; λ_c −2.80831; σ_min 0.00977. J2 group 1.97152; T1|E 0.19432. The three floored J0 gaps have λ 9e−8 to 3e−7 (not λ_J0).
  - **Span across both segments:** 1.4815e−3 (row 200) → 1.4580e−3 (800) → **1.4190e−3** (1600). Closing steadily at ≈ −4.6e−8 per row throughout polishing (−5.0e−6 over the last 100). No reopening in 1400 rows.
  - **dev_corr** = −0.2618504 − (−2.80831)(1.869e−5) = **−0.2617980**. That is within 1.9e−5 of the linear bound-branch extrapolation L ≈ −0.261779 used for DTARGET.
  - J2 excess pinned at 3.0e−4. The `…160p` trend at N164's scoring will be this closing.
  - Predictions on classes: mine (indeterminate 0.60) met; the reviewer's (indeterminate 0.62) met.

## N166 (own idea; prospective, sharp in both directions, can fail): bistability at 0.015? J2 + 0.0151 → 0.015, from N160p's low-excess endpoint, with e57 (checkpointing wrapper)
- **Why (the N164 review's follow-up 6, brought forward).**
  - Every run that released at 0.015 (N136, N142, N155, N159) did so from high excess (S ≳ 2.6e−3 after transients). The late rates there fall linearly with S toward zero near **S ≈ 2.2e−3**.
  - From a low-excess start the outcome is untested:
    - **closing** at 0.015 from S ≈ 1.9e−3, while high-excess runs open at the same gap, would show two attractors at one gap: **bistability, the first-order signature** this line of runs has been after;
    - **opening** would show release from low excess too, with no barrier, which favours a single attractor.
  - Unlike N159 (from the bound point N153, which had a high start excess, 2.4e−3), this start is N160p: J0 span excess 1.419e−3 at 0.0151, still closing.
- **Run:** chain `k2/n166_chain_frozen.sh` (sha fb300df7538367b13f30b770ed07e4e9133b8a22dba9e2f5f159d13ff67851df). It is N159's chain (GAP 0.015, DTARGET −0.2732 as N155 and N159, MAXIT 800, void restart, polishing if 1e−6 ≤ pg ≤ 1e−4) with labels, start and suffix changed.
  - Start `n8_n36_2+_G0151_devcm160p_14.json` (sha 7ec52931…0f28; feasible: all gaps ≥ 0.0152). Suffix `_G015_devcm166`.
  - **Start excess at 0.015:** S − 4g = 1.419e−3 + 4 × 1e−4 = **1.819e−3**. The J2 excess at the new floor is 6.0e−4, so expect an early transient of ≈ +1e−4 (scaled from N160), giving S ≈ 1.9e−3 by row ≈ 100.
- **H166 (primary): the span trend, exactly as N160's H160 with N160's amendments 1–3** (log rows of the first run or restart; 200 → end and end − 200 rows earlier, both ≥ +1e−5 → "**opening**", both ≤ −1e−5 → "**closing**", otherwise "**flat or mixed**").
- **Interpretation (stated now):**
  - **Closing:** two attractors at 0.015 (bistability, first-order signature): a bound-side basin at low excess and the released branch at high excess (N155/N159). It is reported with the closure rate and whether it stalls above the bound baseline (≈ 4e−4). If it stalls, the result is reported as a third state, not as bistability.
  - **Opening:** release from low excess, so path-independence extends down to S ≈ 1.9e−3. The low-excess side of the S-line (zero at 2.2e−3) is refuted, and no barrier is seen.
  - **Flat or mixed:** an attractor boundary near S ≈ 1.9e−3 at 0.015 (descriptive).
- **H166b:** N157's classes at the scored endpoint after polishing, with N159 amendment 5 and N160 amendment 4's guards. The released-branch signature (T1[J0]|A1 > 2e−4 off the floor) and dev_corr against N155/N159 are reported.
- **Secondary:** S at row 200; the late rate per row; the within-run rate-vs-S slope; comparison with the S-line (predicted rate at S ≈ 1.9e−3 ≈ −1.9e−7 per row).
- **Stated limits:** one start; finite iterations; trust-radius-limited rates. N164 (0.01505, running) shares the start lineage (N160).
- **My prediction:** opening 0.45, closing 0.35, flat or mixed 0.20. Classes: released 0.25, indeterminate 0.65, other 0.10.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm166*` outputs or checkpoints exist.
- **Review of N166 (fresh reviewer, read-only): go with amendments (1–3 required).**
  - Chain, shas and start verified. Feasible: printed min gap 0.0152; S − 4g 1.819e−3. Expected transient +0.9–1e−4, giving S ≈ 1.91e−3 by row 100. No outputs exist.
  - **"Closing ⇒ bistability" does not follow.** A 600-row closing sign shows only the local descent direction; the run could sit on a slow saddle and turn later (N155 and N159 both dipped, then opened).
    - The released states at 0.015 are themselves uncertified and still drifting, so "two attractors" would rest on zero certified minima.
    - Closure to baseline (≈ 4e−4) needs ≈ −1.5e−3 in 1600 rows, out of reach at observed rates (N157: −6.5e−4 in 1600).
    - Only a complete J0 face (E1/2|T2 back on the floor), or a certified face with λ_J0 > 0, would show a second local minimum. Short of that, closing means a watershed in S, in (1.9e−3, 2.36e−3) with N159: consistent with first order, not shown. dev_corr cannot separate the branches.
  - **N164 interim (0.01505, 766 of 800 rows; seen by the reviewer and by me before N164 is scored, and disclosed):** after a +5e−5 transient, the span opens very slowly (≈ +1.0e−6 per 100 rows). 200 → end +5.7e−6 and the last 200 +2.0e−6, so H164 is likely "flat or mixed".
  - **Trust-radius normalisation:** rate per row divided by the median trust radius is −0.0065 (N160, N160p), +0.005 (N164), +0.007 (N159) and +0.014 (N155). So the drift sign changes between 0.0151 and 0.01505 at S ≈ 1.4–1.7e−3. **The S-line zero at 2.2e−3 is largely an artefact of the trust radius growing with S**; normalised, it extrapolates to ≈ 1.2e−3, below N166's start. N164 opening from 1.7e−3 at a higher gap argues against closing here.
  - **Reviewer's predictions:** opening 0.45, flat or mixed 0.40, closing 0.15 (a trust radius ≈ 2e−6 gives ≈ 1e−8 per row). Classes: released 0.20, indeterminate 0.72, other 0.08. Certified bound face ≤ 0.03.
- **Amendments adopted (all five, before launch, 12:23 UTC):**
  1. **(required) "Closing" split:**
     - (a) "**closing to a bound face**": E1/2|T2 within 2e−4 of the floor, or a certified face (pg ≤ 1e−5, λ_J0 > 0). Only this is read as bistability (a second local minimum).
     - (b) "**closing, slow**": read only as "low-excess descent at 0.015; a watershed in (1.9e−3, 2.36e−3) consistent with a barrier; bistability not shown".
  2. **(required) Persistence:** a closing reading also needs the polishing segment, if it runs, to stay non-opening (end − 200 rows earlier < +1e−5 over the polishing rows); otherwise "**transient closing**". The released states being uncertified is restated in any reading.
  3. **(required) "Flat or mixed"** is a near-null drift with no reading (not an attractor boundary). The trust-radius normalisation and N164's interim are disclosed above.
  4. **Reported:** rate per row divided by the median trust radius (with N160, N164, N159) and the E1/2|T2 position per 100 rows.
  5. **My prediction, revised (the original stays above):** opening 0.40, flat or mixed 0.40, closing 0.20 (to a bound face ≤ 0.03). The S-line's −1.9e−7 per row is dropped as the main expectation.
- Launched.

## N164 result (first run `n36_2+_G01505_devcm164`, 800 accepted rows, maxit, max|c − c₀| 1.88e−5, valid; scored endpoint = the first-run endpoint, see polishing): **H164 "flat or mixed" (unscored). H164b: indeterminate.**
- **Polishing:** registered (pg 2.70e−6 ∈ [1e−6, 1e−4]) and launched as `…164p`. The frozen e57 driver refused it at preflight (a): `a_move` 1.7e−10, `a_dc` 0, so zero iterates ran. This is a driver refusal on an already-stationary start, not an error in our code. The scored endpoint is therefore the first-run endpoint, `n8_n36_2+_G01505_devcm164_14.json` (sha d2c3fd1a…0650).
- **Span trend** (J0 span S − 4g per accepted log row, amendment 4):
  - row 200 **1.70596e−3** → end **1.71200e−3**: 200 → end = **+6.04e−6** (misses "opening", ≥ +1e−5);
  - end − value 200 rows earlier = **+1.99e−6** (misses).
  - So the class is **flat or mixed**: per amendment A1's matrix, **no reading beyond N160**.
- **Descriptive:** after a transient (1.654 → 1.704e−3 by row 100, the J2 closure), the span opens slowly and very steadily, at ≈ +1.0e−6 per 100 rows. Per 100 rows: 1.6544, 1.7043, 1.70596, 1.70693, 1.70786, 1.70894, 1.71002, 1.71098e−3.
  - Late rate **+9.96e−9 per row**. The median trust radius is 1.95e−6, giving a normalised rate of **+0.0051** (N160 −0.0065, N159 +0.007, N155 +0.014).
- **H164b (N157 classes; N159 amendment 5; N160 amendment 4 guards), lab3 at 0.01505:** pg 2.70e−6 (marginal), σ_min 0.00975, rank 8, λ_c −2.816. Class: **indeterminate**.
  - The J0 group is split: A1|G3/2 and G3/2|E1/2 sit at the pin buffer, and T1[J0]|A1 is +6.1e−6 above it. Their multipliers are ≈ −1e−7, so not bound. E1/2|T2 is detached at +1.405e−3.
  - It is not released: the opening is 1.0e−6 per 100 rows, below 1e−5, and T1[J0]|A1 is far below the 2e−4 released signature.
  - J2's group (T1[J2]|E1/2, E1/2|A2, A2|T2[J3]) is bound at λ 1.987, and T1|E is active at 0.195.
  - Guards: the J2 excess stays pinned (3.0e−4). dev −0.2621572; dev_corr −0.2621045 (N160p −0.2617980; N159 −0.2624153).
- **Secondaries (amendment 3):** S at row 200 = 1.706e−3. Within the run the rate barely changes, so the rate-vs-S slope is unresolved. At the time of scoring, `…160p` was closing at ≈ −4.6e−8 per row.
  - **Descriptive interpolation, mixing S levels (A2):** N164 (0.01505, S 1.71e−3, +1.0e−8) and N160 (0.0151, S 1.46e−3, −3.9e−8) give a drift zero at **g ≈ 0.01506**. The drift is near zero over 0.01505–0.0151 at these excesses: a quasi-static band, not a sharp release point.
- **Predictions on H164:** both modal calls failed.
  - Mine (original opening 0.55; revised opening 0.45 / flat 0.30) failed.
  - The reviewer's (opening 0.45 / flat 0.30) failed too.
  - The opening sign was right, but its size was about 10× below the interpolation's expectation (+2e−5 over 200 rows).
- **Predictions on H164b:** indeterminate was modal for both (mine 0.55, reviewer's 0.65): met.

## N167 (own idea; prospective, can fail): does the span open below 0.015 from the low-excess N164 family? J2 + 0.01505 → 0.0149, from N164's endpoint, with e57 (checkpointing wrapper)
- **Why.**
  - N164 (0.01505) and N160 (0.0151) show a quasi-static band, with drift +1.0e−8 and −3.9e−8 per row at S ≈ 1.7 and 1.46e−3. N159 released at 0.015, but only from high excess (S ≳ 2.6e−3).
  - Below the band, the g-slope of the drift (−9.8e−4 per unit g, from N164 and N160, which mix S levels) predicts clear opening at 0.0149, at ≈ +1.6e−7 per row.
  - The reviewer's N164 rate-vs-S line at 0.015 predicts near zero at S ≈ 2.2e−3. Its trust-radius-normalised zero is ≈ 1.2e−3, which predicts opening.
  - So a step 1.5e−4 below N164 separates "release is set by g" (opening) from "release needs high excess or a barrier" (closing or flat). It complements N166 (0.015 from N160p's lower excess).
- **Run:** chain `k2/n167_chain_frozen.sh` (sha f627929855352b2fe37941890b23fa0a6d2fc7a7371e7f541fe21e0ee7d86a5a).
  - It is N164's chain (MAXIT 800) with labels, GAP 0.0149, start, suffix and lab3 gap changed. DTARGET stays −0.2728, unreachable (≈ 0.01 below any measured L).
  - Start `n8_n36_2+_G01505_devcm164_14.json` (sha d2c3fd1a…0650; feasible: lab3 printed min gap 0.01515 ≥ 0.0149, a downward step).
  - Start excess at the new floor: S − 4g ≈ 1.712e−3 + 4 × 1.5e−4 = **2.31e−3**. The J2 excess is ≈ 7.5e−4, so an early transient is expected.
  - Void restart; polishing (MAXIT 800) if 1e−6 ≤ pg ≤ 1e−4. A preflight refusal of polishing, as in N164, leaves the first-run endpoint as the scored one.
- **H167 (primary):** the span trend exactly as H164 (N160's H160 with amendments 1–3 and N164 amendment 4: rows from the log). Both 200 → end and end − 200 earlier ≥ +1e−5 is "**opening**"; both ≤ −1e−5 is "**closing**"; otherwise "**flat or mixed**".
  - Expected under the g-slope: 200 → end ≈ +9e−5; end − 200 ≈ +3e−5.
- **Reading matrix:**
  - Opening → release below 0.015 does not need high excess on this path; the g-slope reading is supported.
  - Closing → a state-dependent (barrier) basin persists 1.5e−4 below the band, against the g-slope; this favours first order.
  - Flat or mixed → the quasi-static band extends to 0.0149; the g-slope is not supported.
- **H167b:** N157's classes at the scored endpoint, with N159 amendment 5 and N160 amendment 4's guards (J2 excess ≤ 3.1e−4 from row 200; T1[J0]|A1 > 2e−4 off the floor as the released-branch signature).
- **Secondaries:** S at row 200; late rate per row and trust-radius-normalised; within-run rate-vs-S; dev_corr vs N159 (−0.2624153, the released basin).
- **Stated limits:** one path; rates are trust-radius-limited; the g-slope comes from two points at different S.
- **My prediction:** opening 0.60, flat or mixed 0.25, closing 0.15. Classes: released 0.45, indeterminate 0.45, other 0.10.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm167*` outputs or checkpoints exist.
- **Review of N167 (fresh reviewer, read-only): go with amendments (1–3 required, 4–6 recommended).**
  - Launcher sha, diff and all five frozen shas verified. Start sha d2c3fd1a…0650 verified.
  - Lab3 at 0.0149 gives min gap 0.01515 and S − 4g = 2.312e−3, so the start is feasible. No `*devcm167*` outputs or checkpoints exist. An empty `n167_chain.log` was created by my monitor's `touch` (disclosed).
  - **The per-row g-slope mostly reflects step size** (N160 6.5e−6 per row, N164 1.7e−6). ΔS/Δpath is steady within runs:
    - N157 / N157p −0.0092 / −0.0068;
    - N160 / N160p −0.0059;
    - N164 +0.0059;
    - released runs at 0.015: +0.011 to +0.021.
  - The linear g-extrapolation (0.041) overshoots every observed value; 0.01–0.02 is likelier.
  - After a ≈ +1.2e−4 transient, S ≈ 2.43e−3, which is N159's band. Both S-lines (per row, zero 2.2e−3; normalised, zero ≈ 1.2e−3) predict opening. **The main risk is step size:** at N164's ≈ 2e−6 per row, end − 200 ≈ 4e−6, "flat or mixed" whatever the sign.
  - The reviewer read N166's interim (48 rows, still in its transient; no reading).
  - **Reviewer's predictions:** H167 opening 0.60 / flat or mixed 0.32 / closing 0.08. H167b (with amendment 3) released 0.35 / indeterminate 0.57 / other 0.08.
- **Amendments adopted (all six, before launch, 12:39 UTC):**
  1. **(required)** "Low-excess" and the claim that N167 separates "set by g" from "needs high excess" are withdrawn. At S ≈ 2.3–2.45e−3 opening is expected under both readings, so **only closing is informative**, as configuration or path dependence relative to N159.
  2. **(required)** "Flat or mixed" means **no reading** (as N164), not "the band extends to 0.0149". ΔS/Δpath over the last 200 rows is reported next to it.
  3. **(required)** H167b's released signature is measured from the **pin buffer (g + 1e−4)**, not the floor. T1[J0]|A1 must be > 2e−4 above the buffer, and the two floored J0 gaps (A1|G3/2, G3/2|E1/2) must lie within 2e−5 of the buffer.
  4. Secondary: ΔS/Δpath, with ±0.003 sign bands, path summed within segments.
  5. After any resume, the windows are also reported with the 50 rows after the resume left out.
  6. **Joint N166/N167 matrix:**
     - both open → release at or below 0.015 from S ≳ 1.9e−3 on both paths;
     - N166 closing with N167 opening → excess or barrier dependence at 0.015;
     - N167 closing → configuration or path dependence relative to N159, whatever N166 does.
- **My prediction, revised after the review (the original stays above):** opening 0.55, flat or mixed 0.33, closing 0.12. Classes: released 0.35, indeterminate 0.55, other 0.10.
- Launched.
- **N167 first launch aborted at preflight (12:39:43 UTC, zero iterates; no data).** e32's preflight (a) requires the start's retraction move to be ≤ 1e−10. N164's endpoint moves **1.67e−10** under retraction, so the run was refused and the chain stopped at "no pg", as designed. The outputs of suffix `_G0149_devcm167` hold no iterates and are not scored.
- **Correction to the N164 result:** the polishing refusal had the same cause: `a_move` is the retraction distance (tolerance 1e−10), not a stationarity test. "Already-stationary start" is withdrawn. The refusal is a 1.7e−10 numerical tolerance miss on the stored endpoint (the U1 and tensor residuals there are 2.4e−14 and 1.2e−14), not an error in our code. The F98 entry is corrected accordingly.
- **Amendment 7 (before relaunch, 12:50 UTC): re-retracted start.** `k2/retract_start.py` (new; sha f0e43fcdcb14741350b5fdf4457d1957a49b112e3310eedfff56d4de8e370339) applies e32's own `retract()` under the driver's module state (E17.GAP 0.01505, CMIN 0.06).
  - It writes `n8_n36_2+_G01505_devcm164ret_14.json` (sha 2e886f4f…c7e3): move 1.67e−10, |Δc| 0, residuals 2.4e−14 / 1.2e−14. A second retraction moves **9.8e−11**, so preflight (a) passes, with a small margin.
  - The point is the N164 endpoint to 1.7e−10. Every H167 prediction, reading and amendment is unchanged.
  - Chain re-frozen with this start and a fresh suffix `_G0149_devcm167b`: `k2/n167_chain_frozen.sh`, sha **c5be60a4ee073600f915ac4e31bb0ceed85f7536e499c4c4af7910180b9b1e6c**. The diff from the reviewed version is only the start file, the suffix and the header comment.
  - **Deferred completion of N164:** the registered polishing `…164p` will run from the same re-retracted start on the next free core. H164b is re-scored at its end; the first-run H164b above stays on record.
- Relaunched.

## N165 result (scored rung `n36_1+_G002_devcm165t400.json`, n8 sha b6a0a9d7…0519; the first rung not ending "bar met"): valid, **certified KKT minimum**, wall persists, all four J0 gaps active. **H165b (span-effective k_W) 2.0813: "steady"** (0.021 above the 2.06 edge, just outside grading). **H165c k_Σ 1.9723: "≈ f^−2".**
- **Ladder:** t320–t390 all ended "bar met" (6–8 min each, maxdc ≤ 2.0e−4). **t400** (target −4.00) collapsed its trust region at dev −3.93175858; max|c − c₀| 1.27e−4. No restart and no container restart, so no hand void check was needed.
- **KKT (lab3, J1, GAP 0.02; 2e−4 and 1.5e−4 agree):** 8 active, **pg 6.82e−7**, λ_c +2.35872, σ_min 0.0322, rank 9. All λ ≥ 0, so it is a KKT minimum.

  | Gap(s) | λ |
  |---|---|
  | Wall pair T1\|E / E\|T2[J1] | **97.4187 / 98.2723** (λ̄_W 97.8455) |
  | J0 group (all four active) | **4.798587** each |
  | T1[J2]\|E1/2, E1/2\|A2 | 7.6e−8, 5.5e−8 (still touching) |

  - **E5/2|T1[J0] released** (0.0207646, 6.6e−4 off the floor).
  - Σλ **214.8854**. Shares: wall 91.1%, J0 8.9%.
- **Pin states (amendment 5):** both wall gaps and all four J0 gaps sit at the pin buffer (0.0201). At 0.025, T1|E, E1/2|T2 and G3/2|E1/2 were on the floor, and the others were at the buffer.
- **H165a: wall persists.** Span 0.0201 + 0.0201 = **0.0402** ≤ 2·floor + 2e−4 + 1e−6. All four J0 gaps are active, so the composition rule is met. No new gap binds with λ ≥ 0.5, so H165c is scored.
- **Exponents (0.025 → 0.02):**
  - **k_W,eff = ln(97.8455/61.8794)/ln(0.0501/0.0402) = 2.0813** (primary). Series 2.124 / 2.095 / **2.081**: the step-to-step drift has halved (−0.029, then −0.014).
  - Nominal k_W **2.0534** ("drifting" on the nominal basis; reported only). Series 2.117 / 2.110 / 2.053.
  - Per gap, effective: T1|E **2.100**, E|T2[J1] **2.063**. Nominal: 2.053 for both.
  - **k_Σ 1.9723**; k_J0 (nominal) **1.220**. The J0 group's exponent is erratic: 1.093, 1.992, 1.220.
- **Level at c₀:** −3.9317586 + 2.35872 × 1.006e−4 = **−3.931521**. That is 0.011 shallower than the k 2.0 reference (−3.9425) and 0.008 shallower than the exact power law at k_Σ 1.972 (−3.9397).
- **Two-ended check (amendment 1): no flag.** ΔL = **−0.853893**. The per-gap power-law sum is −0.853396 (residual −5.0e−4) and the per-gap trapezoid −0.874367, so ΔL lies inside the widened bracket [−0.87737, −0.85040]. Per-gap bookkeeping closes the level to 5e−4; the shallower level reflects the smaller effective floor drops, not a branch change.
- **Predictions:**
  - **H165b.** Mine, revised (k_W,eff 2.075 ± 0.04, steady 0.55) met (+0.16σ); the reviewer's (2.08 ± 0.04) met (+0.03σ). My original (k_W 2.11 ± 0.05, steady 0.65) **failed** on its own (nominal) basis: 2.053, drifting, −1.1σ. The reviewer's nominal 2.085 ± 0.045 also put the result in a different bin (−0.7σ).
  - **H165c.** The bin was met, but every point value missed: mine 2.10 ± 0.06 (−2.1σ), the reviewer's 2.10 ± 0.05 (−2.6σ), my original 2.10 ± 0.07 (−1.8σ).
  - **L** −3.955 ± 0.012 (both) **missed**: the level is 1.9σ shallower.
  - E5/2|T1[J0] releases (reviewer 0.6): met. A new gap binds with λ ≥ 1 (0.2): did not happen.
- **Reading:** on the span basis the wall exponent stays in "steady" and its drift is slowing (2.124 → 2.095 → 2.081), consistent with an approach to ≈ 2.06–2.07 over this range. That is not established, being three points with ±0.02-level pin-state effects. k_Σ dipped below 2 because the J0 group's force grew slowly this step (k 1.22), not because the wall changed.
- **Checks:** e49 (J1, GAP 0.02) running, serialised, with the n42.json backup; appended when done.
- **N165 checks (completes the N165 result):** e49 passed: checks_ok True; track_ok and band_ok True. The N165 certificate stands.
  - Run: `n165_verify.json`, J1, GAP 0.02, CMIN 0.06, serialised; n42.json restored and verified identical.
  - retract_move 2.4e−14; min_gap 0.0201000; dev −3.93175858; eig vs e38 c3 9.0e−10.
- **N164 deferred polishing launched (12:53 UTC)** per N167 amendment 7: `k2/n164p_frozen.sh` (sha ad146ca66ba8d6a518dd5667596fa05cb370a49690a2764583141922500f413e).
  - It runs N164's registered polishing (MAXIT 800, same env), from `n8_n36_2+_G01505_devcm164ret_14.json` with suffix `_G01505_devcm164p2`. A void (max|c − c₀| > 1e−3) is reported, with no restart.
  - H164b is re-scored at its end with the same classes and guards. The trend over the polishing segment is reported descriptively; H164 stays as scored.

## N168 (own idea; prospective, can fail): does J1's span-effective wall exponent keep converging (drift halving), or reach the "drifting toward 2" bin? J1 − at GAP 0.02 → 0.0175, from N165's certified minimum (t400), with the N128-design ladder
- **Why.**
  - The span-effective wall exponent went 2.124 → 2.095 → 2.081, with the drift per step halving (−0.029, then −0.014). Continued halving puts the next value at ≈ 2.074, still "steady". A constant drift gives ≈ 2.067, also steady. A return to N163's pace gives ≈ 2.052, drifting.
  - J0's group exponent has been erratic (1.09, 1.99, 1.22). This step tests whether that was pin-state noise or a trend.
  - One more point at a smaller ratio (1.143) separates convergence to ≈ 2.07 from a continued approach to 2.
- **Run:** ladder `k2/n168_ladder_frozen.sh` (sha 16b5eb24f289d26df87c2dc31a7dad5371c491bc737003f1b433e33528902743).
  - It is N165's launcher with GAP 0.0175, log `n168_ladder.log`, start `n8_n36_1+_G002_devcm165t400_14.json` (sha b6a0a9d7…0519; certified, e49 retract_move 2.4e−14; feasible as a downward step) and prevmag 3.9315.
  - Rungs −4.00 … −4.70 by 0.1 (suffix `_G00175_devcm168t<NNN>`). t460 is expected to be the scored rung.
  - Everything else as N165, including the hand void check after any restart.
- **H168a (structural):** as N165 (wall persists if both wall gaps are active with λ ≥ 1 and span ≤ 2·floor + 2e−4 + 1e−6). Composition rule and new-gap handling as N165 amendments 2 and 4.
- **H168b (primary): k_W,eff = ln(λ̄_W(0.0175)/97.8455)/ln(0.0402/span₀.₀₁₇₅),** with span₀.₀₁₇₅ = T1|E + E|T2[J1] at the endpoint.
  - Bins: "drifting toward 2" < 2.06; "steady" [2.06, 2.16); "steepening" ≥ 2.16; graded ±0.02.
  - Nominal k_W (ln 1.142857) and the per-gap effective exponents are reported.
- **H168c (secondary, descriptive unless outside the pin-state band):** the step change Δ = k_W,eff − 2.0813.
  - "Converging" for Δ ∈ [−0.014, +0.005]; "constant or faster drift" for Δ < −0.014; "reversal" for Δ > +0.005.
  - Pin-state effects are ≈ ±0.02, so a Δ within ±0.02 of an edge is graded.
- **H168d: k_Σ** = ln(Σλ(0.0175)/214.8854)/ln(1.142857). Bins as N165 ("slowing" < 1.90; "≈ f^−2" [1.90, 2.10); "steepening" ≥ 2.10; graded ±0.03).
  - Level references (exact, from Σλ(0.02) = 214.8854 and L −3.931521): k 1 −4.5054; 1.9 −4.5413; **2.0 −4.5455**; 2.1 −4.5497; 2.2 −4.5539; 3 −4.5893.
- **Two-ended check:** as N165 amendment 1 (per-gap [power-law, trapezoid] bracket widened by 0.003; trapezoid for λ < 1e−3 at either end).
- **Secondary:** per-group λ and exponents; k_J0; shares; pin states; λ_c; e57 releases; e49 at GAP 0.0175 (serialised, n42.json backup and restore).
- **Stated limits:** one path; three prior points; nominal vs effective exponents differ by up to 0.03 through pin states. The J0 group can change k_Σ by ±0.05 at this ratio.
- **My prediction:** wall persists 0.90; certified 0.80.
  - k_W,eff **2.072 ± 0.03** (steady 0.62, drifting 0.33, steepening 0.05). H168c converging 0.50, constant or faster 0.35, reversal 0.15.
  - k_Σ 2.00 ± 0.08 (≈ f^−2 0.75). L −4.544 ± 0.006.
- **Frozen:** e57 fd63fdbf…c1f; e48 b38ab0f6…4255; e32 47f02d67…bd0; `lab3_frozen.py` 1f6ecf42…aa3; `ckpt_run.py` dce2a7b7…d32d. No `*devcm168*` outputs exist.
- **Review of N168 (fresh reviewer, read-only): go with amendments (1–2 required, 3–5 recommended).**
  - Launcher sha, diff and frozen shas verified. Start sha b6a0a9d7…0519 verified; it is feasible at 0.0175 (lab3: smallest gaps 0.0201, pg 6.36). No `*devcm168*` outputs or checkpoints exist.
  - **Rung coverage:** t460 is scored for L ∈ (−4.60, −4.50]. Even constant multipliers (−4.4687) only move this to t450. An unscored end needs L < −4.70 (< 1%).
  - The N165 numbers, the k_W,eff series (2.1238 / 2.0948 / 2.0813) and all level references reproduce.
  - **"Drift halving" is not meaningful:** per-gap effective exponents scatter by ±0.04 (T1|E 2.114 / 2.048 / 2.100; E|T2[J1] 2.134 / 2.143 / 2.063). **H168c is unresolvable as written:** its whole "converging" bin lies inside the graded zone.
  - **Level:** every gap starts at the pin buffer, so N165's shallow bias does not carry over. A wall gap that ends on the floor deepens L by ≈ 0.012, so ±0.006 is too tight and the tail is deep.
  - **Face risks:** the degenerate T1[J2]|E1/2 and E1/2|A2 (λ ≈ 1e−7) are not adjacent to the wall, so they move k_Σ by ≈ X/37. E5/2|T1[J0] likely stays released (≈ 0.0186; rebind ≈ 15%). J0 release ≈ 3%.
  - **Reviewer's predictions:** wall persists 0.92; certified 0.80. k_W,eff 2.075 ± 0.035 (steady 0.63 / drifting 0.33 / steepening 0.04). H168c converging 0.22 / constant or faster 0.41 / reversal 0.37. k_Σ 2.01 ± 0.07 (≈ f^−2 0.80). L −4.548 ± 0.010.
- **Amendments adopted (all five, before launch, 12:57 UTC):**
  1. **(required)** The composition rule is **N163 amendment 2**, not N165 amendment 2. H168b is scored as a force law only if all four J0 gaps are active at 2e−4; otherwise the result is "face changed" and k_W,eff is unscored. H168d keeps N165 amendment 4 (no newly binding gap with λ ≥ 0.5; otherwise also report k_Σ without the new gaps).
  2. **(required) H168c is descriptive.** It is scored only if Δ < −0.034 ("faster drift") or Δ > +0.025 ("reversal"); otherwise there is no reading. My "converging 0.50" is withdrawn.
  3. If the ladder ends unbounded, t470 is reported as an upper bound, unscored.
  4. The end pin state of every wall and J0 gap is reported. The L band is widened (below).
  5. Spans are computed from lab3 gap values at 7 decimals.
- **My prediction, revised after the review (the original stays above):** k_W,eff 2.072 ± 0.035 (steady 0.60, drifting 0.35, steepening 0.05). H168c scored outcome 0.20 (faster drift 0.10, reversal 0.10). k_Σ 2.00 ± 0.08. **L −4.548 ± 0.012, skewed deep.**
- **Launch:** deferred until a core frees (4 jobs running). An automatic waiter launches the ladder once fewer than 4 venv-python processes have run for 90 s in a row; the start time will be in `n168_ladder.log`.

## N161 result (scored endpoint `n36_0+_G0008_devcm161rp.json`, n8 sha 1a5d54a0…46b6): valid, **marginal-certified** (pg 4.17e−6, δk 5.6e−6). **H161a: "touches"** (counts as not binding). **H161b: k₄ 2.003236, "drift law".**
- **Runs:** the first run was void (max|c − c₀| 2.45e−3). The registered restart `…161r` was valid (6.1e−5), pg 6.0e−6, and was polished as `…161rp` (collapsed trust region, 6.1e−5). Both ended before the 2026-12-22 container restart.
- **H161a:** E5/2|T1[J0] sits 1.08e−4 above the floor (within 2e−4), with λ 5.4e−7, far below the relative threshold (1.6e−4 absolute). G3/2|G3/2 and E1/2|A2 are at the floor with negligible λ (no "other").
- **H161b:** λ̄₄ **157.62275** (four-gap spread 8e−7), k = **2.003236** against the quadratic drift 2.003244 (−8e−6). (k − 2)/f_mid 0.3807 (series … 0.42883 / 0.40024 / 0.3807).
- **Other:** λ_c 10.062; level at c₀ **−4.899006**; margin of G3/2|G3/2 3.1e−5.
- **Predictions:** "binds" (mine 0.80, reviewer 0.83) **failed**: the projected negative margin (−0.002 to −0.009) did not turn into a force; the gap reaches the floor with zero multiplier. If-not-binding (drift law 2.00325 ± 0.0002 / ± 0.00015): met, both.
- **Pending:** e49 at 0.008 (queued for a free core).

## Container restart, 2026-12-22 (all four running jobs killed; resumed from checkpoints about 17:07 UTC, before any resumed iterate was read)
- Resumed: N164 polishing `…164p2` (from accepted it 604), N166 (758), N167 `…167b` (518), N168 rung t400 (4; its first-segment log is saved as `…t400.seg1.log`).
- A resume restarts the driver's MAXIT count, so N164p2, N166 and N167b can exceed their registered 800 rows. **Registered now:** H166 and H167 use accepted rows counted across segments, with end = row 800 (or the last row if fewer); later rows are descriptive. N164p2's polishing trend is likewise read over 800 rows. The endpoint for the KKT classes is the run's end, and this difference is stated in each result.
- Void checks are done by hand across segments. Windows are also reported without the 50 rows after the resume (N167 amendment 5).

## N170 — wall force from the envelope relation (analytic; no optimisation). Registered 2026-12-22 18:12Z, before the N168 endpoint was read
No reviewer (queue rule of 2026-12-22: review only before a significance claim; none is claimed).
Tool `experiments/k2/wall_env.py` (splits T2 and c2 of cone J1 by partner cluster) on certified endpoints.

**What was found (retrospective: N162 floor 0.03, N163 0.025, N165 0.02).** Δ = span of the wall pair (0.0602, 0.0501, 0.0402).
- J1's only near partner is the T1 cluster at distance Δ. The middle E cluster decouples (weight ≤ 1e-28).
- c2 = Σκw = 0 forces q = κ_near w_near to stay finite (set by distant clusters): 0.08808, 0.08910, 0.08985.
- The near diagonal term is −q/Δ to 4e-4 (the near state has zero D expectation, numerically). So it alone gives a
  force q/Δ², exponent exactly 2 at leading order.
- It is only 57 % of the force: λ_W/(q/Δ²) = 1.73, 1.74, 1.76. The rest is the near–far cross term, not derived.
  With a fixed coin it would scale as Δ^-1/2; its measured amplitude grows instead.
- Empirical closure: λ_W ≈ 0.962, 0.963, 0.966 × (near diag + cross)/Δ, and a = (λ_W + 2λ_J0)Δ² = 0.1711, 0.1737, 0.1737,
  matching the level: L = C − a/Δ with a = 0.1736 from both level differences.

**Predictions for N168 (floor 0.0175, only if it certifies on the same face).**
- H170a: u_E weight < 1e-20 and |Δ·T_diag + q| < 1e-3·q.
- H170b: q in [0.0895, 0.0915].
- H170c: λ_W/(q/Δ²) in [1.75, 1.80].
- H170d: L = −3.931521 − 0.1737·(1/Δ − 1/0.0402), evaluated at the measured Δ, to ±0.006.
  (At Δ = 0.0352: −4.545. N168's own registrations sit at −4.548 ± 0.012 to 0.010.)
- A miss in H170a would falsify the decoupling; a miss in H170d alone would falsify the constant-a law.

**Limits.** A property of the pinned cone-J1 third-order objective on this face, on one descent path. Not a derived
law of the lattice model, and it closes no row of docs/PHYSICS.md.

### N170 addendum: relation to docs/PHYSICS.md (added after registration; predictions unchanged)
Nearest row: "Maxwell light, Lorentz invariance and physical momentum: Unestablished". The N170 quantity is the
third-order deviation from a linear cone (c3/c) of one Universe24-Q cone, not of the installed law.
The wall result bears on it in one direction only: on this family and path the deviation can be driven to grow
about as a/Δ, so the family has shown no uniform bound on it as the gap floor falls. It does not close the row.

## N168 result and N170 scores (endpoint `…devcm168t460`, n8 sha cc970b31…b5ea): certified (pg 5.4e−7), maxdc 1.45e−4
- Face: both wall gaps and all four J0 gaps active; E5/2|T1[J0] stays released; T1[J2]|E1/2 has λ 5e−8. H168a met
  (λ 127.94 / 129.02, span 0.0352).
- H168b: **k_W,eff = 2.0507, bin "drifting toward 2" (< 2.06), graded** (0.009 from the edge). Nominal 2.040;
  per gap 2.041 / 2.039. Both point predictions are inside their ranges (mine 2.072 ± 0.035, reviewer 2.075 ± 0.035);
  the modal "steady" call of both failed.
- H168c: Δ = −0.031, inside the no-reading zone. H168d: k_Σ = 1.967 ("≈ f^−2", predictions met). k_J0 1.18.
- L at c0 = −4.544522 (both L predictions met). Two-ended check: ΔL −0.6130 inside [power-law −0.6125,
  trapezoid −0.6179], no flag. lambda_c 2.992. e49 to follow.
- N170: H170a met (u_E 6e−30; 1.0e−4). H170b met (q 0.090325). H170c met (1.762). H170d met (predicted −4.545285,
  off by 7.6e−4). H170d does not discriminate: the plain k = 2 reference (−4.5455) is about as close.
  The ratio λ_W/(q/Δ²) keeps rising (1.73, 1.74, 1.76, 1.76) as Δ falls, so the underived share is not yet shrinking.

### e49 results: N161 (J0, 0.008) and N168 (J1, 0.0175) both passed
checks_ok, track_ok, band_ok True; retract_move 9.2e−12 / 0; min_gap 0.0080000 / 0.0175385; eig vs closed form
4.3e−8 / 5.1e−8; n42.json restored.

## N169 — J1 wall, floor 0.0175 → 0.015 (does the constant-a law keep holding out of sample?). Registered 2026-12-22 19:08Z
No reviewer (queue rule: review only before a significance claim). Launcher `k2/n169_ladder_frozen.sh`
(sha e89df05fe3c069322a7f7e3edcdf6bd2f8faf6ae9df35611c02664692ef5d81f): N168's with GAP 0.015, start
`…devcm168t460` (sha cc970b31…b5ea), prevmag 4.5448, rungs −4.7, −4.9, −5.1, −5.25, −5.35, −5.45, −5.55.
**Design change:** steps of 0.2 and 0.1 instead of 0.1 throughout, to fit a 2 h wall cap (N168 took about 2 h).
At the cap the last completed rung is reported as a bound, unscored.
- **H169a:** L at c0 = −5.362 ± 0.012 at measured Δ, from L = −4.544522 − 0.1737·(1/Δ − 1/0.0352). The plain
  k = 2 law gives nearly the same number, so this does not separate the two.
- **H169b:** k_W,eff (from 0.0175) = 2.035 ± 0.03, in N168's bins. P("drifting toward 2", < 2.06) 0.80.
- **H169c:** λ_W/(q/Δ²) in [1.755, 1.80]; above 1.80 or below 1.755 fails. q in [0.0900, 0.0915];
  |Δ·T_diag + q| < 1e−3·q; u_E weight < 1e−20.
- **H169d:** wall persists with all four J0 gaps active (P 0.85); certified (P 0.70).

## N164 polishing result (`…devcm164p2`, 800 accepted rows including the pre-restart segment; maxit, max|c − c₀| 1.87e−5)
- pg 2.81e−6 (still marginal, not certified); σ_min 0.00975; λ_c −2.816; dev_corr basis dev −0.2621572.
- Span S − 4g: 200 → end +6.40e−6, last 200 rows +2.19e−6 (descriptive; same as the first run: below ±1e−5).
- **H164b re-scored: indeterminate, unchanged.** T1[J0]|A1 is 1.19e−4 above the floor (released needs > 2e−4);
  J0-side multipliers ≈ 0, J2 group λ 1.987 each, T1|E 0.195. H164 stays as scored. Both modal H164b calls met.

## N171 — J0 + out of sample at GAP 0.007 (does the face exponent stay on the quadratic drift?). Registered 2026-12-22 20:53Z
No reviewer (queue rule). Chain `k2/n171_chain_frozen.sh`
(sha 2c9a12d80c5dbc4363773ca3cd572e94deaec32cd3f9edd17462ed0f274e22a8): N161's with GAP 0.007, start
`…devcm161rp` (certified-marginal, e49 passed), DTARGET −5.63 (about 0.01 past the expected level), void restart and
polishing as N161, no endpoint pg class change. Wall cap 8 h (estimate 4 CPU-h).
**Design change from the queue:** 0.007, not 0.006; the 0.006 step is about 1.7 in level and would not fit the cap.
Scoring as N161 (four original face gaps; λ̄₄ = their mean; k₄ = ln(λ̄₄/157.62275)/ln(8/7)).
- **H171 (primary):** k₄ = 2.00274 ± 0.0002 (drift continues). Exactly-2 law (|k₄ − 2| < 0.001) or k₄ > 2.0035 fails it.
  λ̄₄ = 205.95 ± 0.1. L at c0 = −5.620 ± 0.003. P(valid and at least marginal-certified) 0.65.
- Secondary (descriptive): whether E5/2|T1[J0] stays at "touches" or gains a multiplier.

## N169 result: stopped at the 2 h wall cap during rung t545. **Unscored (H169a–d).**
Rungs t470–t535 reached target (max|c − c₀| ≤ 3.9e−4, valid). Bound only: the floor-0.015 level at this pin is at or
below −5.35. The −5.362 prediction is consistent with this and not tested. The partial t545 state is not restarted.

## N166 result (first run `n36_2+_G015_devcm166`, 800 rows counted across the resume, then polishing `…166p`, 800 rows, both maxit; max|c − c₀| 1.90e−5, valid; scored endpoint `n8_n36_2+_G015_devcm166p_14.json`, sha 28a383d6…afef2): **H166 "opening" (by a margin of 1e−7). H166b: indeterminate.**
- **H166 (S − 4g over log rows; end = row 800):** row 200 1.92576e−3 → end 1.95451e−3 = **+2.88e−5**; end − 200 rows earlier **+1.01e−5** (threshold +1e−5).
  - The second window passes by about 2 rows of drift. Variants: with or without the duplicated resume row, +1.01e−5 to +1.03e−5. Cut at the last pre-restart row (758) it would be +8.5e−6, "flat or mixed".
  - Registered reading, at that margin: release from low excess (S ≈ 1.9e−3); no barrier seen. Not a significance claim.
  - Polishing also opens: 200 → end +4.3e−5, last 200 +1.47e−5.
- **H166b:** lab3 pg 1.94e−5, so neither certified nor marginal. S − 4g ≥ 2.09e−3 over the last 50 rows, but end − 100 earlier is +7.4e−6 < 1e−5 (amendment 5), so not "released". **Indeterminate.**
  - T1[J0]|A1 is 0.0152523: 2.5e−4 above the floor (the released-branch signature, > 2e−4), 1.5e−4 above the pin buffer. E1/2|T2 0.0166349. A1|G3/2 and G3/2|E1/2 multipliers ≈ 0. J2 group λ 2.0037 each; T1|E 0.195.
- **Secondaries:** S at row 200 1.926e−3. Late rate +5.0e−8 per row (first run), +7.3e−8 (polishing); divided by median trust radius +0.0065 and +0.0047 (N160 −0.0065, N164 +0.0051, N159 +0.007). The S-line's −1.9e−7 per row is refuted in sign. dev_corr −0.2624132 (N159 −0.2624153, N155 −0.2624233); unconverged, descriptive. The E1/2|T2 trajectory per 100 rows (amendment 4) was not extracted.
- **Predictions:** H166: reviewer's modal "opening" (0.45) met; mine was a tie after revision (opening 0.40, flat 0.40), original "opening" 0.45. H166b: indeterminate modal for both, met.

## N167 result (first run `n36_2+_G0149_devcm167b`, 800 rows counted across the resume, then polishing `…167bp`, 800 rows, both maxit; max|c − c₀| 1.74e−5, valid; scored endpoint `n8_n36_2+_G0149_devcm167bp_14.json`, sha a40f3bd0…7806): **H167 "opening". H167b: "released" (uncertified, pg 7.6e−5).**
- **H167 (S − 4g, log rows):** row 200 2.48017e−3 → end 2.59911e−3 = **+1.19e−4**; last 200 **+4.3e−5**. Without the rows after the resume: +1.09e−4 and +4.2e−5. Polishing also opens (+2.2e−4; +1.24e−4).
- **H167b:** T1[J0]|A1 0.0154507, +4.5e−4 above the pin buffer (> 2e−4). A1|G3/2 and G3/2|E1/2 lie 7e−6 and 1.9e−5 from the buffer (limit 2e−5), multipliers ≈ 0. E1/2|T2 0.0170938. S − 4g stays above 8e−4; end − 100 earlier +6.0e−5. J2 group λ 2.0375 each, T1|E 0.195.
  - **Not checked as registered:** "dev_corr decreasing over the last 100 rows" (dev is not logged per row). Over the whole polishing dev fell by 2.2e−6.
- **Secondaries:** S at row 200 2.48e−3; ΔS/Δpath over the last 200 rows +0.0062 (first run), +0.0089 (polishing). dev −0.2630893, dev_corr −0.2630404.
  - Post hoc, descriptive: moved to 0.015 with Σλ × 1e−4 this is ≈ −0.262410, next to N166 (−0.262413) and N159 (−0.262415), and the same two J0 gaps are open as in N159.
- **Joint N166/N167 matrix:** both open, so release at or below 0.015 from S ≳ 1.9e−3 on both paths. Per amendment 1, N167's opening was expected under both readings (only closing was informative).
- **Predictions:** H167 "opening" modal for both, met. H167b: "indeterminate" was modal for both (released 0.35 each); both missed.

**N171 status:** the first run `…171` voided (max|c − c₀| 3.4e−3 > 1e−3); the registered restart `…171r` started 01:36:44 UTC.

**N171 interruption (container restart, 2026-12-23 ≈ 02:10 UTC; not a result).** The restart run `…171r` was killed after 98 accepted rows. Resumed 02:10:54 with `k2/n171_resume.sh` (sha 1c834dd6…e5f7) from its checkpoint, MAXIT 303 so the total stays ≈ 400. The first segment's log and checkpoint are saved as `….seg1.*`. The resume is under `timeout 9800`, which keeps the run inside the 8 h wall cap; if polishing does not fit, the unpolished endpoint is reported descriptively.

## N171 result (restart `n36_0+_G0007_devcm171r`, maxit, valid: max|c − c₀| 6.9e−5 across both segments; n8 sha 5d91eb19…a62175): uncertified (pg 2.6e−5). **H171 unscored**; all three numbers fall inside the registered bands, descriptively.
- **Runs:** first run void (max|c − c₀| 3.4e−3). The restart was interrupted by the container restart and resumed (above). Polishing `…171rp` was cut by the wall cap at 390 of ≈ 400 rows and wrote no endpoint file; it was not resumed.
- **Descriptive, unpolished endpoint:** λ̄₄ 205.9505 (predicted 205.95 ± 0.1); **k₄ 2.00276** (predicted 2.00274 ± 0.0002; |k₄ − 2| = 0.0028, k₄ < 2.0035); level at c₀ −5.6196 (predicted −5.620 ± 0.003). The δk estimate from pg/σ_min is 2.3e−5.
- **E5/2|T1[J0]:** at floor + 1.0e−4 with λ 7.8e−7, still "touches". G3/2|G3/2 and E1/2|A2 λ ≈ 0.
- **P(valid and at least marginal-certified) 0.65:** the event did not happen. e49 was not run (uncertified endpoint).

## N172 — finish the N169 ladder (rungs −5.45, −5.55). Registered 2026-12-23 12:53Z
No reviewer (review only before a significance claim). Launcher `k2/n172_ladder_frozen.sh` (sha f373a0c903f9f3c99520e93472f1a48c27aa7ce66bc6f57055aea4e2b6409b43): N169's, started
fresh from the finished t535 rung; the partial t545 state is not used. **Cap 6 h wall**; at the cap the last completed
rung is a bound and the item is unscored. **H169a–d copied unchanged** (scored as H172a–d). Not blind: it is already
known that the level is at or below −5.35.
N172 implementation error: first launch exited at once (launcher rewrite had wrong start file and log path; no run). Fixed, sha 6af34d4f62cc8502ba82dd28a1c6c36f485dcf5dad37b101bfc094c67d71fb71.

## N172 result (endpoint `…devcm172t545_14`, rung −5.45 trust-region-collapsed = scored floor rung, 25 min): max|c − c₀| 2.8e−4, valid; **pg 4.1e−6, marginal, not certified**
- Δ = 0.03020, L at c0 = dev − λ_c(c − c0) = −5.3542, λ_W = 174.32 (173.63 / 175.02), q = 0.09102, λ_c 4.565.
- **H172a met:** −5.3615 predicted at this Δ, off by +0.0073 (band ±0.012).
- **H172b FAILED:** k_W,eff = 1.992 (registered 2.035 ± 0.03). "Drifting toward 2" (< 2.06) is met.
- **H172c:** λ_W/(q/Δ²) = 1.747, **FAILED** (band [1.755, 1.80]); q in range; |Δ·T_diag + q| = 7e−6 < 1e−3·q.
- **H172d:** wall persists (both wall gaps and four J0 gaps active; span at the 0.030201 edge, within rounding). **Certified: FAILED.**
- The failures are on a marginal point; N173 checks them. The ratio series 1.73, 1.74, 1.76, 1.76, 1.747 turned down for the first time.

## N173 — polish N172's endpoint. Registered 2026-12-23 13:20Z, no reviewer
`ckpt_run.py 1 +`, GAP 0.015, C0 0.11176961, start `n8_n36_1+_G0015_devcm172t545_14.json`, DTARGET −5.45, suffix `_G0015_devcm172t545p`,
MAXIT 400, cap 2 h wall. Predictions: certified (pg < 1e−6) 0.5; if certified, k_W,eff in 1.992 ± 0.01 (0.75) and ratio
< 1.755 (0.7). Uncertified: the N172 misses stay provisional.

## N173 result: trust region collapsed after 3 steps; **not certified** (pg 4.8e−6; max|c − c₀| 2.7e−4, valid)
Δ, q, λ_W and λ_c agree with N172 to about 5 digits. The certification prediction (0.5) failed; the two conditional
predictions are not scored. The N172 misses (H172b, H172c) stay provisional.

**N172 standing (coordinator note, 2026-12-23): recorded as a preregistered FAIL, provisional** (H172b, H172c missed
on an uncertified point). No further polishing runs: they cannot change a docs/PHYSICS.md row.
