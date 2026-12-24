# Interacting cycles of holes on a full background, installed law. Registered 2026-12-24, before any run (PC session)
**Law: capacity-scatter48, unchanged.** Every bit is 1 except N holes. A quartet holds exactly when it has 1 hole.
So a lone hole is held (rests, its channel cycles), and holes move only when 2 or more share a quartet.
**Why.** PHYSICS.md "clocks" and "massive bodies" say finitely many carriers **in empty space** form no interacting
cycle. The proof does not cover a full background. D3 tried only 2 holes, by positions at multiples of 6.
**Known.** Two holes that are mates of one central pair move freely forever (the free pair bits b). Not counted.
**Definitions.** Cycle = the state returns up to translation. Interacting = some quartet has >= 2 holes. Linked = those
events join all N holes. No split = no two parts that evolve alone reproduce the whole. Starts with a mate pair are dropped.
**Domain.** N=2: all two-hole quartet words (complete). N=3: such a pair plus a third hole within 1 step (complete for
that radius). N=4,5,6: 200,000 random clusters each (box of side 2), only if time allows.
**Bar (PASS).** A linked, unsplittable interacting cycle with N >= 2: verified with the Engine reference step
(`model.sector_map`) on a torus and by a reviewer before any claim. Static = a clock candidate; moving = a body.
**Predictions.** An interacting static cycle: 0.6. A moving one (drift != 0, no mate pair): 0.1.
**Controls.** (1) My hole stepper = sector_map on complemented states. (2) A lone hole: period 6, never moves.
(3) A mate pair moves. **Cap.** 2x the timed estimate, under 1 h.

## Result (review pending)
Controls: hole stepper vs sector_map 0/60 mismatches; lone hole rests, period 6; a mate pair moves.
N=2: all 48 two-hole words are interacting cycles, period 12, no drift. N=3: 384 linked unsplittable cycles (periods 6, 18).
Example (N=2, `engine_check` true): holes on two adjacent sites exchange every 3 updates.
**Short proof (from the blocking theorem).** On a full background with no empty central pair, b = 1 everywhere and
b_t = F^t b_0 keeps it so: no mate pair ever forms. So two holes sharing a quartet are at opposite ends and swap ends.
Hence **the number of holes on each site never changes**; the finite state space and reversibility then make every
finite such set periodic. So: interacting cycles exist, bodies cannot move (my 0.1 prediction was impossible).
N=4..6 not run (the proof covers every N). Numeric check: `holecycles_theorem.py`.
**What it is not:** no proper-time calibration, no motion, no inertia; a filled background, not empty space.

## Review (one subagent): holds with narrower wording
On the all-ones background with finitely many holes and no empty central pair, each site's hole count is conserved (the
hole-side case of the known u=1 immobility), so the state is periodic. Two adjacent holes sharing a quartet have period
12 instead of 6: each passes through the same six channels as a lone hole, in an altered order. **This is not binding,
motion or a calibrated clock.** "Exchange every 3 updates" is not observable for identical holes (withdrawn). "Bodies
cannot move" holds only without an empty central pair. No PHYSICS.md row changes. **CLOSED.**
