# D3: the static hole as a body (2026-12-22, before the run)

PHYSICS.md row: "Massive bodies and ordinary/dark species" (needs stable dynamics and inertial properties).
Already known: on the full background one hole is static, period 6 (a single hole is always the only hole in its
quartet, so it is always held). So a lone hole can never move by itself.
**Run:** hole at the centre of L = 9, one second hole in every channel at every site of the 3x3x3 block (1296 minus the
occupied one); 48 updates. Classify by the two hole positions at updates 36, 42, 48 (period 6).
**PASS:** some second hole sets the pair into steady motion together (a moving two-hole body) or moves the static hole to
a new resting site and leaves (momentum-like transfer), and the hole number stays 2 (Q).
**FAIL:** holes either rest where they were or separate with the first hole never displaced: no inertial property.
Cap: 2x the timed estimate. 1 process.
Timing job: 0.025 s; estimate 32 s, cap 65 s.
- First run stopped at the 65 s cap, no output (estimate wrong). Amendment before any result: second-hole sites = centre + 6 face neighbours (335 jobs, a quartet links only face neighbours), counts printed every 50 jobs; cap 65 s.

## Result (2026-12-22)
- **FAIL: the static hole has no inertial property.** 335 second holes: 334 end with both holes at rest (centre still
  occupied); 1 moves (second hole in the central partner of the first: the pair is empty, a gap in b, which moves freely
  as expected). Post-hoc, at t = 12: 288 neighbour and 46 same-node cases sit on the initial sites; only that 1 changed.
  So no second hole set the first one moving or moved it to a new resting site.
- The hole is a stable resting excitation (period 6), but it cannot be pushed: not a massive body in the PHYSICS.md sense.
