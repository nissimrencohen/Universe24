# H1: holes in the filled state, installed law. Registered 2026-12-25, before enumeration
**Setting.** All 48 channels of every node occupied (stationary under the installed step). A hole is an empty channel.
Gate on holes: a hole alone in its quartet is held, otherwise it moves (complement of held-iff-3-occupied).
**Argument to be checked.** Holes at L1 distance >= 2 are all held and stay at distance >= 2; the map on that set is a
bijection onto it, so by reversibility holes at distance <= 1 stay at distance <= 1 for ever. Hence every close pair is
bound and periodic up to translation.
**Exhaustive.** All 2-hole states up to translation: period, drift, number of interacting ticks in the period.
**Predictions.** (a) confinement holds in every case (P 0.95). (b) some interacting orbit with non-zero drift other
than the double hole {g, g h^2} on one node (P 0.5). (c) among moving and resting interacting pairs, periods differ
(P 0.6). **Scope.** A statement about the filled state, not empty space; a period is not yet a proper-time calibration.

## Result (2026-12-25): a rediscovery, nothing new
The PC session had registered, run, proved, reviewed and closed this on 2026-12-24
(research/local-census, qca/PREREG_LOCAL_holecycles.md), before this file was written. I did not read that branch first.
This run agrees with it: all 8,040 two-hole states stay within distance 1; 288 states lie on the resting period-12
interacting orbits; only the empty central pair moves (experiments/holes.py, holes_engine.py on the installed Engine).
Independent code, so a replication; no new claim. The PC review's wording applies: not binding, motion or a calibrated
clock; no PHYSICS.md row changes. No follow-up: the PC's site-count result covers every number of holes.
