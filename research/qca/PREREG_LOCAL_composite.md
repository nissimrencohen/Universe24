# PREREG (local) P1: can a coin carry both a gapped two-particle continuum and a fast light cone? (v2, after pre-run review 1)

Branch `research/local-composite`. Separate research law (`qca/`), Engine untouched. v1 was committed in 62b15d4; v2 fixes the review-1 MUST-FIX items (`REVIEW_LOCAL_composite.md`). Written 2026-12-13, before any search run. Run so far: the probes of review 0 and review 1, the implementation tests, the calibration (seeds 4000–4009 only), and a 2-restart × 40-evaluation smoke test of the driver.

## Why this could be significant

* "Mass" in the proposal needs a massive object. Round 6 (cloud) studies the one-particle Dirac mass. A different route is a **composite**: two particles bound into one object.
* A true (non-decaying) two-body bound state at total momentum K needs a gap in the two-particle continuum {E_a(k) + E_b(K − k)}. Generic coins have none (≤ 1.3e−3 rad, `local_probes/cont_cover.py`). Near the flat-band coins R_h there is a large gap, but the particles there barely move.
* Review 1 (spectral flow, S1; finite-volume argument): once a real gap exists, an on-site interaction of some strength puts bound states into it. So **the gap is the whole obstacle**, and the open question is the trade-off: **can the same sectors that carry a gap also carry a light cone as fast as a typical coin?**
  - If yes: true composites and fast particles coexist in the same sectors. That justifies a two-body round (P1b). Because binding itself is then automatic, P1b's bar must test the composite's dispersion, rest gap, mass, speed against its constituents, and localisation length, not just "an eigenvalue in the gap".
  - If no (within budget): composites exist only in the slow, near-classical caged corner. That is a no-go-type statement for this route to mass.
* Why the answer is not known: F47 makes the 18 k = 0 quasi-energies free, separate from the first-order speeds. But speed also widens the bands across the zone. Review 1's probes along straight lines show gaps that survive to ε ≈ 0.3 while the spinor speed reaches about 0.12, half of the bar. So neither PASS nor FAIL is predictable.
* Not significant by itself: P1 is a feasibility map. The significance bar of this line would be met only by P1b, pre-registered separately and only if P1 passes. A PASS would be new only as a fact about this law (related known physics: bound pairs in interacting quantum walks, Ahlbrecht et al. 2012; repulsively bound pairs, Winkler et al. 2006; flat-band caging, Vidal et al. 1998; references from review 1, not checked by me).

## Law and measures

* U(k) = P_T D(k) C (`qca/dispersion.py`); C covariant. L_z (left multiplication by the central −1, index 14) commutes with U(k) and with N′ (both checked to ≤ 3e−15). Sectors v (vector) and s (spinor), 24 + 24. Every covariant coin is block-diagonal: the v block and the s block have separate parameters.
* Sector pairs σ ∈ {ss, vv, vs}. A same-cell interaction keeps each particle's L_z, so a gap in one σ is enough for that σ.
* **Gap (primary): K = 0** (the same as K = π(1,1,1), since U(k + π(1,1,1)) = −U(k)). A gap at one K would give a composite at one momentum only, so K = 0 is the registered momentum.
  - **Certified gap** = G_96(σ) − 4π/96, where G_n(σ) is the largest empty arc of {w_a(k) + w_b(−k)} over the n³ grid (a in σ₁, b in σ₂). Rigorous: every n_g = ±e_i, so dU = −i(dk·N′)U with ‖dk·N′‖ = ‖dk‖_∞. Eigenphase branches are 1-Lipschitz in the ∞-norm, each true continuum point lies within 2·(π/n) of a grid sum, and the arc shrinks at both ends. Bin resolution 7.7e−4 rad, counted against the arc.
  - Descriptive: the fraction of the 8³ grid's K values (up to rotations) with an uncertified gap ≥ 0.05 at n = 24, for every coin that passes.
* **Speeds, only in the sectors of σ** (for vs: each of v and s separately):
  - v_rms,s = RMS of |∇w| over the 24 bands of sector s and a shifted 8³ grid (Hellmann–Feynman with orthonormal complex Schur vectors);
  - cone slope = the largest first-order k = 0 cluster slope in sector s: max over clusters (tolerance 1e−6) and 13 directions of |eig Q(k̂·N′)Q|. Block maxima (F48): spinor 2/3 (G3/2; Weyl 1/3), vector 1/2.
  - v_max over the zone: descriptive only (review 1: it is not bounded by 1/3).
* **Calibration (frozen now, `runs/P1_composite/calibration.json`, same estimator, seeds 4000–4009):** median v_rms,v = 0.2599, v_rms,s = 0.2536; median cone slope v 0.386, s 0.413; median v_max v 0.617, s 0.627.

## Hypothesis and bar (fixed now)

**H-P1. PASS iff, for at least one σ, the search finds ≥ 3 distinct coins**, each with all of:
* certified K = 0 gap ≥ 0.05 rad;
* v_rms,s ≥ the frozen median for every sector s of σ (0.2599 for v, 0.2536 for s);
* cone slope ≥ 0.25 for every sector s of σ.

"Distinct": phase distance ≥ 0.1, where d(C, C′) = mean over the sectors of σ of min_φ ‖C_s − e^{iφ}C′_s‖_F/√24. This removes global and per-sector phases, and the pairs R_{zh} = L_z·R_h.

Stated expectation: none with confidence. My guess is FAIL: the speed bar is a typical coin's speed, and the probes reach only half of it while the gap survives.

**Descriptive (always reported):** for each σ, the front of the largest certified gap against min_s(v_rms,s / bar), for the optimizer (arm A) and for the naive lines (arm B) side by side.

**Wording of a FAIL:** "not found within the registered budget, near 4 inequivalent flat starts". The search cannot prove non-existence.

## Search (fixed now; `experiments/p1_search.py`)

* Parametrisation: C = R_h·exp(i P_σ H P_σ), H = Σ_s y_s B_s, y ∈ R^48, P_σ the projector on the sectors of σ (the other sector stays R_h and is not measured). ss and vv each use 24 effective parameters, vs uses 48.
* **Arm A (optimizer).** 3 σ × 4 inequivalent flat starts h ∈ {2, 5, 11, 20} × 4 random initial directions = 48 restarts (rng 5000 + 100·σ + 10·start + direction). (1+8) evolution strategy, initial step 0.05, step × 1.5 on success, × 1.5^(−1/4) otherwise, clipped to [1e−3, 1]; at most 3000 evaluations per restart.
  - Objective: F = min(gap term, speed terms), each capped at 1.5. Gap term = antipodal surrogate / 0.20, where the surrogate is π − (W_σ₁ + W_σ₂)/2 and W_s is the smallest arc holding spec(U_s(k)²) on an 8³ grid with a random shift at every evaluation (review 1 S2, S3a). Speed terms = v_rms,s (6³ shifted grid) / frozen median and cone slope / 0.25, per sector of σ.
* **Arm B (naive baseline).** Straight lines C = R_h·exp(iε P_σ H_seed P_σ), seeds 4000–4009, ε = 0.05 … 1.00 step 0.05, for every σ and flat start. Same measures.
* **Candidates for certification:** for each restart, its final point and up to 3 points that reached F ≥ 1 (first, middle, last). Speeds are re-measured at n = 8 first; the n = 96 certificate is computed only if every speed bar is met (otherwise the coin cannot pass).
* Arm C (F47 bunching with a reduced search over cluster bases, review 1 S3c): **not done**. Review 1's probe of plain bunching gave K = 0 gaps of only 0.012–0.035 rad. A reduced search is more code than this round justifies. Stated.

## Controls (registered; `experiments/p1_tests.py`, all must pass before the run)

* [L_z, U(k)] = 0; sector bases orthonormal 24 + 24.
* Hellmann–Feynman velocities vs central differences ≤ 1e−5.
* Flat coins R_h: sector-resolved gap π within 2 bins, all speeds and cone slopes 0. (v1 said π/2, which mixes the sectors; corrected after the implementation test, before any search.)
* Generic coins 4000–4002: G_8 ≤ 0.05 rad.
* Review 1's trivial coin (P_v C_4000 + P_s R_2): spinor v_rms and cone slope 0, so it fails the v2 bars.
* Sector v_rms values combine to the all-band v_rms; phase distance of L_z R_h to R_h ≤ 1e−6.
* Certificate's grid gap equals the K = 0 value of the independent `continuum_gaps` code at n = 24.

## Run conditions

* After the L2 chain ends (one heavy job at a time). 16 processes, single-threaded BLAS. Estimate: about 1 s per evaluation per process on a busy CPU (smoke test), so about 1–2 h for arm A on an idle CPU; certificates take minutes each (n = 96: 8.8e5 k-points).
* Outputs in ignored `runs/P1_composite/`.

## Not done (stated)

* No interaction is simulated in P1 (that is P1b).
* Gaps at K ≠ 0 are descriptive only.
* The infinite-volume rigour of the spectral-flow argument (review 1 S1) is not proved here.

## Result note (2026-12-13/14, after analysis): H-P1 PASS (17 ss / 11 vv / 10 vs); break-it review: PASS stands
* Registered descriptive (computed late, `experiments/p1_kcover.py`, `runs/P1_composite/kcover.json`): the fraction of the
  8³ K grid with uncertified gap ≥ 0.05 at n = 24, for the top coin per σ: ss 1.00 (min 0.405), vv 1.00 (min 0.249),
  vs 1.00 (min 0.264). The gap is almost K-independent. Builder reading (not checked): it comes from gaps in the
  single-particle sector spectra, so the two-particle gap exists at every K.
