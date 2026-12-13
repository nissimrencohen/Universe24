# PREREG P1b: mobile composites from an on-site interaction on P1 coins

_v1, 2026-12-14, branch `research/local-composite`. Written after P1 passed (17/11/10 coins, break-it review: stands) and
before any P1b measurement. Only code tests and timings were run (below)._

## Question
P1 found coins with a large two-particle continuum gap at every K, and fast constituents. Add an on-site interaction.
Is there a **tightly bound composite that is also mobile** (its speed comparable to its constituents), at every K?
Binding alone is automatic (spectral flow), so it is not the question.

## Model
* Two distinguishable particles in sectors σ (ss, vv, vs). Step V = W (U ⊗ U), W = exp(iφ P₀), P₀ = projector on
  x₁ = x₂ (all 24 × 24 internal states of σ).
* Coins: the top certified coin per σ from P1 (`analysis.json`, distinct[0]). φ ∈ {π/2, π}.
* Method (`experiments/p1b_core.py`): for total momentum K and λ = e^{−iE} in a continuum gap,
  P₀U₂(λ−U₂)⁻¹P₀ = −½ − (i/2)H(E), H Hermitian (576 × 576), increasing in E. Bound states: h_j(E) = cot(φ/2).
  Contact weight (exact, from the slope): p₀ = |ψ(r=0)|²/‖ψ‖² = 1/(2 sin²(φ/2) h′_j(E)).
* Test (`p1b_tests.py`): at n = 2, K = 0, φ = π/2 the Green-function branch count equals brute-force diagonalisation
  of V (288 = 288). Root-by-root energy comparison still to be run (it must agree to 1e−7 before the run).

## Numerics
* Relative-momentum grid n = 8; scan E on 80 points per gap (every gap of width ≥ 0.2), all eigenvalues h_j(E);
  roots and slopes by linear interpolation of each sorted eigenvalue curve.
* K path on the 8³ grid: Γ→X→M→Γ→R, 17 points (steps 2π/8).
* Convergence check (registered): at K = 0, n = 12 vs n = 8, the root count per gap within 10% and the sorted
  energies of the 10 deepest roots within 0.01. If it fails, report P1b as "not converged at n ≤ 12" (FAIL).

## Readouts
* At each K and gap: sorted bound energies E_1 < E_2 < … A **composite band** b = the b-th root of a gap, kept only if
  present at all 17 K.
* Composite speed v_b = max over path steps of |ΔE_b|/|ΔK|; bandwidth W_b = max − min of E_b over the path.
* Constituent speed = v_rms of σ's sectors from P1 (ss 0.385; vv 0.328; vs 0.299 / 0.311).

## H-P1b
**PASS iff, for at least one coin and one φ, some composite band has all of:**
1. tightly bound: p₀ ≥ 0.5 at every K;
2. mobile: v_b ≥ 0.5 × constituent v_rms (the smaller of the two sectors for vs) and W_b ≥ 0.2;
3. the convergence check passed.

Otherwise FAIL ("bound composites are heavy" or "not converged").

## Controls
* φ → 0: no roots (test).
* Flat coin R_h (h of the same coin), same φ: descriptive. It shows how mobile a composite is with zero-speed constituents.
* Brute-force n = 2 equality (test, above).

## Why this could matter, and why it may not
* Could: P1 + P1b would give, inside this law, a gapped continuum of fast particles **and** a fast, tightly bound
  composite, which is the minimum for "particles made of particles" in Universe24-Q.
* May not: bound pairs in interacting quantum walks are known (Ahlbrecht et al. 2012, 1-D). The result is new only as a
  fact about this law. Note: a same-site pair whose two labels hop in the same direction moves one site per step,
  so tightly bound pairs need not be heavy. Expectation guess: PASS for ss is plausible; uncertain.

## Cost
* One H(E) at n = 8: about 10 s with 4 threads under load. About 2 gaps × 80 × 17 K ≈ 2700 evaluations per (coin),
  φ-independent (the same scan serves every φ). About 3 × 2700 × 4 s ≈ 9 h on the full CPU. Run after the L2 queue,
  or in place of the lowest-value L2 runs (HA, E2n) if the reviewer agrees.
