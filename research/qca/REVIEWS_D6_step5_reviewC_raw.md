# Referee review: Addendum C (manifold test of the kappa_1% gate)

Checks run (each under a minute, nothing modified): U1 r0 profile from recert.json, plus my own S evaluations on the rewrapped point.

**1. Informativeness and proxy: weak, and the proxy is wrong.**
- Measured on U1 r0: S(0.01) = 0.135 and S(0.05) = 0.946. The profile fits S ≈ 13k + ~120k².
- With the linear term removed completely, the curvature alone still gives S(0.05) ≈ 0.3, 30× over the gate. It also gives S(0.01) ≈ 0.012.
- So S(0.01) mostly measures the linear coefficient, and the gate binds at k = 0.05. A point with a small S(0.01) can still fail by a large margin.
- Greedy on one k can also find accidental cancellations at that k.
- The objective should be the gate itself: G = max over KS grid points k < 0.05 of S(k).
- A 30-proposal random-direction greedy search in 37 dimensions, with a fixed step, needs a 30–65× reduction in both orders. The addendum's own prediction says it cannot reach that. The test can essentially only "confirm" the null.

**2. Bias and implementation (e17_manifold.py)**
- Part 1 has no cap on rejected proposals (possible infinite loop). Report the acceptance rate.
- The text says "each recertified U1 solution". The code uses only `distinct_recertified[0]`, with no per-start budget. Fix one of them.
- The null space includes y (that is, c). The step is normalised on x only, so the change in c is unbounded. Report Δc.
  - c matters in its own right: the relative spread scales roughly as 1/c, and c = 0.17 is far below 1.
- The null space contains the trivial global-phase direction. Project it out.
- "Final" runs `certify` plus the B2 checks, not `recertify`: no codim and no gap report.

**3. Gap floor: not worth varying. Changing it is a criterion change only downward.**
- 18 clusters in 2π allow a minimum gap of at most 2π/18 = 0.349. A higher floor buys at most 1.4× in 1/gap.
- Raising the floor gives a subset of the registered solutions, so it is not a criterion change.
- Lowering it is a criterion change: the gap rows are part of registered residual (a).
- New fact, verified: adding θΠ_ρ (a per-irrep quasi-energy shift; there are 7 such directions besides the global phase) keeps all first-order equations exactly satisfied (eq-res 9.7e−14). Only the gaps and the second-order mixing change.
  - At the current point these directions are jammed by the floor: ±0.05 on T1, G3/2 or E violates it.
  - Random shifts of σ = 0.15 that ignore the floor changed S(0.01) to 0.11–0.20 and S(0.05) to 0.72–1.93.
  - So the inter-irrep 1/gap mixing changes S by a factor of order 1–2, not 60.
- Report this rather than vary the floor.

**4. Interpretation: needs fixes.**
- "Robust at this budget" should say "no counter-example found by a weak local search; not evidence of impossibility".
- It is ambiguous whether a walk-derived coin counts as "certified" under B1 and H5-U(d). State now that it never counts for round 5: round 5 is null, and any positive is exploratory only. Addendum C was written after κ₁% was seen.

**5. Preference: yes, stop now.**
The question (can second-order spreads be tuned away on the 37-dimensional set?) is a counting and solving problem, not a search problem. A separately pre-registered round should:
- write the second-order dispersion coefficients per band as smooth residual rows, including the inter-cluster mixing that the Π_ρ directions control;
- count the codimension (12 + N against 49);
- solve them with LM, with the gate G as the acceptance criterion.

**Recommendation: do not run as is.**
- Preferred: record the round-5 null now and pre-register the second-order tuning round.
- If C is run anyway, run it only as labelled exploratory, with these changes:
  1. objective G, not S(0.01);
  2. Δx projected off the global phase, Δc reported;
  3. a rejection cap and an acceptance rate;
  4. a fixed start set and budget;
  5. the full `recertify` on the final point;
  6. the fixed wording that no walk point counts for round 5.
