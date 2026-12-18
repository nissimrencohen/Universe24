# PREREG (local) P1c: does a velocity-matched contact interaction make tight pairs keep up?

Branch research/local-composite. Written 2026-12-18, before any P1c speed was looked at (the timing pilot prints only
root counts and seconds). Engine unchanged.

## Why this could be significant
- P1b2, P1b3, P1b4: with the plain contact phase W = 1 + (e^{iφ} − 1)P0, tight pairs (p0 ≥ 0.5) move at only
  0.4–0.7 × a free pair on all six certified coin families and all tested φ. That answers "can composites keep up?"
  negatively **for the plain contact interaction**.
- Mechanism guess: in this QCA each internal state shifts by one fixed vector n_i = ±e_x, ±e_y, ±e_z per step (4 of
  the 24 spinor states per direction; checked: the sector shift operators are diagonal). A contact pair in states with
  n_i = n_j moves together for that step; a pair with n_i ≠ n_j is torn apart. The plain contact phase binds all 576
  internal pairs alike, so most of the bound state sits in "tearing" configurations.
- Test: put the phase only on velocity-matched internal pairs. If tight pairs then reach the free-pair bar, the
  negative answer is a property of the plain interaction, not of the model: a local, unitary, translation-invariant,
  swap-symmetric contact interaction exists for which composites keep up. That would be a real positive feasibility
  result. If they stay slow, the slowness is not caused by binding of mismatched shifts (a stronger negative result).

## Model
- As P1b2/P1b3: two distinguishable particles in the spinor sector, step V = W(U ⊗ U), coins from certify.json.
- W_mask = 1 + (e^{iφ} − 1) P0 ⊗ Π_mask, Π_mask diagonal in the (i, j) product basis:
  - **same**: n_i = n_j (96 of 576 internal pairs) — the main hypothesis;
  - **opp**: n_i = −n_j (96) — mechanism control, expected slowest;
  - **perp**: n_i · n_j = 0 (384) — mechanism control.
  The three masks partition the 576 states; each is swap-symmetric (Π(i, j) = Π(j, i)) and is invariant under any
  symmetry that permutes the directions on both particles alike.
- Bound states: E in the certified window (P1b2 windows.json) with an eigenvalue of Π H(E) Π equal to cot(φ/2);
  H(E) is the reviewed KSector Green matrix, built on the d masked states only (36× cheaper for same/opp).
- Every root is refined (no classifier): Newton with the exact slope u†H′u, Brent fallback; |h − cot| < 1e−11.
- Per root (`analyse`, the P1b2 formulas with W_mask): p0 (total contact weight), p0_mask (contact weight inside
  the mask), CM velocity v = (v1 + v2)/2 by Hellmann–Feynman, residual ‖Vψ − λψ‖, H gap, swap parity.

## Design
- Coins 46 and 17 (P1b3 coins; 17 gave the fastest plain-contact pairs). 8 K each (seed 1, the P1b2/P1b3 set). n = 8.
- φ = kπ/6, k = 1..11 (all 11; root finding at the 64 window nodes is shared by all φ).
- Jobs: one per (coin, K, mask) with all 11 φ: 2 × 8 × 3 = 48 jobs, 12 processes. perp jobs first (slowest).

## Tests before the run (`p1c.py tests`, must print ALL PASS)
1. The restricted builder equals the restriction of the reviewed full 576 × 576 H(E) (n = 3, each mask, < 1e−10);
   its E-derivative matches finite differences (relative < 1e−6).
2. n = 2 brute force: all eigenphases of W_mask(U ⊗ U) inside the window equal the Green-function roots (count equal,
   max difference < 1e−8), each mask, 2 K, φ = π/3 and π.
3. n = 3 velocities: Hellmann–Feynman v1 and v2 vs finite differences of the root (twist K; grid shift of k1), up to
   3 tightest roots per (mask, φ = π/3, 5π/3), worst error < 1e−5.

## Bars (H-P1c) — same bar as P1b2–P1b4
- **PASS (pending replication)** iff for some (coin, mask, φ): (1) tight roots (p0 ≥ 0.5) at every K, and (2) mean
  over K of the per-K tight CM rms ≥ v_rms/√2 of that coin (constituent v_rms from `sector_speeds(C, 's', n = 16)`),
  both also with p0 ≥ 0.6. Good root: residual ≤ 1e−6 and H gap ≥ 1e−8.
  Then before any claim: fresh K set (seed 2, 8 K), n = 12 convergence (2 K, rms within 15 %), and a fresh break-it
  review (including: is the pair really tight and bound, and is the speed a CM speed, not a single-particle speed).
- Otherwise **FAIL: tight pairs are slower than a free pair for velocity-matched contact interactions too**.
- Look-elsewhere: 2 coins × 3 masks × 11 φ = 66 tries (φ and 2π − φ are near copies, so about 33). The fresh-K
  replication covers it. A PASS only by opp or perp still counts as a PASS, but contradicts the mechanism guess and
  must be explained before any claim.
- Verdict INCOMPLETE if any (coin, mask) lacks one of its 8 K.

## Predictions (stated before running)
- Mechanism ordering of the best-φ tight rms: same > perp > opp. My guess for PASS (same): about 30 %. The coin still
  rotates the internal state every step, so even a co-moving pair loses its matching after about one step; the bound
  state must keep re-forming it.

## Descriptive outputs
- Per (coin, mask, φ): tight roots per K, mean per-K rms at both cuts, max speed, excluded roots, max residual.
  Speed vs p0 and vs p0_mask. The plain-contact P1b3 numbers are the reference.

## Compute
- From the pilot (one K, coin 46, all 11 φ, n = 8): see "Pilot" below. Memory per process: the chunked builder holds
  at most 64 × d × 576 complex numbers (perp: about 230 MB). Outputs in ignored runs/P1c_composite/.
