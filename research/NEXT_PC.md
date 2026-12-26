# PC queue: strategic re-score (2026-12-25)

No bound states, no gate changes. Installed law only. Analytic generalizations of the one-way theorem: left to the cloud.
Basis (proved, earlier): b (pair occupied) is free flight; d (both bits) moves by a permutation set by b alone.
Score = P(meaningful) x value (1-5; a row closed or narrowed counts high) / (CPU-h/10 + tokens/100k). Estimates.

| # | row (docs/PHYSICS.md) | approach | P | value | CPU-h | tokens | score |
|---|---|---|---|---|---|---|---|
| A | Bell mechanism | theorem: local deterministic update gives CHSH <= 2 if settings are independent of the rest of the start state (textbook, applied) | 0.95 | 3 | 0 | 20k | 14 |
| B | Big Bang / expansion | theorem: b support of any finite state is free flight; size^2 is convex in time (one bounce at most); d and density cannot change it | 0.9 | 3 | 0 | 20k | 13 |
| C | GR waves; geometric length | theorem: no b signal is ever delayed or bent by matter, so no time-delay gravity for b probes (consequence of blocking) | 0.9 | 2 | 0 | 15k | 12 |
| D | Maxwell / Lorentz (b part) | exact equilibrium correlations of b: 8 fixed directions, no isotropic cone at any density | 0.9 | 2 | 0.1 | 15k | 11 |
| E | Maxwell / Lorentz; emergent dispersion (d part) | **exact tracer dynamics on the infinite lattice**: d correlation = one tracer in the moving b gas. Diffusive, localized or wave-like, for all densities; isotropy | 0.8 | 4 | 3 | 40k | 4.6 |
| F | entropy / arrow of time | relaxation of coarse d entropy from a prepared blob; b part never relaxes (known) | 0.7 | 2 | 1 | 25k | 4.0 |
| G | proper clocks | period of comoving b clocks by direction: all equal by symmetry; no clock at rest (no b carrier rests) | 0.8 | 1 | 0 | 15k | 5.3 |
| H | massive bodies / species | rest mass from d: d mean velocity zero but spreads; inertia test under a b gradient | 0.3 | 3 | 2 | 40k | 1.5 |
| I | conserved currents / momentum | longer-range or degree-3 invariants (D1b failed at range 2) | 0.15 | 3 | 10 | 60k | 0.28 |
| J | Born rule | counting measure over start states gives classical probabilities only; no amplitude | 0.9 | 1 | 0 | 10k | 9 |

**Status after the cloud's NOTE_rows.md (research/audit 2142d71).**
- A (Bell), B (expansion), D (b flies on fixed directions): done by the cloud. E: solved exactly there; my run not started.
- F (entropy): settled by the same result (a d blob evolves by the tag law, so it spreads diffusively; b never relaxes).
- H (mass of d), reviewed: under any product b the tag is a time-dependent Markov walk (holds with the queried
  carrier's occupation probability). Uniform 0<q<1: zero drift, diffusion. **Non-uniform b can give a drift** set by the
  environment (q = 0.1 or 0.9 per free orbit: velocity (-.159, .159, -.159), reproduced); no conserved velocity of its own.
  My first wording "no inertial motion" was wrong for non-uniform b. Random check of no-requery only.
- C, G, J: one-line consequences of known theorems; no run.
- I (longer invariants): P now about 0.03 (a tag forgets its surroundings); not worth 10 CPU-h.
**No item left that needs a long run.** The distance-line negatives are reviewed: they hold, with wording.

---
Older queue and status (kept):

# PC queue (unified plan, 2026-12-22)

1. D1 conserved census: **done** (`qca/PREREG_LOCAL_census.md`): vector account exists, per-diagonal and kinematic only.
2. D4 delay map: **done, FAIL** (probe-dependent).
3. D3: **static hole found, FAIL** on inertia (`qca/PREREG_LOCAL_hole.md`). Inverse Anderson part not run (other law).
4. G1: over empty vacuum b is ballistic by theorem; over filled backgrounds open.
   Row notes: `qca/NOTE_rows_D3_D4.md`.

Next by score (P x value / (CPU-h/10 + tokens/100k), estimates):
| G1b transport of the doubly-occupied charge d in filled backgrounds | 0.1 | 30k | 0.7 | 2 | **4.5** |
| D4 p=0.7 | 0.1 | 15k | 0.9 | 0.3 | 1.7 |
| C2b inverse Anderson (other law) | 20 | 80k | 0.5 | 3 | 0.54 |
G1b: **done**: diffusion of d at p=0.2, 0.5; p=0.8 size-dependent, not established. No row closed.
Blocking theorem: **done, reviewed** (`qca/THEOREM_LOCAL_blocking.md`). D4 p=0.7: done (FAIL unchanged).
C2b: premise check only (`qca/NOTE_C2b_flatcoins.md`): the tested flat coins have finite blocks, so no inverse Anderson there.
Minimal-fix search (2026-12-23): degree 3 not found, 14/16 bits undecided; smallest one-end fix is degree 5
(`qca/PREREG_LOCAL_mindegree.md`), and that variant passes the shear bar for waves along a lattice axis only; transport is strongly anisotropic (`qca/PREREG_LOCAL_shear.md`).
Approved queue is used up. Left and not started: C2 generic-coin Anderson (about 100 CPU-h, over the approved cap, score 0.10).

---
Old cost table (superseded):

# Next PC item (2026-12-22)

Score = P x value / (CPU-h/10 + tokens/100k). All numbers are estimates.

| Item | CPU-h | tokens | P(meaningful) | value 1-5 | score |
|---|---|---|---|---|---|
| C3 long-time internal (cell-position) entanglement over the coin family | 2 | 40k | 0.6 | 1 | **1.00** |
| IDEAS_TOP5 #1: l=3 / l=4 dispersion extraction (mostly done: F52/F53) | 0.5 | 30k | 0.2 | 1 | 0.57 |
| C2b inverse Anderson near flat coins (disorder delocalises) | 20 | 80k | 0.5 | 3 | 0.54 |
| C2 Anderson transition, generic covariant coins | 100 | 100k | 0.35 | 3 | 0.10 |
| P1c perp / another P1 variant | 2000+ | 50k | 0.1 | 3 | 0.00 |

Pick: C3 (top score). After timing: bar already met by seed 0, run cut to 500 coins (see prereg). Caveat: it wins because it is cheap, not because it can find new physics
(known style of result). C2b is the best value-3 item if a higher-value run is wanted.

## Row-closing items only (2026-12-23)
D1b range-2 momentum census: done, FAIL (`qca/PREREG_LOCAL_census2.md`). Degree-5 viscosity: side result (other law).
Degree 3 at 14/16 bits: open, does not bear on a row of the current rule.
No other PC item has a realistic chance to close a PHYSICS.md row.

## Status 2026-12-24
- Degree-5 variant, bound sets (N <= 4): FAIL, none (PREREG_LOCAL_bound.md).
- Degree-5 variant, shear at L = 48, 96: bar met, not reviewed; viscosity value not clean at p=0.2.
- Degree-3 momentum: all 14-bit sets none; 16 bits undecided.
- One-end rule family (all maps), bound sets: FAIL, none for N <= 4 in the stated starts (PREREG_LOCAL_family.md).
  A two-end or wider rule change is needed for bound sets; not tested here.
- Whole-node collision rules: bound PAIRS exist (5 found, verified; PREREG_LOCAL_node.md). Different law.
  Next questions: do bound pairs move, survive collisions, and is there a simple rule that gives them.

Update (node rules, not reviewed beyond N=2 with 3-step momentum):
- The 5 bound pairs found with 3-step momentum: a reviewer says binding is trivial by construction and that momentum
  does not set the real motion of the pair. Treat as "a different law has bound pairs", not as a PHYSICS.md result.
- With phase momentum (centre of mass moves as free): N=2 FAIL (exact), N=3 and N=4 also none (all starts finished; "spread" label not exact).

Edge gates (PREREG_LOCAL_edgegate.md): CLOSED. One fragile 3-carrier mover (pair + follower, speed 1/3) in a rule without
momentum; none if momentum is kept (N<=3); pairs alone only comove. Not Universe24; no PHYSICS.md row moves.

**THEOREM_LOCAL_dlinear.md (reviewed):** in the installed law no two things interact both ways (u free, d carried by a
u-only permutation). Do not search this law for interaction-bound bodies again. PHYSICS.md edit is for research/audit.

## Status 2026-12-25 (end of the gate-distance line)
- Installed law: no mutual binding by any 4-slot quartet gate (THEOREM_LOCAL_oneway.md, reviewed); control 0 hits.
- 1 changed edge-word orbit: two-way 4-carrier set that moves (speed 1/2), by blocking; not sturdy (reviewed).
  3 carriers, D <= 2: none.
- Momentum kept (classes M, B), 3 and 4 carriers: no moving two-way set; every branch ends exactly.
  C: the known 1/3 mover; W, C4: none found, spread branches open.
- Flaw found and fixed: `edge.linked` missed blocking (STRICT=1 gives the old test). Only the edge-gate scripts used it;
  bound.py / family*.py use "some rule fired", so their FAIL results are not touched by this flaw (code read, not rerun).
- Not rerun with the fixed test: distance-1 resting gate count, D >= 3 families, soups.
- No queued item has a realistic chance to move a PHYSICS.md row. No run started; a new direction is needed.
