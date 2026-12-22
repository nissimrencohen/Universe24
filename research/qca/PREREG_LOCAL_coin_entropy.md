# C3: long-time internal entanglement of one particle across covariant coins (2026-12-22, before any run)

Object: particle in one cell, one label j. rho_inf = (2pi)^-3 ∫ dk Σ_a P_a(k)|j><j|P_a(k) (P_a: eigenprojectors of U(k)).
S = entropy of rho_inf in bits. Maximum log2 48 = 5.585.
Coins: random_covariant_coin(seed), seeds 0..1999. Grid: shifted midpoint n^3, n = 24; top 20 re-run at n = 40.
Controls: C = I (shift only; degenerate spectrum) and, by 2O covariance, S(j=0) = S(j=7) (checked per coin for 20 seeds).
**H-C3:** some coin reaches S >= 0.95 log2 48 = 5.306 bits, stable to 0.01 bit at n = 40.
Report also the distribution (min, median, max). No significance claim is planned; if one were made, a reviewer comes first.
Value is low (known style of result); no physics prediction follows from a PASS or a FAIL.
Cap: wall time 2x the estimate from one timed job; the driver stops itself. At most 11 processes.

## Changes after the timing job, before the main run
- Timing: 16 s per coin at n = 24. Seed 0 already gives S = 5.522 >= 5.306, so **H-C3 is met before the run and the bar
  does not discriminate**. The run is now descriptive (spread and minimum of S). Coins cut from 2000 to 500.
- Bug found by the C = I control (S(j=0) != S(j=7)): degenerate projectors dropped cross terms. Fixed. Generic coins
  have no degenerate k (ndeg = 0), so seed 0's value is unaffected.
- Estimate 20 min wall with 11 processes; hard cap 40 min (2400 s), enforced by the driver.
- Control after the fix: C = I gives S = log2 6 = 2.585 exactly and S(j=0) = S(j=7).

## Result (2026-12-22)
- **Stopped at the 2400 s cap:** 351 of 500 generic coins (n = 24). The n = 40 step did not run. The estimate (20 min) was
  wrong: jobs ran several times slower with 11 processes than alone.
- S min / median / max = 5.430 / 5.515 / 5.546 bits (ceiling 5.585). Every one of the 351 coins is above 5.306.
- Controls: C = I gives 2.585 = log2 6; max |S(j=0) - S(j=7)| = 1.4e-13; max orthogonality defect 2.1e-8.
- **H-C3: not confirmed as registered** (the n = 40 stability check is missing). On n = 24 the bar is exceeded, but it was too
  easy. Descriptive result: generic covariant coins keep 97-99 % of the maximum internal entropy. No physics claim.
