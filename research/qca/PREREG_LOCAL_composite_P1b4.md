# PREREG (local) P1b4: are tight pairs slow on every certified coin?

Branch research/local-composite. Written 2026-12-17, before any P1b4 measurement. Engine unchanged.

## Why this could be significant
- P1b2 (3 coins, φ = π/2, π) and the P1b3 interim look (coin 46, 11 φ) find tight pairs (p0 ≥ 0.5) at only about
  0.35–0.45 × the constituent rms speed at the best φ (0.15–0.2 × near φ = π), so at most about 0.6 × a free pair.
  The certified coins form six families: {46, 49}, {21, 24}, {17}, {26}, {38}, {34, 37}; three are tested (46, 21, 17).
- If one of the remaining certified families gives tight pairs at least as fast as a free pair, then "composites can
  keep up" is a property of some coins and P1b2/P1b3 just picked the wrong family. That would be a real positive result.
- If all fail, the slowness is a general property of all certified coins (a stronger negative result than P1b2).

## Prior expectation (stated before running)
- FAIL is likely (my guess: > 85 %). A tight pair moves mainly by second-order (pair) hopping, which is slower than
  single-particle hopping. P1b3's best φ gives 0.11–0.12 vs a bar of 0.199 on coin 46.

## Design
- Coins (certify.json idx): **26 (h = 11), 38 (h = 11), 34 (h = 11)**. These are all H-W2 coins (certified window
  ≥ π/3) that are not near copies of a tested coin or of each other:
  49 ≈ 46 (max |Δy| 0.082), 37 ≈ 34 (0.028), 24 ≈ 21; between 26, 38, 34 max |Δy| is 2.3–3.5.
- φ ∈ {π/6, π/3, 5π/3, 11π/6}: the four fastest φ in the P1b3 interim table (mean rms 0.106–0.114, others ≤ 0.097).
  This choice uses coin-46 data; it is a choice of where to look, not a tuned bar.
- 8 K per (coin, φ), the P1b2/P1b3 K set (seed 1). n = 8. 96 jobs, 12 processes.
- Window: the certified n = 192 window of each coin (`p1b4.py windows`, same code as P1b2), computed before the run;
  the run asserts width ≥ π/3.
- Everything else as P1b3 (same job function, imported unchanged): roots by the Green-function form in the window,
  classifier p0 from the exact slope (refine if ≥ 0.4), Newton with exact slope, residual ≤ 1e−6, gap ≥ 1e−8.
- Smoke test before the run (review SHOULD-FIX 14): at n = 3, 2 K, φ = π/6 and 5π/3, on each of 26, 38, 34, the
  classifier path finds the same tight set as refining every root (energies within 1e−9); else stop.
- Audit: every root with p0_cls in [0.3, 0.4) refined on 1 K × 4 φ × 3 coins (12 jobs, one pool round); none may be
  tight. Also reported: max |p0_cls − p0| per coin over the main-run refined roots.

## Bars (H-P1b4) — identical to P1b3
- **PASS (pending replication)** iff for some (coin, φ): (1) tight roots at every K, and (2) mean over K of the per-K
  tight CM rms ≥ v_rms/√2 of that coin (v_rms from `sector_speeds(C, 's', n = 16)`), both with p0 ≥ 0.5 and p0 ≥ 0.6.
  Then before any claim: fresh K set (seed 2, 8 K), n = 12 convergence (2 K), and a fresh break-it review.
- Otherwise **FAIL: tight pairs are slower than a free pair on all six certified coin families** (together with P1b2,
  P1b3).
- The verdict is **INCOMPLETE** if any (coin, φ) cell lacks one of its 8 K, and **VOID** if the audit finds a tight root.
- Look-elsewhere: 3 coins × 4 φ = 12 tries, each judged on 8 per-K values; φ and 2π − φ give nearly equal rms, so
  about 6 independent tries. The fresh-K replication covers look-elsewhere.
- A non-zero audit count voids the run (the classifier then must be dropped and the run repeated with refine-all).

## Compute and outputs
- Estimate: 0.4–1.1 h per job (P1b3 interim at these φ) → about 70 CPU-h, about 6 h on 12 processes, plus windows
  (3 coins at n = 192) and the audit. Starts when the P1b3 amendment run, its audit and its analysis end (the windows
  step rewrites the shared windows.json non-atomically, and P1b3 jobs read it; review SHOULD-FIX 10).
- Outputs in ignored runs/P1b4_composite/ (p1b4_runs.json, audit.json, analysis.json, logs).

## Not verified before the run
- The windows of 26, 38, 34 at n = 192 are recomputed here; H-W2 gave 1.0720, 1.0597, 1.0582.
- Constituent speeds of these coins at n = 16 have not been looked at.

## Pre-run review (2026-12-17) and changes
- One fresh reviewer; full text and responses in REVIEW_LOCAL_composite.md. Applied: family count (six, not five),
  near-copy distances, audit on all 3 coins, completeness and audit checks in analyze (INCOMPLETE / VOID), classifier
  error per coin, smoke test on the new coins, windows step only after P1b3 ends. Bars unchanged.

## Result (2026-12-18 11:39; windows 03:47–04:12, smoke PASS, main run 04:31:58–10:24:15, audit to 11:39)
- **H-P1b4: FAIL.** Windows: 26: 1.0728, 38: 1.0605, 34: 1.0590 (all ≥ π/3, equal to H-W2 within 0.001).
  Smoke test (n = 3, classifier vs refine-all, 3 coins × 2 K × 2 φ): identical tight sets, |dE| = 0.
- Tight roots at every K in all 12 cells (bar 1 met at p0 ≥ 0.5). Bar 2 fails in all 12 cells, at both cuts:

  | coin (bar) | π/6 | π/3 | 5π/3 | 11π/6 |
  |---|---|---|---|---|
  | 26 (0.196) | 0.095 / 0.100 | 0.109 / 0.111 | 0.106 / 0.109 | 0.099 / 0.120 |
  | 38 (0.2015) | 0.085 / 0.123 | 0.110 / 0.110 | 0.104 / 0.107 | 0.077 / 0.124 |
  | 34 (0.190) | 0.091 / 0.002 | 0.101 / 0.106 | 0.099 / 0.107 | 0.096 / 0.017 |

  (mean per-K rms at p0 ≥ 0.5 / ≥ 0.6; at the 0.6 cut some K have no tight root and count as 0 — then bar 1 also fails.)
- Best: 0.124 (coin 38, 11π/6, cut 0.6) = 62 % of the bar. Ratio to the constituent rms 0.27–0.39. Max single
  tight-root speed 0.249.
- Audit (1 K × 4 φ × 3 coins): 459 skipped roots refined, 0 tight, max p0 0.39997.
- Classifier error (max |p0_cls − p0| over refined good roots): 0.55 (26), 0.64 (38), 0.12 (34) — much larger than on
  coin 46 (2.6e−4). Checked: all 42 roots with error > 0.05 are **over**-estimates (p0_cls > p0), at small hgap
  (1e−4 to 1e−2, near-degenerate branches, where the linear interpolation lands between branches). Over-estimates only
  cause extra refinement. An under-estimate below 0.4 would hide a tight root; none is seen among refined roots, and the
  audit of [0.3, 0.4) finds 0 tight. **Not verified:** roots with p0_cls < 0.3 were never refined.
- **Meaning (with P1b2, P1b3):** on all six certified coin families, at every tested on-site φ, tight pairs move at
  about 0.4–0.7 × a free pair (0.27–0.46 × a constituent). The registered question "can tight composites keep up?"
  has a clear negative answer for contact interactions in this model.
