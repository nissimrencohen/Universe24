# Smallest gate change with two-way interaction. Registered 2026-12-25, before the full runs (PC session)
**Claim of work.** PC: edge gates by distance from the installed law. Cloud G3 (quartet gates x onsite turns) is not repeated.
**Why not the quartet.** THEOREM_LOCAL_oneway.md (review pending): no covariant number-keeping 4-slot gate has two-way
interaction at any turn q. So the gate must act on more slots; the edge (16 slots) is the next size.

**Variant laws, NOT Universe24.** Tick = S on every edge word, then the free step. S = U o tau, U = installed gate.
tau is a number-keeping covariant bijection of edge words; lone carriers unchanged. Kept: reversibility, locality (one
edge), the 48-element covariance, number, the lattice, channels, onsite turn. Given up: momentum in general (reported
per hit). **Distance** = number of word orbits where S differs from U. 1 = tau acts inside one orbit; 2 = two such
changes, or a swap of two orbits.

**Two-way interaction:** no proper part of the set evolves inside the whole as it does alone (a part that does is a
source that nothing acts back on). **Hit:** linked (edgegate prereg 2), unequal velocity labels at some tick, returns up
to translation, two-way. Moving if the drift is non-zero.
**Domain.** All 10,324 starts with 3 carriers (pair on one edge, third within 1 step); all gates of distance <= D,
generated on demand, exact for these starts (branches that end open are counted). D = 1, then D = 2.
**Scattering** at distance 1 or 2 is expected from the construction and is not counted as a result by itself.
**Stop / next.** Hit: array replay, then prereg 2 robustness (perturbations and collisions, >= 50% to count as sturdy)
and linked mover. No hit at D <= 2: soups with 4-12 carriers over the distance-1 and weight-2 distance-2 gates.
**Predictions.** Two-way bound 3-set at D <= 2: 0.2. Moving: 0.08. Sturdy: 0.02.
**Controls.** Stepper with U equals `model.sector_map`; the known class-A edge mover passes linked and two-way.
**Cap.** Time 33 starts first; wall cap 2x the estimate, 11 processes.

**Amendment, after the control and the 33-start timing, before the full runs.** The control shows the known class-A edge
mover (edgegate) is linked, two-way and differs from the installed gate on only **2** orbits. So a D = 2 hit is expected:
it is the positive control of the search, and the D <= 2 predictions above are void for it. Open: whether D = 1 has any hit
(0.1), whether D = 2 has a different mover family (0.2), whether any hit is sturdy (0.03).
Estimates: D = 1 1,106 s, D = 2 1,220 s (both include start-up).

**Note after the theorem review (before reading any full-run result).** The two-way test (no proper part evolves inside
the whole as alone) is necessary but not sufficient: a doubled pair scattering off a single passes it even where pair
counts are triangular. A bound hit with unequal velocity labels cannot have free u; each hit is also checked for that.

**Correction, before the D >= 3 runs.** The control miscounted: the old mover's completed rule differs on **3** orbits, not
2. The search offered only one-orbit changes and swaps, so it was not complete for D >= 3 (longer cycles). Replaced by
lazy injective chains (closed on words never met), exact for every D; parts run alone in the two-way test branch too.
Positive control of the new search: from the old mover's start, D = 3 finds 14 two-way hits (12 moving).
D = 1 and 2 are rerun with it. Predictions: D = 3 finds the old family (certain); D = 4 a different family: 0.3.

**Post hoc widening (registered before it runs, after the radius-1 results).** The third carrier within 1 step misses a
structure whose third is far while the pair meets. Rerun D = 2 with radius 4 and D = 3 with radius 3 (caps 2 h each).
Radius-1 results: D = 1, 2 no hit; D = 3 and unlimited the same two movers. Prediction: D <= 2 stays empty: 0.85; a new
mover family at D = 3, radius 3: 0.2.

**Soup stage (the registered step for "no hit at D <= 2"), details before running.** `experiments/edge_soup.py`: all
8,127 gates (distance 1 on word weights 2-4: 2,331; two weight-2 single-orbit changes: 5,460; weight-2 orbit swaps: 336),
5,000 soups each (4-12 carriers in a box of side 2-3), 600 ticks, split at distance 12, groups of 3+ tested for
recurrence within 1,200 ticks with unequal velocity labels; candidates verified in Python (linked, two-way).
Control passed: compiled stepper = Python stepper; all 6 known D = 3 mover gates are rediscovered by the soups.
Limits: random starts, weight >= 5 words are only changed by nothing here, weight-3/4 distance-2 gates are not covered.
**Prediction:** some distance <= 2 gate has a two-way bound set with 4+ carriers: 0.15. Wall cap 2 h.

**Results so far (distance).** 3 carriers, exhaustive: D <= 2 none; D = 3 and unlimited: the same 6 motions. Soups
(distance <= 2): 165 gates with resting 4- and 6-carrier sets. The reviewer showed "none at distance 1" was wrong (soups
are weak). Exhaustive one-node 4-carrier scan (`edge_cage.py`): **8 of 2,331 distance-1 gates** have resting two-way bound
sets (10 motions; installed law 0). Collisions and perturbations leave at most 2% bound: not sturdy.

**Mover question, registered before running (`edge_mover.py`).** The 8 distance-1 cage gates: (a) every 4-carrier state
with all carriers within 1 step of a site and two on one edge (exact, 300 ticks); (b) moving-only soups, 4-12 carriers,
100,000 per gate per round, candidates verified (linked, two-way, drift). Positive control: (b) finds movers under the
known D = 3 gates. **Prediction:** a linked two-way mover at distance 1: 0.15; sturdy: 0.02. Cap 2 h.

**Mover result (2026-12-25): none found.** (a) exact: 6,692,568 starts x 8 gates, 0 linked two-way movers (32 BOUND
results, all failing the mover-and-two-way test; 300 ticks). (b) control passed (5/5 moving D = 3 gates refound); 5,000,000
soups per gate, 24.9M groups, 0 candidates. This is "none found", not "none exists": (a) covers only 4 carriers near one
site with a pair on an edge; (b) is random.

**Verdict (line closed).** The smallest gate change that gives a two-way bound set is 1 changed word orbit (0 is the
installed law, which has none by THEOREM_LOCAL_oneway.md). It gives small resting cages from an added pair-reflecting rule:
partners alternate, velocity-label momentum is not conserved, and collisions and perturbations break them. No moving
structure was found there. The smallest distance with a moving two-way set found so far is 3 (3 carriers, not sturdy).
Not reviewed: the exhaustive cage scan and the mover search (no significance is claimed). No PHYSICS.md row moves.

**Addendum, registered 2026-12-25 before running (`edge_dist4.py`): 4 carriers over every gate within distance 2.**
The 3-carrier search found nothing at D <= 2; 4 carriers were scanned only at distance 1. Now: the lazy-chain search
(all gates within distance D) from all 4,064 one-node 4-carrier states, D = 2. Positive control: at D = 1 it must find
exactly the states of `full_Dcage.jsonl`. **Prediction:** a moving two-way set at D = 2: 0.2; sturdy: 0.02.
**Scope:** one-node starts only. It cannot move a PHYSICS.md row (variant law). If none: D = 2, 5 carriers, only if the
timed sample says under 3 h. Cap: 2x the sample estimate, at most 4 h.

**Correction, 2026-12-25 (reviewer, reproduced).** The registered hit needs "interactions join all carriers over 2
periods". The code (`edge.linked`) counted only words that S changes, so it dropped interaction by blocking (a larger
word on which a pair's rule does not fire). "No mover at distance 1" was **wrong**, and other "none" results of this
line may be too few. Fix: the two-way test alone (it already excludes independent parts); `STRICT=1` gives the old test.
Rerun: 3 carriers D = 1, 2; 4-carrier one-node D = 0 (negative control, must be 0), 1, 2; the distance-1 one-node scan.

**Corrected verdict (replaces the verdict above).** Smallest gate change with a two-way set: **1 changed word orbit**, and
it can also **move**: 4 carriers on one node, speed 1/2 (periods 4 and 8; 2 motions, `edge_dist4.py 4 1`). The two pairs act
only by blocking each other's rule (they fail the stricter "fired rule joins them" test). Not sturdy: perturbed stays
0/200, collisions at most 1/200 stay. Controls: the installed law (distance 0) gives 0 hits from the same 4,064 states.
3 carriers, D <= 2: still none (10,324 starts each, unfinished 0). The motion is found by search on a chosen word, in a
variant law that keeps none of C, W or velocity-label sum; no PHYSICS.md row moves. Reviewed: the blocking motion and its
reproduction. Not rerun with the fixed test: the d1 gate count (8), D >= 3, the soups.

**Reruns with the fixed test (2026-12-25).** Distance-1 one-node scan: **13 of 2,331 gates** have two-way sets (the old
test found 8), 40 hits, 4 moving; installed law 0. 3 carriers D = 3: unchanged (98 hits, 84 moving). Classes W (3 and 4
carriers) and C (4) with a 3,000-tick horizon: still no hit. Not rerun: D unlimited, the random soups.

**Review of the negative results (one subagent): hold with wording.** 3 carriers, D <= 2: no two-way set among the 10,324
starts; every branch ends periodic-free, one-way or separating. "unfinished 0" had hidden 8,951 (D = 1) and 14,051
(D = 2) "spread" branches; the reviewer's 3,000-tick closure check finds that all of them separate.
