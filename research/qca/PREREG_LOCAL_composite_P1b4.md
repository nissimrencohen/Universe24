# PREREG (local) P1b4: are tight pairs slow on every certified coin?

Branch research/local-composite. Written 2026-12-17, before any P1b4 measurement. Engine unchanged.

## Why this could be significant
- P1b2 (3 coins, φ = π/2, π) and the P1b3 interim look (coin 46, 11 φ) find tight pairs (p0 ≥ 0.5) at only about
  0.35–0.45 × the constituent rms speed, so about 0.55 × a free pair. Every tested coin so far comes from two of the
  five H-W2 coin families (h = 20: idx 46; h = 5: idx 21, 17).
- If one of the remaining certified families gives tight pairs at least as fast as a free pair, then "composites can
  keep up" is a property of some coins and P1b2/P1b3 just picked the wrong family. That would be a real positive result.
- If all fail, the slowness is a general property of all certified coins (a stronger negative result than P1b2).

## Prior expectation (stated before running)
- FAIL is likely (my guess: > 85 %). A tight pair moves mainly by second-order (pair) hopping, which is slower than
  single-particle hopping. P1b3's best φ gives 0.11–0.12 vs a bar of 0.199 on coin 46.

## Design
- Coins (certify.json idx): **26 (h = 11), 38 (h = 11), 34 (h = 11)**. These are all H-W2 coins (certified window
  ≥ π/3) that are not near copies of a tested coin: 49 ≈ 46 and 37 ≈ 34 (y vectors equal within about 0.05), 24 = 21.
- φ ∈ {π/6, π/3, 5π/3, 11π/6}: the four fastest φ in the P1b3 interim table (mean rms 0.106–0.114, others ≤ 0.097).
  This choice uses coin-46 data; it is a choice of where to look, not a tuned bar.
- 8 K per (coin, φ), the P1b2/P1b3 K set (seed 1). n = 8. 96 jobs, 12 processes.
- Window: the certified n = 192 window of each coin (`p1b4.py windows`, same code as P1b2), computed before the run;
  the run asserts width ≥ π/3.
- Everything else as P1b3 (same job function, imported unchanged): roots by the Green-function form in the window,
  classifier p0 from the exact slope (refine if ≥ 0.4), Newton with exact slope, residual ≤ 1e−6, gap ≥ 1e−8.
- Audit: every root with p0_cls in [0.3, 0.4) refined on 2 K × 4 φ of coin 26; none may be tight.

## Bars (H-P1b4) — identical to P1b3
- **PASS (pending replication)** iff for some (coin, φ): (1) tight roots at every K, and (2) mean over K of the per-K
  tight CM rms ≥ v_rms/√2 of that coin (v_rms from `sector_speeds(C, 's', n = 16)`), both with p0 ≥ 0.5 and p0 ≥ 0.6.
  Then before any claim: fresh K set (seed 2, 8 K), n = 12 convergence (2 K), and a fresh break-it review.
- Otherwise **FAIL: tight pairs are slower than a free pair on all five certified coin families** (together with P1b2,
  P1b3).
- Look-elsewhere: 3 coins × 4 φ = 12 tries, each judged on 8 per-K values.
- A non-zero audit count voids the run (the classifier then must be dropped and the run repeated with refine-all).

## Compute and outputs
- Estimate: 0.4–1.1 h per job (P1b3 interim at these φ) → about 70 CPU-h, about 6 h on 12 processes, plus windows
  (3 coins at n = 192) and the audit. Starts when the P1b3 amendment run ends, so the cores stay busy.
- Outputs in ignored runs/P1b4_composite/ (p1b4_runs.json, audit.json, analysis.json, logs).

## Not verified before the run
- The windows of 26, 38, 34 at n = 192 are recomputed here; H-W2 gave 1.0720, 1.0597, 1.0582.
- Constituent speeds of these coins at n = 16 have not been looked at.
