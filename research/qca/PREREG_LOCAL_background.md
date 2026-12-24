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
