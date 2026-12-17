# PREREG (local) P1b2: tight and mobile pairs on the H-W2 coins

Branch research/local-composite. v2 after the pre-run review (2026-12-15), written before any P1b2 measurement. Only code tests, timings and
the window location (below) were run. Engine unchanged.

## Question and why it could matter
- P1b v1 was closed before running: the two-particle window is fixed in E, so with the P1 coins (window ≤ 0.41) a
  bound band could not be fast. H-W2 found coins with a certified all-K window ≥ 1.107 > π/3 and fast constituents
  (v_rms 0.28 at n = 16). That removes the obstruction, but it does not show that fast pairs exist.
- Question: with an on-site interaction, is there a **tightly bound pair** (contact weight p0 ≥ 0.5) at every sampled K
  whose centre-of-mass speed is **at least that of a free (unbound) pair**, v_rms/√2 of the constituents?
- Could matter: a gapped continuum of fast particles **and** a fast, tightly bound composite in one exactly local law
  is the minimum for "particles made of particles" in Universe24-Q. Prior work: bound pairs in interacting quantum
  walks (Ahlbrecht et al., NJP 14, 073050 (2012), 1-D); Thirring QCA (Bisio et al., PRA 97, 032132 (2018));
  repulsively bound pairs (Winkler et al., Nature 441, 853 (2006)); also Krapivsky, Luck, Mallick, J. Phys. A 48,
  475301 (2015) and Lahini et al., PRA 86, 011603 (2012) (review; references not checked). New only as a fact about this law.
- Expectation (guess, stated before the run): a same-site pair whose two labels hop in the same direction moves one
  site per step, so tight pairs need not be heavy. I expect bar 1 to pass and bar 2 to be uncertain.

## Model (unchanged from P1b v1, `p1b_core.py`)
- Two distinguishable particles, both in the spinor sector s (σ = ss). Step V = W (U ⊗ U), W = 1 + (e^{iφ} − 1) P0,
  P0 = projector on x1 = x2 (all 576 internal states). φ ∈ {π/2, π}.
- Coins (fixed): certify.json indices 46, 21, 17: three distinct H-W2 coins that pass (windows 1.107, 1.103, 1.094).
  v1 had 24, which is the same coin as 21 (y equal to 0.003; review MUST-FIX 2). 49 is the same family as 46.
- Control: flat coin R_h with h of coin 46 and y = 0 (constituents have zero speed), 4 K, descriptive.
- Bound states at total momentum K: E in the window with an eigenvalue of H(E) = cot(φ/2) (Green-function form,
  checked against brute force in P1b v1).

## What is new against the P1b v1 review (its MUST-FIXes)
- **Window:** roots are searched only inside the **certified all-K window**, located on an n = 192 grid of U_s²
  phases with 8192 conservative bins plus 2π/192 Lipschitz slack per side (as H-W2). So every root is a true bound
  state of the finite-n problem, not a state in the n = 8 grid gap. (`p1b2.py windows`, `windows.json`.)
- **No band index:** no sorted-root tracking across K. Each root gets its own exact quantities:
  - root E by Brent to 1e−12 on the exact H(E) (no interpolation);
  - the bound vector ψ(k) = (λ − U₂)⁻¹ χ, residual ‖Vψ − λψ‖/‖ψ‖ (must be ≤ 1e−6, else not counted);
  - contact weight p0 = |ψ(r = 0)|²/‖ψ‖² directly from ψ (no slope formula, so degeneracy does not bias it);
  - pair velocity: on the finite grid, dE/dK at fixed k1 twists particle 2 only (review MUST-FIX 1). So v2 = Re(i⟨ψ|W(1 ⊗ ∂U)U₂|ψ⟩/λ‖ψ‖²),
    v1 the same with ∂U on particle 1, and the **centre-of-mass velocity v = (v1 + v2)/2**. In infinite volume v1 = v2
    for a bound state; |v1 − v2| is reported per root as a finite-size flag.
  - roots with an H-eigenvalue gap (hgap) < 1e−8 are excluded (degenerate multiplets), and counted.
  - contact swap parity ⟨χ|SWAP|χ⟩ of each tight root is reported (the particles are distinguishable here).
- **Like with like:** pair speed is |v| (2-norm, as the constituent estimator); rms to rms; constituent v_rms by the
  P1 estimator on the registered shifted n = 16 grid (review SHOULD-FIX 7).
- **Generic K:** K points are random (seed 1), so symmetry degeneracies are not expected; the eigenvalue gap of H at
  each root (hgap) is reported.
- Speed-up, registered: a root whose bracket estimate of p0 (from the slope of the sorted eigenvalue) is below 0.3 is
  counted but not refined. Checked before the run (review MUST-FIX 4): one K at n = 8 with every root refined; the run
  goes ahead only if no tight root has p0_est < 0.3.

## Numerics
- Main: n = 8 relative grid (512 k1 points), 8 random K per coin, E scan on 64 points per window, both φ.
- Convergence: coin 46 at the first 2 of the same K, n = 12.
- Constituent speed: P1 estimator `sector_speeds(C, 's', n = 16)` with its registered shift, per coin (v_rms, v_max).

## Bars (H-P1b2)
**PASS iff for at least one coin and one φ all three hold:**
1. **Tight at every sampled K:** at each of the 8 K, at least one root with p0 ≥ 0.5, residual ≤ 1e−6, hgap ≥ 1e−8.
2. **As fast as a free pair:** the mean over the 8 K of the per-K rms of tight-root |v| ≥ v_rms/√2 of the constituents
   (two independent particles have CM rms v_rms/√2). v1 had 0.5 × v_rms, which is below the free-pair baseline
   (review SHOULD-FIX 5); per-K averaging stops K points with many roots from dominating (SHOULD-FIX 6).
3. **Converged** (coin 46 only; a PASS needs coin 46, or a re-run of the check for the passing coin before any claim):
   at both K, n = 8 vs n = 12: number of tight roots within max(2, 20 %), and their |v| rms within 15 %.

Otherwise **FAIL**: "tight pairs are slower than a free pair" (bar 2), "no tight pairs at every sampled K" (bar 1),
or "not converged" (bar 3). Note: p0 ≥ 0.5 is near the bulk of the p0 distribution at small n (review: n = 4 roots
have p0 0.40–0.59), so the p0 histogram at n = 8 and n = 12 is reported with the result.
A PASS is called significant only after a fresh break-it review.

## Look-elsewhere
- 3 coins × 2 φ = 6 tries, each judged on a population (8 per-K rms values), not on one root.

## Descriptive outputs
- Per (coin, φ): tight roots per K, tight |v| rms and max, ratio to constituent v_rms and v_max, all-root counts,
  p0 distribution, residuals, hgap. Tight-root speed vs p0.

## Controls and tests (run before the measurement; must pass)
- n = 2 brute force (`p1b2.py tests`), 2 random K × 2 φ: every root in the window equals a brute-force eigenvalue of
  V to 1e−8 (counts equal). Velocities: v2 and v1 from Hellmann–Feynman equal central finite differences (step 1e−5)
  of the Green-function root on the same sorted index (v2: move K; v1: move K and shift the k1 grid) to 1e−5, on the
  4 tightest and 2 more roots per case (v1's test skipped every root at n = 2 because roots are 2-fold degenerate there).
- Prefilter check (`p1b2.py prefilter`), above.
- φ → 0: no roots (P1b v1 test).

## Compute
- 30 jobs (24 main + 2 convergence + 4 flat control), 16 processes, EcoQoS opt-out. One H(E) ≈ 1 s at n = 8, ≈ 3–4 s at n = 12.
  Estimated 2–3 h wall time. Outputs in ignored runs/P1b2_composite/.

## Pre-run checks (2026-12-15, before the main run)
- Windows (n = 192): coin 46 width 1.1080 (H-W2 1.1073 with one more bin), 21: 1.1034, 17: 1.0950; flat46: 3.0754.
- n = 2 brute force: roots equal to 1e−12 (counts equal). Velocity test moved to n = 3: at n = 2 every root is exactly
  2-fold degenerate (288 of 575 H gaps < 1e−8; none at n = 3 or n = 8), so a finite difference along one sorted branch
  gives 0 for v1 there (first test run failed for this reason, not for a code error). At n = 3, HF v1 and v2 = FD to 2.6e−9.
- Prefilter check (coin 46, first main K, n = 8, all 640 roots of both φ refined): 57 tight, **0 lost by the prefilter**
  (smallest p0_est of a tight root 0.44 > 0.3; max |p0_est − p0| 0.08); residual ≤ 2.2e−12; min hgap 1.2e−5;
  median |v1 − v2| 1.7e−4. p0 histogram (bins of 0.1): [0,0,5,11,567,9,0,18,15,15]: the bulk sits at 0.4–0.5, and a
  separate group of 48 roots has p0 ≥ 0.7 (0.6–0.7 is empty). The p0 = 0.5 cut sits at the upper edge of the bulk:
  9 of the 57 tight roots are borderline (0.5–0.6). Tight-root speeds will also be reported for p0 ≥ 0.7 (descriptive).
- Disclosure: this check computed the full root set of one main K (coin 46) before the run; its velocities were not looked at.
- Engineering: two earlier attempts ran out of memory (commit limit 40 GB, ~20 GB held by other programs) and one
  lost its output to a JSON int64 error. Fixed: one Pair per worker, recycled workers, retry on MemoryError, 12 processes,
  numpy-safe JSON. No result was read from the failed attempts.

## Result (main run 2026-12-15 06:16 → 2026-12-16 06:23, 30 jobs, rc 0; each job ~7.7 h because the bulk of roots has
## p0_est 0.4–0.5 > 0.3, so almost every root was refined)
- **H-P1b2: FAIL — "tight pairs are slower than a free pair".** Bars 1 and 3 pass; bar 2 fails in all 6 tries.
- φ = π/2 (all three coins alike): exactly **48 tight roots at every sampled K**, all with p0 ≥ 0.7 (a separate group;
  0.5–0.7 is empty). Tight CM speed: mean per-K rms **0.098 / 0.106 / 0.105** (coins 46 / 21 / 17), max 0.16;
  free-pair baseline 0.199–0.203; constituent v_rms 0.281–0.287, v_max 0.46. Ratio to constituent v_rms ≈ 0.35.
- φ = π: 6–22 tight roots per K, all borderline (p0 0.5–0.6); CM rms 0.030–0.043, max 0.07.
- Converged (coin 46, 2 K, n = 8 vs 12): φ = π/2 counts 48/48, rms 0.0970/0.0970 and 0.0959/0.0959; φ = π counts
  9/11 and 8/9, rms 0.043/0.039 and 0.053/0.051. No root excluded (residual, hgap). Median |v1 − v2| 1e−4 (π/2), 2e−3 (π).
- Flat-coin control: no tight roots at either φ.
- Reading: in this law, a tightly bound pair moves at about one third of its constituents' rms speed and at half the
  speed of an unbound pair, robustly across three distinct coins. With H-W2 this closes the "fast composite" question
  for on-site interactions at φ ∈ {π/2, π}: the window allows fast composites, but these pairs are slow. Not a no-go
  for other interactions or φ.
