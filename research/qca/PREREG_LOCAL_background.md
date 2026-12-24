# Excitations on a uniform partly filled background, installed law. Registered 2026-12-24, before any run (PC session)
**Law: capacity-scatter48, unchanged.** Background: the same set B of occupied central pairs (of 24) on every site, one
bit each. An excitation d = the second bit of an occupied pair. u (pair occupation) moves freely, so the background stays
uniform, B_t, with period at most 6. An extra d is held exactly when its partner pair is in B_t and has no d; else it
moves with its pair. So a lone d rests on some updates and moves on others.
**Why.** PHYSICS.md: the no-bound-set statement says nothing about infinite occupied backgrounds. u = 1 is known (static).
**Bar (PASS).** Two excitations that (1) share a quartet at least once per period, (2) stay within a bounded distance for
ever, (3) drift, (4) with a velocity different from each one's lone velocity. Then: check on `model.sector_map` and a
reviewer before any claim. A lone excitation slower than 1 is expected and is **not** a pass.
**Domain.** Every B of size 1-3 (2,324) and 20,000 random B (density 0.25, 0.5, 0.75); every start where two d share a
quartet. **Predictions.** A lone d with 0 < speed < 1: 0.95. PASS: 0.35.
**Controls.** (1) my stepper = sector_map (u and d). (2) B = all 24: nothing moves alone. (3) B = one pair: a lone d is free.
**Cap.** 30 min.

## Result, N=2: FAIL
Controls: stepper = sector_map 0/80; full B: nothing moves alone; one pair: free. 22,324 sets: lone speeds 0, 1/3, 1/2, 1
all occur (speed < 1 is common). Interacting pairs: bound ones exist and some move, but **no bound interacting pair has
members with different lone velocities**, so none has a new velocity. 57,968 starts end "apart" (distance > 40).

**N=3, registered before running.** Same bar; all three linked by shared quartets; velocity differs from all three lone
velocities. Domain: the same sets; per set 100 random starts (a quartet pair plus a third d within 1 step). Cap 30 min.
Prediction PASS: 0.2.

## Result, N=3: FAIL (random starts, not exhaustive)
22,324 sets, 100 random starts each: 4,291 linked bound triples, none with a velocity different from its members'; no
"open" cases. 1,278,785 starts end "apart" (distance > 40). Not reviewed.

**N=4,5,6, registered before running.** Same bar. Per set 40 random starts per N: a quartet pair plus others within 1
step. Cap 30 min. Prediction PASS: 0.1 (low).

## Result, N=4, 5, 6: FAIL (random starts)
N=4: 30 linked bound sets, N=5, 6: none; no composite hit. **The composite line is closed.**
