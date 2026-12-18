# Reviews for the local "composite" round (research/local-composite)

## Review 0: fresh-context critique of the idea list (`IDEAS_LOCAL.md`, 2026-12-13)

The reviewer ran four short single-thread checks. Its scripts are copied to `experiments/local_probes/rev_*.py`.

| # | Reviewer claim | Builder check | Action |
|---|---|---|---|
| 1 | D1 ("no true two-particle bound states") is wrong for the family as a whole. 8 group-element coins C = R_h (h ∈ {2, 5, 11, 20, 24, 27, 35, 38}) have flat bands: U(k)² does not depend on k, and the quasi-energies are {0, π/2, π, 3π/2}. Near them the two-particle continuum has a real gap (1.075 rad at ε = 0.05 toward coin 4000, K = 0). | **Confirmed** with my own script (`local_probes/my_flat_check.py`): R_h commutes exactly with every left multiplication (error 0.0), so it is a covariant coin. A different direction (coin 4001) at K = (3,1,0)·2π/8 gives gaps of 1.111 / 0.651 / 0.001 rad at ε = 0.05 / 0.1 / 0.2. The crude maximum group speed is about ε (0.052 / 0.104 / 0.208). | D1 withdrawn. Replaced by P1. |
| 2 | C1 (size dependence on non-cubic tori) passes its own test by construction. R = I(d=1)/I(d=3), and I(d=3) sits at the Haar floor, which falls like 2^−N. Also, L = 2 directions apply ZZ(J) twice, so at E0 the doubled bond is 2J = −0.77, near the maximally entangling −π/4. Size and geometry are collinear. | Agreed. The 2J argument follows from the doubled periodic edge in `manybody.py` (both edges of an L = 2 direction join the same pair of cells). I did not re-run anything. | C1 dropped. P2 (2D square tori with all sides ≥ 3) kept only as conditional on L2. |
| 3 | C2: the central −1 acts as a unitary Z2 (L_z), not an antiunitary symmetry. So it does not give the symplectic class; class A per sector is the likely outcome (predictable). Packets wrap at L = 64 by t ≈ 35. | Agreed on the logic. The reviewer measured ‖[L_z, U(k)]‖ = 2.6e−15; I did not repeat it. | C2 moved to last. |
| 4 | C3: all 48 labels form one orbit of the joint 2O action, so "many initial labels" adds nothing; L_z makes ρ∞ block-diagonal with 1 trivial bit; known style of result (2D: Annabestani et al. 2010). | Agreed. | C3 is a footnote only. |
| 5 | New candidate P1: is there a coin with both a two-particle continuum gap and a fast light cone? P2: 2D tori size scaling, only if L2 is anomalous. | Adopted P1 as the next round (see `PREREG_LOCAL_composite.md`). Builder addition: F47 (cloud, round 6) shows that the 18 k = 0 quasi-energies are free parameters, separate from the first-order speeds. That makes the trade-off a real open question, not a predictable outcome. | – |

Not verified by the builder: the reviewer's literature items marked "(memory)", and its C2 time-reversal remark.

## Builder notes from the implementation tests (before any search run)

* `experiments/p1_tests.py`: ALL PASS. [L_z, U(k)] = 2.7e−15; Hellmann–Feynman velocity vs finite difference 1.4e−9 over 2880 band components; generic coins 4000–4002 give G_8 = 0.010–0.011 rad.
* Correction to v1: the flat-coin control value is G = π for the sector-resolved gap, not π/2. Vector bands sit at {0, π} and spinor bands at {π/2, 3π/2} for all 8 flat coins (checked directly). The review-0 value π/2 mixes the sectors.
* Near flat coin h = 2 (ε = 0.05 toward coin 4001, K = (3,1,0)·2π/8) the sector-resolved gaps are 2.68 / 2.68 / 2.71 rad (vv / vs / ss), against 1.11 rad with the sectors mixed. That coin has v_rms = 0.017, v_max = 0.063.
* Calibration fact for the speed bar: with this v_rms definition, generic coins 4000–4002 give v_rms = 0.21 / 0.24 / 0.30 and v_max = 0.73 / 0.61 / 0.58 (n = 8). The prereg's "F22: 0.31–0.40" is a different quantity (front-based, t = 12). To be settled with the pre-run review.

## Review 1: fresh-context pre-run review of P1 v1 (2026-12-13)

Reviewer scripts: scratchpad `ref1.py`–`ref6.py` (not copied; each under 30 s). Summary of the main finding: **as written, v1 passes trivially.** A coin with the vector half of a generic coin and the spinor half of a flat coin meets every v1 bar.

| # | Reviewer claim | Builder check | Change in v2 |
|---|---|---|---|
| M1 | Trivial pass: C = P_v C_4000 + P_s R_2 is covariant, ss gap π, all-band v_rms 0.19, v_max 0.63. | **Confirmed**: unitary 1.7e−15, covariant 2.7e−15, ss gap 3.14 at K = 0 and (3,1,0); vector v_rms 0.269 but spinor v_rms 0.0 and v_max 0.0. | Speeds and cone slopes measured only in the sectors of σ, each sector separately. Registered control: this coin must fail. |
| M2 | Phases and the pairs R_{zh} = L_z R_h make "distinct" coins trivial copies. | Confirmed: z·h pairs (2,24), (5,35), (11,27), (20,38); phase distance of L_z R_2 to R_2 is 3e−8 (rounding). | Phase distance on the σ blocks; 4 inequivalent flat starts. |
| M3 | Flat-coin control value is π, not π/2. | Already found by my implementation test. | Done. |
| M4 | The certificate G_48 − 2 v_max π/48 can give a false PASS (factor 2, ∞-norm, sampled v_max). Rigorous: branches are 1-Lipschitz in ‖dk‖_∞, so G_n − 4π/n. | Agreed: dU = −i(dk·N′)U and ‖dk·N′‖ = ‖dk‖_∞ because every n_g = ±e_i. | Certified = G_96 − 4π/96. The cell-cover refinement is not implemented (the plain bound is enough at n = 96). |
| M5 | Bars and expectation rest on sector-mixed probes; v_max ≥ 0.30 as "90% of Weyl max" is a category error; F22 is a different estimator. | Agreed. My test also showed the spinor sector has cone slopes above 1/3 (0.34, 0.41), because it holds G3/2 (max 2/3). | Bars = frozen medians of the same estimator (seeds 4000–4009) and cone slope ≥ 0.25; v_max descriptive. Expectation reworded. |
| M6 | "Max over K" is too weak for a composite. | Agreed. | Primary K = 0; other K descriptive. |
| M7 | Cost underestimated about 100× for G over all K. | Agreed (my n = 48 certificate took 153 s on the busy CPU). | One registered K; speeds gate the certificate; surrogate in the search. |
| S1 | Spectral flow: binding is automatic once a gap exists (finite volume). | Accepted as an argument; not proved in infinite volume. | Stated; P1b must test the composite's properties, not existence. |
| S2–S4 | Raise the gap cap, randomise the grid, register a surrogate, a naive arm and a bunching arm; search one σ at a time. | Agreed except arm C. | Done; arm C stated as not done. |
| S5 | Use Schur vectors for velocities. | Agreed. | `sector_speeds` uses complex Schur. |
| S6–S8 | FAIL wording; novelty only as a fact about this law; cross-reference round 6 R5. | Agreed. | Wording added. R5 is noted here only. |

Builder errors found by my own v2 tests (before any search): the spinor cone-slope bound in my test was 1/3 (should be 2/3, G3/2); the phase-distance tolerance was 1e−12 (rounding gives 3e−8). Both test expectations were corrected; the code was not changed.

## Break-it review of the P1 result (fresh subagent, 2026-12-13, after `analysis.json` gave H-P1 PASS: 17 ss / 11 vv / 10 vs)

| Check | Result | Tag |
|---|---|---|
| Independent gap (own U(k), own sector basis, exact edges, n = 96 with random shift), top coin per σ | cert 0.2793 / 0.1407 / 0.1677 vs repo 0.2787 / 0.1406 / 0.1667 | HOLDS |
| Certificate logic (n_g = ±e_i, Bauer–Fike, 2π/n per sum, 4π/n per arc; also valid for shifted grids) | correct | HOLDS |
| Sector bookkeeping (vs = vector at k + spinor at −k), unitarity 1.5e−15, [L_z, U] 6e−16 | correct | HOLDS |
| Speeds by finite differences, cone over 400 random directions | equal to repo; 13 directions hide nothing | HOLDS |
| Distinctness up to law symmetry (invariants G96, cone slope) | ≥ 3 classes per σ | HOLDS |
| Coins #2, #3 per σ, independent gap | not run (CPU budget) | WEAKENED (minor) |
| Code vs prereg: kept points taken from keep[−20:], not true "first, middle, last" | count unchanged (ss ≥ 14 different restarts) | WEAKENED (minor) |
| Bars in code = registered bars; K = 0 is the only registered momentum | matches | HOLDS |

Verdict: **PASS stands.** Builder note: the keep[−20:] deviation is a code-vs-prereg mismatch; it is recorded, not fixed, because it does not change the verdict. Per the prereg, P1 is a feasibility map; the gap is certified at K = 0 only.

## Pre-run review of P1b v1 (fresh subagent, 2026-12-14) and decision

* OK: derivation checked numerically (H(E) vs direct P₀U₂(λ−U₂)⁻¹P₀ to 2.3e−15; |Vψ−λψ| ≤ 3e−12 at roots; p₀ formula
  matches |ψ(0)|²/‖ψ‖² to 6 digits over 12 roots, p₀ from 0.0007 to 0.998).
* MUST-FIX: p₀ from interpolated slopes is wrong at (near-)degenerate roots; "b-th sorted root" is not a band (122–276
  roots 0.002 apart; index jumps make fake ΔE); the n = 8 gap (ss 0.51) is wider than the true gap (G96 0.41, certified
  0.28), so roots near the edge are not bound states; max-slope vs RMS speed compared unlike numbers.
* MUST-FIX (decisive): the gap window does not move with K (ss lower edge 1.71–1.73 at Γ, X, M, R). Builder argument:
  the two-particle gap comes from gaps in the single-particle sector spectra, which are K-independent arcs, so the
  continuum window is the same at every K. A bound band must stay inside it, so W_b ≤ G ≤ 0.41 / 0.27 / 0.30, and a
  band of that width has typical slope ≈ W_b/2 ≲ 0.2, against constituent v_max 0.56–0.62.
* SHOULD-FIX: look-elsewhere (coins × φ × gaps × hundreds of bands); the two gaps are one gap (S = (−1)^{x₁+y₁+z₁}
  gives SVS† = −V, so E(K+R) = E(K) + π); identical particles (swap symmetry, 300 + 276 blocks); convergence on the
  selected band; novelty (Ahlbrecht et al. NJP 14, 073050 (2012); Bisio et al., Thirring QCA, PRA 97, 032132 (2018);
  from the reviewer's memory, not checked).

**Decision: P1b closed before running.** With the honest bar (tightly bound, speed compared max to max, band confined
to the true gap), the outcome is a predictable FAIL: composites in this law are slow, with bandwidth ≤ the continuum gap
(≤ 0.41) because the gap window is fixed in E. A PASS could come only from the artefacts listed above. Not measured;
the bound "typical slope ≲ W_b/2" is a heuristic, not a theorem (a band could have a short steep segment).
What would change this: a coin whose two-particle gap window moves with K, which needs a gap not inherited from
single-particle gaps. Not searched.

## H-W pre-run review (fresh reviewer, 2026-12-14) and what I changed
Verdict: RUN WITH FIXES. The trade-off algebra was checked as correct; the answer is not known in advance.
- MUST-FIX 1 (FAIL is not a family-wide no-go; no interaction defined): **accepted.** The no-go claim is removed; the
  outcome is PASS or "not found by this search".
- MUST-FIX 2 (π/3 compares two upper bounds): **accepted.** π/3 is kept only as a sufficient PASS bar. The frontier is
  now the ratio window / (W_max/2) vs v_rms.
- MUST-FIX 3 (0.6 no-go bar not derived, likely beaten): **accepted.** The bar is dropped.
- MUST-FIX 4 (no all-K certificate): **accepted and checked.** The U² phases are 2-Lipschitz in the inf-norm (the U
  phases are 1-Lipschitz, the P1 certificate). Implemented `cert_window` (n = 96, +4π/n per sector arc); it is the PASS gate.
- SHOULD-FIX 1 (arm B uninformative): kept for P1 comparability, labelled as uninformative.
- SHOULD-FIX 2 (prior work): cited (Ahlbrecht et al. 2012; Winkler et al. 2006).
- SHOULD-FIX 3 (speed grid): search uses n = 6 only to steer; certification and the calibration median both use n = 8.


## H-W2 pre-run review (fresh reviewer, 2026-12-14 ~19:25)
Verdict: RUN WITH FIXES. The bound checked valid: every n_g is ±e_i (2π-periodic, grid covers the torus, also shifted);
generator of U² is H1 + U H1 U†, norm ≤ 2‖dk‖_inf; bins conservative; window ≥ π − (W_a+W_b)/2 at every K.
- MUST-FIX 1 memory (CHUNK 65536 → ~5 GB per process, 80 GB for 16): accepted, checked by array size (2.4 GB per U), CHUNK = 4096.
- MUST-FIX 2 state the expected result (≈1.109, upper bound 1.175; near-certain verification): accepted, in prereg.
- SHOULD-FIX 3 nested-grid and raw-vs-cert consistency check: accepted, in analyze(); violations void a PASS.
- SHOULD-FIX 4 wrap-aware Lipschitz check, include vv: accepted (best cyclic matching, no pairs dropped).
- SHOULD-FIX 5 subtract one bin for rounding: accepted.
- SHOULD-FIX 6 n = 384 conditional: accepted, stage 2 only if stage 1 is NOT FOUND.
- SHOULD-FIX 7 speeds n = 8 only, post-hoc coins: accepted, stated in prereg; break-it review will re-check speeds.

## H-W2 break-it review (fresh reviewer, 2026-12-14 ~23:00–23:35, ~45 min compute)
Verdict: **HOLDS.** Scripts in experiments/breakit_w2/ (own rebuild of U(k), coin and sectors; no repo bound code).
1. Independent bound, sorted phases, no bins: idx 46 raw arc 1.96659 (n=96), 1.96691 / 1.96684 (n=192 / shifted);
   window 1.1092 at n=192 vs recorded 1.1073 (recorded is the safer value by ~1 bin). idx 49 consistent.
2. Extreme-phase search, 336 local optimisations per coin: true arc 1.96694 (idx 46), 1.98201 (idx 49);
   margin to W_cert(192) 0.067. No phase outside the certified arc.
3. Real two-particle spectrum w(k1)+w(K−k1), 28 K × ~8100 k1: smaller window ≥ 1.1790 (idx 46), ≥ 1.1652 (idx 49);
   0 violations; window centre mod π constant to 0.007, as the A ∪ (A+π) argument says.
4. Speeds at n = 16, 3 shifts, repo and own finite-difference estimators agree to 4 digits: coins 0–4 v_rms
   0.278–0.288 (bar 0.2536; calibration median recomputed at n = 16: 0.2532–0.2535); cone 0.279–0.291 over 600
   directions (bar 0.25). All 5 meet the bars, margin 9–14 %.
5. Artefacts: n_g, N' rows ±e_i; coin unitarity 2e-15; sectors invariant 1e-15; U(k+R) = −U(k); window and speeds
   from the same coin; 41472 tasks = full grid. Nothing found.
6. Flaw: coin_list() de-duplicates by quantized win_cert and merged 3 groups with different y (certify idx 4–7,
   9–12+45, 38–41). This can only lower the "19 coins / 9 pass" count, not raise it. Accepted; noted in the prereg.
Not verified by the reviewer: coins 1–3 and vv not re-implemented; Lipschitz step checked by derivation and numbers,
not a formal proof; physics reading (no interaction yet) not tested.


## P1b2 pre-run review (fresh reviewer, 2026-12-15) and what I changed
Verdict: RUN WITH FIXES. Verified by the reviewer: window code (arc endpoints, slack 2π/n per side, window (a1, a0+π),
phase sign), p0 direct = slope formula, HF = FD at n = 2, p0_est within 0.013 at n = 4, residuals < 2e-14.
- MUST-FIX 1 (HF at fixed k1 is particle 2's velocity, not the CM): accepted. v = (v1+v2)/2, |v1−v2| reported.
- MUST-FIX 2 (coin 24 = coin 21): accepted, checked (max |Δy| = 0.003). Replaced by 17 (different family).
- MUST-FIX 3 (velocity test skipped every root): accepted. FD of the Green-function root on the same sorted index,
  for v1 and v2, on tight roots too; the test asserts.
- MUST-FIX 4 (p0 prefilter not checked): accepted. One K at n = 8, all roots refined, before the run.
- SHOULD-FIX 5 (bar 0.5·v_rms is below the free-pair CM baseline v_rms/√2): accepted and made stronger: bar 2 is now
  the free-pair baseline itself.
- SHOULD-FIX 6 (p0 knife edge; pooled rms): accepted. p0 histograms reported; bar 2 uses the mean of per-K rms; "every
  sampled K".
- SHOULD-FIX 7 (unshifted constituent grid): accepted, registered shifted n = 16 grid.
- SHOULD-FIX 8 (degenerate roots, swap parity, flat control): accepted. hgap < 1e-8 excluded and counted; contact swap
  parity reported; flat-coin control at 4 K.
- SHOULD-FIX 9 (references): added, marked not checked.


## P1b3 pre-run review (fresh reviewer, 2026-12-17) and what I changed
Verdict: RUN WITH FIXES; "the FAIL is mostly predictable, so treat the run as a map". Verified by the reviewer:
dc/dE = 1/(2 sin²) (dH vs finite differences 7.8e-10); p0 = 1/(2 sin²(φ/2) h′) holds for φ ∈ (π, 2π) too; no E → −E
symmetry, so φ > π is not a duplicate. p0 → 1 anchor (contracted walk M(K), coin 46, 1 K): |μ| > 0.6 states rms 0.02.
- MUST-FIX 1 (best of 22 correlated tries): accepted; fresh-K replication (seed 2, 8 K) before any claim.
- MUST-FIX 2 (p0 knife edge): accepted; PASS must also hold at p0 ≥ 0.6.
- MUST-FIX 3 (classifier tested only at φ = π/2): accepted; n = 3 refine-all comparison at π/6 and 3π/2 before the run,
  and an audit of skipped roots with p0_cls in [0.3, 0.4) after it.
- SHOULD-FIX 4 (re-evaluating H at E0): accepted (cached). Runtime estimate added.
- SHOULD-FIX 5 (atomic save, duplicate assert): accepted.
- SHOULD-FIX 6 (flat control, speed vs p0, excluded counts, swap parity, coin 17 has 4 K): accepted.
- Not done: M(K) anchor in the code (the reviewer's value is recorded above as descriptive).

## P1b3 Amendment A1 and P1b4 pre-run review (fresh reviewer, 2026-12-17 ~16:35)
Reviewer findings (summarized) and my responses:
1. MUST-FIX: `p1b3r.py analyze` calls `p1b3.analyze`, which shows dropped cells as measured (n_K 0, rms 0) under a plain
   "FAIL". **Done:** new `experiments/p1b3r_analyze.py` (kept cells must be complete, 11 flat jobs present, audit read;
   dropped cells labelled "stopped for futility"; frontier on kept φ only; verdict INCOMPLETE / VOID / FAIL / bars met).
   A separate file, because p1b3r.py is the main module of the running pool (spawn re-imports it per task).
2. NOTE: cut is sound; table recomputed (11π/6: 0.111, not 0.112); fastest tight root at any dropped φ is 0.089 < 0.199.
   **Recorded** in A1.
3. SHOULD-FIX: back the coin-17 assumption with data. **Done:** P1b2 at π: 0.041 (17) vs 0.043 (46); I checked
   runs/P1b2_composite/analysis.json myself.
4. NOTE: keys and resume correct (83 kept jobs = 8 × 6 + 4 × 6 + 11; 30 of them already done, 53 left). No action.
5. NOTE: flat control may test little (in P1b2 every flat root failed the gap test). **Recorded** in A1; the new
   analysis reports per-φ flat counts (roots, refined, good, tight).
6. NOTE: run started 1 min before the A1 commit; frontier pooled dropped φ. **Recorded**; frontier now kept φ only.
7. SHOULD-FIX: six certified families, not five; 46/49 Δy 0.082. **Done** in the P1b4 prereg.
8. SHOULD-FIX: audit only on coin 26 and 8 jobs. **Done:** 1 K × 4 φ × 3 coins (12 jobs); classifier error per coin.
9. SHOULD-FIX: analyze has no completeness or audit check. **Done:** INCOMPLETE / VOID verdicts.
10. SHOULD-FIX: `windows()` rewrites the shared windows.json non-atomically while P1b3 jobs read it, and adds a pool.
   **Already safe:** the P1b4 chain starts the windows step only after the P1b3 run, audit and analysis end. I did not
   edit p1b2.py (workers re-import it). Stated in the prereg.
11–13. NOTEs (φ choice fine, about 6 independent tries; memory as P1b3; "0.35–0.45×" only at kept φ). **Recorded**.
14. NOTE: no smoke test on a new coin. **Done:** `p1b4.py smoke` (n = 3, 2 K, 2 φ, each new coin, classifier vs
   refine-all), run before the main run; the chain stops if it fails.
Not verified by me: `p1b4.py analyze` and `p1b3r_analyze.py` have only been syntax-checked; they run on real data at the end.

## P1c pre-run review (fresh reviewer, 2026-12-18 ~12:30)
Reviewer findings (summarized) and my responses:
- NOTEs that hold: W_mask unitary; the bound-state condition on the d × d block Π H Π is correct (the full 576 block
  would give fake roots at φ = π); the masked psi / V / derivative code is consistent; NV exact; window still valid.
1. MUST-FIX: wrong step-order wording. U = PT·S(k)·C, so in the W basis the label n_i is the shift just made; "same"
   picks pairs that just moved together, not pairs that will. **Checked and agreed:** U_s(k) = diag(e^{−ik·n}) G with
   G = U_s(0), to 1e−15. **Done:** reworded; added forward masks Π_f = (G†⊗G†)Π(G⊗G) (same_f, opp_f, perp_f) through a
   general projector in PairPi (`proj`, rotated Z1I/Z2J, rotated chi); weakened the FAIL meaning.
2. SHOULD-FIX: memory about 1 GB per perp process, not 230 MB. **Done** in the prereg; free memory checked before the run.
3. SHOULD-FIX: replication rule unclear. **Done:** the same cell must pass both bars at both cuts on seed 2; the n = 12
   rule is stated (tight at both K, rms within 15 % of n = 8 on the same 2 K).
4. SHOULD-FIX: a FAIL could come from excluded roots. **Done:** analyze reports excluded tight roots per K and labels
   cells whose bar 1 fails only by exclusion.
5–6. SHOULD-FIX: tests 2 and 3 could pass with nothing checked. **Done:** asserts > 0 roots per mask in both.
- NOTE p0_mask formula check: **added** to test 3. NOTE NV compared with ==: **done**, np.rint. Other NOTEs recorded.
