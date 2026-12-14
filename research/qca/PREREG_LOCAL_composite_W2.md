# PREREG (local) H-W2: finer certificate for the H-W coins

Branch research/local-composite. Written 2026-12-14 ~19:20 local, before any H-W2 run. Engine unchanged.

## Why this test, and why it is honest to run it after H-W
- H-W (PREREG_LOCAL_composite_W.md) ended NOT FOUND: best certified all-K window 1.0434 against π/3 = 1.0472.
- The certificate adds 4π/n of grid slack per sector arc. At n = 96 that is 0.131, 30× the miss.
  The raw grid arc of the best coin is the same at n = 48 and n = 96 (1.967), so a finer grid is expected to pass.
- This is **post hoc**: the idea comes from seeing the H-W near miss. It is disclosed here.
- Why selection does not inflate it: the certificate is a proof (a rigorous lower bound on the window at every K),
  not a noisy statistic. Choosing which coin to prove cannot make a false bound true. The real risks are a wrong
  bound (Lipschitz constant, grid coverage, binning) or a code bug, and those go to the break-it review.
- H-W stays NOT FOUND. H-W2 is a separate result.

## Why it could matter
- A PASS gives one explicit coin where the sufficient condition "composites can keep up" (window ≥ π/3 at every K)
  holds together with the P1 speed bars. That removes the window obstruction found in P1b and opens P1b with an
  interaction. It is a feasibility certificate, not a bound-state claim.

## Coins (fixed now)
- Every distinct coin that got an n = 96 certificate in H-W: 18 ss + 1 vv, ordered by the n = 96 window
  (`coin_list()` in p1w2_refine.py). Their speeds already met the P1 bars at n = 8; speeds are not re-measured here.

## Grids (fixed now; v2 after review)
- Stage 1: n = 192 unshifted for all 19 coins, and n = 192 shifted by half a step for the top 5 (an independent grid).
- Stage 2, only if stage 1 is NOT FOUND: n = 384 unshifted for the top 5.

## Expected result (review MUST-FIX 2)
- Raw arc 1.967 gives about π − 1.967 − 4π/192 ≈ 1.109 at n = 192; π − 1.967 ≈ 1.175 is a hard upper bound on the true
  window. About five coins should pass. **This is a near-certain verification, not new evidence.** A PASS is only as
  strong as the bound and the code.

## Bound (unchanged from H-W)
- W_s = (arc of spec(U_s(k)²) on the grid, from 8192 bins, conservative, minus one more bin of empty arc for rounding) + 4π/n.
- Reason: every k is within π/n (inf-norm) of a grid point; along the straight path ‖d(U²)/dt‖ ≤ 2‖dk‖_inf because
  every phase is n_g·k with n_g = ±e_i; eigenphases of a unitary path move at most at that speed.
- window = π − (W_a + W_b)/2; it bounds the two-particle gap at every K.

## Bar
- **H-W2 PASS:** at least one coin with a certified window ≥ π/3 on any registered grid (each grid gives a valid proof).
- Otherwise **NOT FOUND (not a no-go)**.
- The "keep up" reading also waits for the speed re-check at n = 16 and other shifts: speeds here are n = 8 only, for
  coins picked after the fact from 19 (review SHOULD-FIX 7). π/3 is a sufficient condition, not a bound-state claim.
- A PASS is called significant only after a fresh break-it review (independent re-implementation of the bound,
  speeds at n = 16 and other shifts, a check of the Lipschitz argument).

## Sanity checks (descriptive, reported)
- Max unitarity defect of the sector blocks U_s(k) over all grid points (must be ~1e-14; else the bound is void).
- Numerical Lipschitz ratio (arc change / ‖dk‖_inf) on 2000 random nearby pairs for the top 5 coins and the vv coin,
  wrap-aware best cyclic matching, no pairs dropped (claim: ≤ 2).
- Consistency (can break the bound): raw arcs (W − 4π/n) must not shrink on nested grids 96 ⊂ 192 ⊂ 384, and no raw
  arc on any grid may exceed the certified W of any other grid. Any violation voids a PASS.
- Smoke test passed: v1 reproduced `cert_window` exactly at n = 24 (0.65296…), also with 14 chunks; v2 gives 0.65220
  (one bin less, as intended), 0 violations, Lipschitz ratio 0.92, unitarity defect 2.7e-15.

## Compute
- p1w2_refine.py, 16 processes, 4096 k-points per task (review MUST-FIX 1: 65536 would need ~80 GB), EcoQoS opt-out.
  Stage 1 about 9 CPU-hours, about 1 h wall time.
- Outputs in ignored runs/P1W_composite/w2_*.json.

## Result, stage 1 (2026-12-14, run 19:21–22:49 local, 41472 tasks, rc 0)
- **H-W2 stage 1: PASS (pending break-it review).** 9 of 19 coins have a certified all-K window ≥ π/3.
- Best: coin 0 (certify.json index 46, ss), certified window **1.1073** at n = 192 (W_cert 2.0343); expected ≈ 1.109.
  Top 5: 1.1073, 1.1027, 1.1019, 1.0942, 1.0927. The vv coin: 0.8603.
- Shifted n = 192 grid gives the same W_cert as the unshifted grid for all top 5 (to every digit). Checked: W is counted in
  whole bins (7.7e-4); the arc edges are smooth extrema (only ~0.1 % of random k come within 1e-3 of an edge), so half a
  step moves the edge phase by less than one bin. 20000 random k give raw arc 1.96671, equal to the grid raw arc.
- Sanity: unitarity defect 3.2e-15; Lipschitz ratios 0.91–0.98 (claim ≤ 2), vv included, no pairs dropped;
  consistency violations 0. Stage 2 (n = 384) not needed and not run.
- As registered, this is a near-certain verification, not new evidence. Not yet called significant: the break-it review
  comes next (independent bound, speeds at n = 16 and other shifts).

## Break-it review: HOLDS (see REVIEW_LOCAL_composite.md)
- Independent bound gives window 1.1092 for the best coin (recorded 1.1073); the true two-particle gap at random K is
  ≥ 1.179; speeds at n = 16 and other shifts still meet the bars with 9–14 % margin.
- Correction: the coin list merged some coins with equal quantized windows but different y, so "19 distinct coins"
  is an undercount (the same correction applies to the "18 ss and 1 vv" line in the H-W result). The PASS does not
  depend on it.
- **H-W2: PASS, survived break-it.** Meaning, as registered: one explicit coin (and several more) meets the sufficient
  window condition π/3 at every K together with the P1 speed bars. It is a feasibility certificate and a near-certain
  verification of the H-W near miss, not a bound-state claim. Next step would be P1b with an interaction.
