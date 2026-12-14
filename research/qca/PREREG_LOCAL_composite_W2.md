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

## Grids (fixed now)
- n = 192, unshifted, for all 19 coins.
- For the top 5 by the n = 96 window: also n = 384 unshifted, and n = 192 shifted by half a step (an independent grid).

## Bound (unchanged from H-W)
- W_s = (arc of spec(U_s(k)²) on the grid, from 8192 bins, conservative) + 4π/n.
- Reason: every k is within π/n (inf-norm) of a grid point; along the straight path ‖d(U²)/dt‖ ≤ 2‖dk‖_inf because
  every phase is n_g·k with n_g = ±e_i; eigenphases of a unitary path move at most at that speed.
- window = π − (W_a + W_b)/2; it bounds the two-particle gap at every K.

## Bar
- **H-W2 PASS:** at least one coin with a certified window ≥ π/3 on any registered grid (each grid gives a valid proof).
- Otherwise **NOT FOUND (not a no-go)**.
- A PASS is called significant only after a fresh break-it review (independent re-implementation of the bound,
  speeds at n = 16 and other shifts, a check of the Lipschitz argument).

## Sanity checks (descriptive, reported)
- Max unitarity defect of the sector blocks U_s(k) over all grid points (must be ~1e-14; else the bound is void).
- Numerical Lipschitz ratio (arc change / ‖dk‖_inf) on 2000 random nearby pairs for the top 5 coins (claim: ≤ 2).
- Smoke test passed: the chunked code reproduces `cert_window` exactly at n = 24 (0.65296…), also with 14 chunks.

## Compute
- p1w2_refine.py, 16 processes, EcoQoS opt-out (via p1w_search import). About 23 CPU-hours, about 2–3 h wall time.
- Outputs in ignored runs/P1W_composite/w2_*.json.
