# PREREG (local) P1c: does a velocity-matched contact interaction make tight pairs keep up?

Branch research/local-composite. Written 2026-12-18, before any P1c speed was looked at (the timing pilot prints only
root counts and seconds). Engine unchanged.

## Why this could be significant
- P1b2, P1b3, P1b4: with the plain contact phase W = 1 + (e^{iφ} − 1)P0, tight pairs (p0 ≥ 0.5) move at only
  0.4–0.7 × a free pair on all six certified coin families and all tested φ. That answers "can composites keep up?"
  negatively **for the plain contact interaction**.
- Mechanism guess: in this QCA each internal state carries one fixed shift vector n_i = ±e_x, ±e_y, ±e_z (4 of the
  24 spinor states per direction; checked: the sector shift operators are diagonal). Step order (checked to 1e−15):
  U_s(k) = diag(e^{−ik·n}) G with G = U_s(0), and W acts after U. So in the basis where W acts, the label n_i is the
  shift that state **just made**; the next step first applies the coin G, then shifts. The plain contact phase binds
  all 576 internal pairs alike, so most of the bound state sits in configurations whose shifts do not match.
- Two timings of "velocity-matched" (review MUST-FIX: the first version had only the "post" one and described it as
  "will move together"):
  - **post** masks Π: pairs that just moved together (n_i = n_j in the W basis);
  - **forward** masks Π_f = (G†⊗G†) Π (G⊗G): pairs that will move together in the next shift (after the next coin).
- Test: put the phase only on velocity-matched internal pairs. If tight pairs then reach the free-pair bar, the
  negative answer is a property of the plain interaction, not of the model: a local, unitary, translation-invariant,
  swap-symmetric contact interaction exists for which composites keep up. That would be a real positive feasibility
  result. If they stay slow with both timings, binding only velocity-matched contact pairs does not help for one-step
  matching; it does not rule out interactions that match velocities over several steps.

## Model
- As P1b2/P1b3: two distinguishable particles in the spinor sector, step V = W(U ⊗ U), coins from certify.json.
- W_mask = 1 + (e^{iφ} − 1) P0 ⊗ Π_mask (unitary: P0 ⊗ Π is a projector, P0 and Π act on different factors):
  - **same / same_f**: n_i = n_j (96 of 576 internal pairs) — the main hypothesis, both timings;
  - **opp / opp_f**: n_i = −n_j (96) — mechanism control, expected slowest;
  - **perp / perp_f**: n_i · n_j = 0 (384) — mechanism control.
  The three post masks partition the 576 states (so do the forward ones); each is swap-symmetric and invariant under
  any symmetry that permutes the directions on both particles alike (forward: G ⊗ G commutes with swap).
- Bound states: E in the certified window (P1b2 windows.json) with an eigenvalue of Π H(E) Π equal to cot(φ/2);
  H(E) is the reviewed KSector Green matrix, built on the d masked states only (36× cheaper for same/opp).
- Every root is refined (no classifier): Newton with the exact slope u†H′u, Brent fallback; |h − cot| < 1e−11.
- Per root (`analyse`, the P1b2 formulas with W_mask): p0 (total contact weight), p0_mask (contact weight inside
  the mask), CM velocity v = (v1 + v2)/2 by Hellmann–Feynman, residual ‖Vψ − λψ‖, H gap, swap parity.

## Design
- Coins 46 and 17 (P1b3 coins; 17 gave the fastest plain-contact pairs). 8 K each (seed 1, the P1b2/P1b3 set). n = 8.
- φ = kπ/6, k = 1..11 (all 11; root finding at the 64 window nodes is shared by all φ).
- Jobs: one per (coin, K, mask) with all 11 φ: 2 × 8 × 6 = 96 jobs, 12 processes; perp masks first (slowest).
  If the pilot shows perp jobs too slow for the queue, perp_f/perp are cut **before the run** and the cut is
  written below (they are controls, not the main hypothesis).

## Tests before the run (`p1c.py tests`, must print ALL PASS)
0. Each 576 × 576 projector is Hermitian, idempotent and commutes with swap (all 6 masks).
1. The restricted builder equals the reviewed full 576 × 576 H(E) in the masked basis (n = 3, each mask, < 1e−10);
   its E-derivative matches finite differences (relative < 1e−6).
2. n = 2 brute force: all eigenphases of W_mask(U ⊗ U) inside the window equal the Green-function roots (count equal,
   max difference < 1e−8), each mask, 2 K, φ = π/3 and π; each mask must give > 0 roots in total (no empty pass).
3. n = 3 velocities: Hellmann–Feynman v1 and v2 vs finite differences of the root (twist K; grid shift of k1), up to
   3 tightest roots per (mask, φ = π/3, 5π/3), worst error < 1e−5, at least one root per mask; and
   p0_mask = 1/(2 sin²(φ/2) u†H′u) within 1e−8.

## Bars (H-P1c) — same bar as P1b2–P1b4
- **PASS (pending replication)** iff for some (coin, mask, φ): (1) tight roots (p0 ≥ 0.5) at every K, and (2) mean
  over K of the per-K tight CM rms ≥ v_rms/√2 of that coin (constituent v_rms from `sector_speeds(C, 's', n = 16)`),
  both also with p0 ≥ 0.6. Good root: residual ≤ 1e−6 and H gap ≥ 1e−8.
  Then before any claim (review SHOULD-FIX): the **same (coin, mask, φ) cell** must pass bars 1 and 2 at both cuts
  again on a fresh K set (seed 2, 8 K); n = 12 on 2 K of seed 1 must give tight roots at both K and a mean tight rms
  within 15 % of the n = 8 value on the same 2 K; then a fresh break-it review (is the pair really tight and bound —
  p0 vs p0_mask; is the speed a CM speed — dv12; other coins and sizes).
- Otherwise **FAIL: tight pairs are slower than a free pair for velocity-matched contact interactions too**.
- Look-elsewhere: 2 coins × 6 masks × 11 φ = 132 tries (strongly correlated). The fresh-K replication of the same
  cell covers it. A PASS only by opp or perp still counts as a PASS, but contradicts the mechanism guess and must be
  explained before any claim.
- Verdict INCOMPLETE if any (coin, mask) lacks one of its 8 K. A cell whose bar 1 fails only because tight-looking
  roots were excluded (gap < 1e−8 or residual > 1e−6) is labelled so and is not counted as a clean FAIL.

## Predictions (stated before running)
- Mechanism ordering of the best-φ tight rms: same > perp > opp, and forward ≥ post. My guess for PASS (any same
  mask): about 30 %. The coin still
  rotates the internal state every step, so even a co-moving pair loses its matching after about one step; the bound
  state must keep re-forming it.

## Descriptive outputs
- Per (coin, mask, φ): tight roots per K, mean per-K rms at both cuts, max speed, excluded roots, max residual.
  Speed vs p0 and vs p0_mask. The plain-contact P1b3 numbers are the reference.

## Compute
- Pilot (one K, coin 46, post masks, all 11 φ, n = 8; timing and root counts only): see "Pilot" below.
- Memory (review SHOULD-FIX): about 1 GB per perp process (builder temporaries about 3 × one 64 × d × 576 chunk, plus
  the Pair arrays); 12 perp jobs at once ≈ 12 GB. Free memory is checked before the run; if needed, fewer processes.
- Outputs in ignored runs/P1c_composite/.

## Pilot (written before the main run, 2026-12-18 14:25)
- Pilot used the post masks only (code before the review), coin 46, one K, n = 8, 3 processes.
- same: 4830 s, 950 evals, roots per φ [9, 48, 48, 48, 0, 0, 0, 48, 48, 48, 13].
- opp: 8118 s, 1684 evals, roots per φ [4, 15, 32, 75, 96, 96, 96, 81, 46, 21, 1].
- perp: not finished after about 2.7 h (still running at launch).
- Decision: perp / perp_f are **not cut**, but moved to the **end** of the queue (order same_f, same, opp_f, opp,
  perp_f, perp). Reason: same/opp give the primary answer in about 10 h (64 jobs ≈ 115 CPU-h on 12 processes);
  perp (≥ 2.7 h per job, 32 jobs) then fills the cores. A PASS by perp still counts, so cutting it would change the
  hypothesis set. Total run time ≥ 18 h. Analyses are unchanged; any look at the data before all 96 jobs end is
  labelled interim and gives no verdict.
- Tests: builder (6 masks, ≤ 1.9e-15), brute force n = 2 (all masks, counts equal, diff ≤ 9.2e-12) and the first
  velocity FD rows (worst 1.8e-7, p0_mask 6.2e-12) passed. The last velocity FD rows (perp second φ, *_f masks) were
  still running at launch. If they fail, the main run is stopped and its output discarded.
- Free memory at launch: 15.3 GB physical.
- Tests finished after launch (14:3x): ALL PASS. Velocity FD worst 3.5e-7 (limit 1e-5) over all 6 masks;
  |p0_mask - formula| worst 6.2e-12 (limit 1e-8). The main run continues.

## Result (2026-12-22)
- Why the run hung: the pilot's perp job was never stopped (3 pilot + 12 main processes on 12 cores). The perp jobs
  were far slower than the ≥ 2.7 h estimate: the pilot perp ran 83 CPU-h and the 12 main perp jobs ran 58–63 CPU-h each,
  and none finished. Also one MemoryError retry (19 Dec 23:39). The last finished job was at 19 Dec 16:42, so there was
  no progress for more than 24 h. All P1c processes were stopped on 22 Dec 18:57.
- **perp / perp_f: not measured** (0 of 32 jobs). The analysis verdict is formally INCOMPLETE for these masks.
- **same, same_f, opp, opp_f: complete (64/64 jobs). No cell meets the bar → FAIL for these masks.**
  - same / same_f: best rms 0.079 (coin 46) and 0.084 (coin 17), about 40 % of the bar (0.199 / 0.202).
  - opp / opp_f at φ = 4π/3: rms 0.208 (46) and 0.211 (17) at the 0.5 cut, just above the bar. But no root has
    p0 ≥ 0.6 (max p0 = 0.548), so bar 2 fails at the 0.6 cut, as pre-registered. These are loosely bound states
    (p0 0.50–0.55) that move like free pairs. This is a near miss, not a PASS.
  - forward vs post timing makes no difference (identical within 0.001).
- The mechanism guess (same > opp) is wrong: same pairs are the slowest.
