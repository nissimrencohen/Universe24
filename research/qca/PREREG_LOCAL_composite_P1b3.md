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

## Amendment A1 (2026-12-17 16:24, after an interim look; non-binding futility cut)
- **Why.** The run started 05:46 with an 8 h estimate. At 16:21 only 47 of 143 jobs were done (99.8 CPU-h): jobs at
  φ near π take 3–5 h each (many roots near p0 0.5 are refined). The full sweep needed about 20 h more.
- **Interim look (coin 46 only, partial K; constituent v_rms 0.2812, bar = free pair 0.1988).**

  | φ/π | K done | min tight/K (0.5) | mean per-K rms (0.5) | mean rms (0.6) | max speed | h/job |
  |---|---|---|---|---|---|---|
  | 1/6 | 6 | 17 | 0.106 | 0.117 | 0.214 | 0.43 |
  | 2/6 | 5 | 52 | 0.113 | 0.118 | 0.218 | 1.12 |
  | 3/6 | 5 | 48 | 0.097 | 0.097 | 0.159 | 1.97 |
  | 4/6 | 4 | 5 | 0.047 | 0.020 | 0.089 | 2.80 |
  | 5/6 | 3 | 2 | 0.059 | 0 (none) | 0.077 | 4.87 |
  | 6/6 | 3 | 8 | 0.046 | 0 (none) | 0.069 | 4.95 |
  | 7/6 | 3 | 6 | 0.049 | 0 (none) | 0.078 | 4.89 |
  | 8/6 | 4 | 13 | 0.041 | 0.030 | 0.088 | 2.84 |
  | 9/6 | 4 | 48 | 0.097 | 0.097 | 0.161 | 1.97 |
  | 10/6 | 5 | 51 | 0.114 | 0.122 | 0.224 | 1.10 |
  | 11/6 | 5 | 12 | 0.112 | 0.150 | 0.210 | 0.35 |

- **Decision.** Drop φ ∈ {4, 5, 6, 7, 8}·π/6 for both coins: interim mean rms ≤ 0.06 (≤ 30 % of the bar) and no tight
  root at the 0.6 cut for 5–7·π/6. Finish φ ∈ {1, 2, 3, 9, 10, 11}·π/6 for both coins (all K) and the full flat control.
  The audit runs on the kept φ only (3 K × 6 φ). Driver: `experiments/p1b3r.py` (same job function, same output file,
  finished jobs reused; 12 jobs in progress at the stop were lost).
- **Effect on the verdict.** A cut can only remove chances to PASS, so it cannot make a false PASS. Dropped cells are
  reported as "stopped for futility", not as measured FAILs. Even at the best kept φ the interim gap is large
  (0.11–0.12 vs 0.199), so a PASS is very unlikely; the remaining value is the replication on coin 17 and the flat control.
- **Not verified.** Coin 17 has no P1b3 data yet; I assume it behaves like coin 46 at the dropped φ. Data behind this:
  in P1b2 at φ = π the mean per-K rms was 0.041 (coin 17) vs 0.043 (coin 46); at π/2, 0.105 vs 0.098. The interim
  numbers use incomplete K sets.
- **A1 review (fresh reviewer, 2026-12-17; full text in REVIEW_LOCAL_composite.md).** The cut is sound: the reviewer
  recomputed the table (only change: 11π/6 rms 0.111, not 0.112) and found that the fastest single tight root at any
  dropped φ is 0.089, below the bar 0.199, so the unfinished K could not reach a PASS. MUST-FIX: `p1b3.analyze` would
  show dropped cells as measured (n_K 0, rms 0). Fixed: the verdict now comes from `experiments/p1b3r_analyze.py`
  (completeness asserts on the 12 kept cells and 11 flat jobs; dropped cells labelled "stopped for futility"; the
  speed-vs-p0 frontier uses kept φ only; output analysis_A1.json). The chain's `p1b3r.py analyze` output
  (analysis.json) is superseded. Timing: the reduced run started 16:24:30, the A1 commit is 16:25:38 (no result can
  arrive in that minute). The flat control may test little: in P1b2 every flat root failed the gap test.


## Result (2026-12-18 03:46; run 2026-12-17 05:46 → 2026-12-18 01:31 incl. the A1 restart, audit to 03:46)
- **H-P1b3: FAIL on the 6 kept φ (both coins); 5 φ stopped for futility (A1).** Verdict from
  `experiments/p1b3r_analyze.py` (analysis_A1.json); the chain's analysis.json is superseded.
- Tight roots exist at every K at all kept φ (bar 1 met). Bar 2 fails everywhere, at both cuts:

  | φ/π | coin 46 rms (0.5 / 0.6) | coin 17 rms (0.5 / 0.6) |
  |---|---|---|
  | 1/6 | 0.107 / 0.121 | 0.116 / 0.118 |
  | 2/6 | 0.112 / 0.117 | 0.129 / 0.134 |
  | 3/6 | 0.098 / 0.098 | 0.105 / 0.105 |
  | 9/6 | 0.098 / 0.098 | 0.105 / 0.105 |
  | 10/6 | 0.115 / 0.123 | 0.131 / 0.138 |
  | 11/6 | 0.109 / 0.111 | 0.121 / 0.131 |
  | bar (free pair) | 0.199 | 0.202 |

- Best cell: coin 17, φ = 5π/3: 0.131 (0.138 at p0 ≥ 0.6) = 65–68 % of the bar; ratio to the constituent rms 0.35–0.46.
  Max single tight-root speed 0.225 (constituent v_max 0.46). φ and 2π − φ agree within about 0.01.
- Speed vs p0 (kept φ, all refined good roots) is **not monotone**: rms 0.09 (p0 0.5–0.6), 0.11–0.12 (0.7–0.8),
  0.13–0.15 (0.8–0.9), then 0.07–0.08 (0.9–1.0). The bulk at p0 0.4–0.5 (spread states) is slow (0.01–0.02).
- Audit (3 K × 6 φ, coin 46): 568 skipped roots refined, 0 tight, max p0 0.3993. Classifier valid.
- Excluded roots in judged cells: 0. Swap parity of tight roots: mixed (both signs at every φ).
- **Flat control tested nothing:** all 528 roots per φ were refined and all failed the gap test (hgap < 1e−8, the
  flat coin is degenerate), as the A1 review warned. It cost about 50 CPU-h (4–5 h per job). Not a valid control.
- Meaning: across 11 on-site interaction strengths and 2 coin families, tight pairs move at about 0.5–0.7 × a free pair.
  Together with P1b2: no tested (coin, φ) gives composites that keep up. P1b4 tests the other 3 certified families.
