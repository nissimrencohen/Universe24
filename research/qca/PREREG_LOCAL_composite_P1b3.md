# PREREG (local) P1b3: does any on-site interaction strength give fast tight pairs?

Branch research/local-composite. v2 after the pre-run review (2026-12-17), before any P1b3 measurement.
Only a code test (same K as P1b2's prefilter check) was run. Engine unchanged.

## Why
- P1b2 (FAIL): at φ = π/2 and π, tight pairs (p0 ≥ 0.5) move at a CM rms of 0.03–0.11, about 0.35× the constituents'
  v_rms and half a free pair's, on three distinct coins. At π/2 there are exactly 48 tight roots per K (p0 ≥ 0.7).
- P1b2 tested two values of φ only. This scan asks: is "tight pairs are slow" true for every on-site interaction
  strength, or is there a φ where tight pairs reach the free-pair speed?
- Why it could matter: a PASS would give a fast, tightly bound composite in a gapped law of fast particles (see P1b2
  "Why"). A FAIL across all φ turns P1b2 into a general statement for on-site interactions in this law: binding costs
  speed (a frontier, reported as speed vs φ and vs p0). Both outcomes are informative.
- Expectation: FAIL; this is **mostly predictable** (review): in P1b2 the p0 ≥ 0.7 roots move at rms ≈ 0.10, the
  p0 0.4–0.5 bulk at 0.005–0.02, and the p0 → 1 limit (contracted walk M(K) = mean_k U(k) ⊗ U(K−k), the same for every φ;
  computed by the reviewer at 1 K: rms 0.02, max 0.06) is slow too. So the run is mainly a **map** of tight-pair speed
  vs φ and p0; a PASS could only come from loosely bound roots near p0 = 0.5.

## Model, roots, readouts
- As P1b2 (PREREG_LOCAL_composite_P1b2.md, v2): two distinguishable particles in sector s, W = 1 + (e^{iφ} − 1)P0,
  roots inside the certified window (windows.json of P1b2), exact ψ, p0 from ψ, CM velocity (v1 + v2)/2 by
  Hellmann–Feynman, residual ≤ 1e−6 and hgap ≥ 1e−8 required, constituent v_rms on the shifted n = 16 grid.
- φ ∈ {kπ/6, k = 1 … 11} (attractive and repulsive signs; π/2 and π repeat P1b2 as a check).
- Coins: 46 at the 8 P1b2 K points; 17 (a different family) at the first 4 of them (only 4 K, so bar 1 is easier for 17).
  n = 8. Flat-coin control: 1 K × 11 φ (checks that the velocity code gives ~0 for zero-speed constituents).
- Faster refinement (new code, p1b3.py): at the interpolated root, one exact evaluation of H and dH/dE gives p0 from the
  exact slope; only roots with that p0 ≥ 0.4 are refined (Newton with the exact slope; Brent fallback).
  Test before the run (p1b3.py tests): on the P1b2 prefilter K (all 640 roots refined there), φ = π/2, the tight set must
  match P1b2 exactly (count; energies within 1e−9; speeds within 1e−6), and the classifier error must be < 0.05 on
  refined roots (margin 0.1 to the cut). Also (review MUST-FIX 3): at n = 3, φ = π/6 and 3π/2, 2 K, the classifier path
  finds the same tight set as refining every root (`tests_small`); and after the run an audit refines every skipped root
  with p0_cls in [0.3, 0.4) on 3 K × 11 φ of coin 46 — none may be tight (`audit`).

## Bars (H-P1b3)
- **PASS (pending convergence and break-it)** iff for some (coin, φ):
  1. tight roots (p0 ≥ 0.5) at every sampled K, and
  2. mean over K of the per-K tight CM rms ≥ the free-pair baseline v_rms/√2 of that coin,
  **both also with the stricter cut p0 ≥ 0.6** (review MUST-FIX 2: at φ = π the whole P1b2 tight set was 0.5–0.6).
  Then, before any claim (review MUST-FIX 1: a pass is the best of 22 correlated tries): bar 2 again on a **fresh K set**
  (seed 2, 8 K), the n = 12 convergence check of P1b2 (2 K, counts within max(2, 20 %), rms within 15 %), and a fresh
  break-it review.
- Otherwise **FAIL: tight pairs are slower than a free pair at every tested on-site φ**.
- Look-elsewhere: 11 φ × 2 coins = 22 tries; each judged on a population of per-K rms values.

## Descriptive outputs
- Per (coin, φ): tight roots per K, mean per-K rms (cuts 0.5 and 0.6), max speed, ratio to constituent v_rms, median p0
  of tight roots, swap-parity histogram of tight roots, excluded counts, the p0 classifier histogram of all roots.
  The frontier: tight CM rms vs φ, and speed vs p0 (bins of 0.1) over all refined roots per coin. Flat control per φ.

## Compute
- 143 jobs (12 K × 11 φ + 11 flat), 12 processes. Runtime estimate from the n = 8 test (below); the bulk at p0 0.4–0.5
  is still refined (most of the speed-up is Newton with the exact slope, not the filter). (memory: other programs hold ~20 GB of the 40 GB commit), maxtasksperchild 1,
  retry on MemoryError, numpy-safe JSON, atomic saves, duplicate-job assert, resume after a crash. Outputs in ignored runs/P1b3_composite/.
