# Scorecard (2026-12-24, no new runs used to make it)

**Full per-experiment record:** `LEDGER.md` (both sessions). This file keeps the ranking notes only.

Counts are from headings and result blocks; groupings and CPU-hours are rough estimates from memory of run times,
not measurements. "Row" means a row of docs/PHYSICS.md marked Unestablished.

| track type | about how many | outcome | rough CPU-h | rows moved |
|---|---|---|---|---|
| Reproduction / red-team of the repository (F1-F59 area) | ~25 | reproduced; some headline claims weakened (F4: support = free support) | <2 | 0 |
| Analytic proof / derivation | ~8 | mostly succeeded: F83/F86 lemmas, F94 bound c <= 1/3 (Universe24-Q), PC blocking theorem, no-bound-set corollary, 4-carrier proof; N170 partial | <0.5 | **1 narrowing** (clocks, massive bodies) |
| Preregistered prediction runs (Universe24-Q cone descents, N1-N173) | ~170 | mixed pass/fail/unscored; a detailed picture of one optimisation landscape | several hundred | 0 |
| Parameter scans / optimiser nulls (F52, F60-F66, C3, G1b) | ~20 | mostly "not reached" or descriptive | ~50-100 | 0 |
| Searches (pair binding P1*, momentum fix, clocks, D1/D3/D4) | ~15 | mostly FAIL; two positive finds in other laws (degree-5 fix is viscous; H-W2 coins) | ~30 | 0 (D-items gave scope statements) |

**Rows closed: 0. Rows narrowed: 2** (today's PHYSICS.md edit, clocks and massive bodies).

**Check of the coordinator's read.** Right that analytic items produced the firm results and that scans and long
descents did not move any row. Two corrections: F52 is a registered bar NOT met, not a positive result; and the
"free pair-occupancy" theorem is the PC's (THEOREM_LOCAL_blocking.md, 2026-12-22). The cloud rediscovered it on 12-23
without reading it; the new part was only the no-bound-finite-set corollary.

**Lesson for ranking.** Universe24-Q descents cost the most and cannot touch a row of the installed law. Exact,
finite, exhaustive questions about the step rule or its nearest variants cost seconds to hours and give yes/no.

## Ranking now (score = P(meaningful) x value / (CPU-h/10 + tokens/100k))
| item | P | value | cost | score | owner |
|---|---|---|---|---|---|
| G1: all covariant number-conserving quartet gates that keep vacuum propagation (32), exhaustive bound-set search | 0.6 | 5 | 0.5 h, 40k | 6.7 | cloud, **running** |
| Degree-5 variant and degree-3 verdict | - | - | - | - | PC (not duplicated) |
| Gates on larger neighbourhoods / degree-5 bound states | 0.3 | 5 | hours | ~2 | next, if G1 finds nothing |
| Universe24-Q descents | 0.3 | 1 | 4-8 h each | <0.5 | stopped |

A variant gate is a different law: a result there does not close a Universe24 row. It says which assumption has to go.

## Update after G1/G2 (2026-12-24)
G1 and G2: no moving or interacting bound set in the 32-gate class (2 carriers exhaustive; soups, 1.43e9 groups, no hit).
Rows moved: 0. Next top item: **G3**, onsite turn x gate (1,536 laws), P 0.6, value 4, cost 2 h: running.

## Update after G3/G4 (2026-12-24)
G3 (1,536 laws) and G4 (512 at-rest laws): no moving bound structure. New exact result: 12 onsite turns confine every
carrier to radius 2 (variants only). Rows of the installed law moved: 0. Next: G5, deep search on the 13 laws where a
moving composite is most plausible (P 0.15, value 4, 1 h). After G5 the soup line stops whatever the outcome.

## Update 2026-12-25 (G5, H1)
G5: 0 moving (25 resting hits). Soup line closed: G1-G5 moved no row. H1 (holes on the full background) duplicated the
PC's closed item; second rediscovery for the same reason (research/local-census not read before registering).
**Rule from now:** read that branch before registering anything.
**Lanes.** The PC holds variant gates (edge and distance classes), backgrounds, and the u/d theorems. No cloud item found
that is both unclaimed and likely to move a row (P x value near zero for further soups), so no new run is started.

## Update 2026-12-25 (lane from coordinator: supports, then general states)
Note qca/NOTE_support.md (narrowed after review): 8-slot blocks give resting 3-carrier sets with no independent part,
none at the installed turn; no motion. S1 (general integer states, installed law): no periodic orbit in 64,152 starts.
Rows moved: 0.

## Deg-3 (cloud, 2026-12-25)
- Can a degree-3 gate bind two ways? 8 slots: no positional binding in any of 136 gates (**reviewed**).
- 16 slots, whole class: no two-way positional binding in any degree-3 gate with degree-3 inverse (288 representatives,
  complete enumeration, **reviewed**). The nine symmetric subclasses agree with it.
- Binding hits found on 13 out-of-class gates (S^-1 degree 5) are label exchanges with free-motion positions; the same
  holds for the earlier degree-7 "resting two-way" cases in the sense that nothing free motion separates is held.
- No PHYSICS.md row moves.

## Deg-5 (cloud, 2026-12-26): two-stage clocked laws
- 25,280 ordered gate pairs with no common one-way type, both schedules, two edge partitions, 48 turns: no strict two-way
  hit among three carriers, in the registered starts only (**reviewed**, PREREG_deg5). Predictions all not met.
- Implementation error (ours, found by the reviewer): the second partition repeated the first; fixed and rerun.
- Second solver on Deg-4: 71 of 209 classes confirmed, none missed, 138 unconfirmed. No PHYSICS.md row moves.
