# D4: operational delay, probe independence (2026-12-22, before any run)

PHYSICS.md rows: "Evolving common geometric length/metric" and "Operational material proper clocks" (both Unestablished);
requirement: different physical probes must recover the same operational geometry. Law: capacity-scatter48, unchanged.

**Derived before the run (to be checked, not discovered):** let b(pair, site) = OR of a central pair {g, zg}. On every
quartet, new b on slots {1,3} = old b on slots {0,2} (weights 1, 2: the word shifts; weight 3: held, but both pairs are
occupied before and after; 0 and 4: trivial). So b evolves by free transport, whatever the medium.

**Probes** (world with minus world without, media of independent bits with density p in {0.1, 0.3, 0.5, 0.7}):
A = one bit added in an empty pair slot. B = the second bit added to a singly occupied pair slot.
Position = centroid of the signed difference (A: of b; B: of the bit difference, net weight 1), t = 12, L = 27.
Delay = t (1 - progress along the free direction / free progress). 100 media per density, mean and standard error.
**PASS:** delays of A and B are both > 0 and agree within 10 % at every p. **FAIL:** otherwise ("delay depends on the
probe type"): record and stop D4. Check: b_t = free transport of b_0 on random states (0 violations).

Timing job: 0.1 s per sample, check passed (stepper = sector_map; b free). Full run estimate 40 s, hard cap 80 s, 1 process.
