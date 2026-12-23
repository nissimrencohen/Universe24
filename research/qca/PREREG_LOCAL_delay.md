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

## Result (2026-12-22)
- **FAIL: delay depends on the probe type. D4 stopped.** (rc 124: the 80 s cap ended the run after p = 0.5; p = 0.7 was
  not measured. FAIL needs only one density, and all three measured ones show it.)
- Probe A (lone carrier): delay 0.0000 at p = 0.1, 0.3, 0.5 (every sample).
- Probe B (extra unit): delay 9.06 +- 0.44, 11.19 +- 0.21, 11.19 +- 0.17 updates out of t = 12. For p >= 0.3 the
  difference spreads (median 7 sites), so this is a centroid delay of a cloud, not one particle's arrival time.
- Check passed: the vectorised step equals `sector_map`, and b evolves by free transport on 60 random states.

## Consequence of the free b field (claimed, pending one review)
For any state, each occupied central pair slot (g, x) moves to (gT, x + n_g) in one update, so it advances by
R_g(1,1,1) every 3 updates. Hence on the infinite lattice no finite nonempty configuration is stationary, periodic
or confined to a box; on the torus the b field has period dividing 3L. No static body and no localised oscillator
exists in this law (D3), support transport is exactly ballistic (G1), and no probe that occupies an empty slot is
ever delayed by any medium. Interaction lives only in the second unit of a pair, riding on this fixed background.

## Review (one reviewer, 2026-12-22)
- Confirmed: b transports freely (production Engine = sector_map, prepared Boolean states only); no finite
  configuration **over empty vacuum** is periodic or confined.
- **Wrong, withdrawn:** "no static body / no localised oscillator / support transport ballistic (D3, G1)". All bits full
  except one hole: the hole stays on one site with period 6 (re-checked: L = 3, 4, 7). The statements hold only over the
  empty vacuum, not for excitations of a filled background.
- D4 asymmetry: A used b (zero by theorem), B raw bits. A on raw bits gave 0.0 / -1.5 / -5.0 at p = .1/.3/.5 (reviewer,
  8 samples each); B's delay is a centroid of a scattered cloud. The FAIL (probe dependence) stands.

## p = 0.7 (run 2026-12-23, after the FAIL; does not change it)
100 samples: probe A delay 0.0000 +- 0; probe B 11.64 +- 0.09 of t=12, median cloud 5 sites.
