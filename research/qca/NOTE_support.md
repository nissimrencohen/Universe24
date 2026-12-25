# Smallest covariant block that allows two-way binding (research-only variants). 2026-12-25. Review pending
Scripts: experiments/support_check.py, q8.py, q8_controls.py. Nothing here is about Universe24 except section 1.

## 1. The PC's one-way theorem (THEOREM_LOCAL_oneway.md): independent check, holds
All 32 gates, all 16 words: the stated variable A is autonomous and, for fixed A, one permutation moves B. This is a
complete finite check of the per-quartet proof (the PC's script sampled random states). No counterexample.

## 2. Which blocks are possible
Assume reversibility is kept by a gate on disjoint blocks of one edge, covariant under left action, with the lone
carrier moving as now (g -> g h). Blocks are cosets gH, H a subgroup of the edge stabilizer (order 16) that contains h.
Such H have order 4 (the quartet), 8 (a Q8) or 16 (the whole edge). No other sizes.
**Invariant of every covariant gate.** The central element z = -1 lies in every such H and fixes node and direction.
So a gate maps z-fixed words (unions of central pairs) to z-fixed words: states made of full pairs only stay so, on any
block. No covariant gate turns one full pair into two single bits when nothing else is in the block.

## 3. Non-autonomy starts at 8 slots
On a quartet one of u (pair occupied), d (pair full), s (pair half) is always autonomous (section 1). On the Q8 block,
swapping one orbit (full pair + single) <-> (three singles) leaves none of u, d, s autonomous, keeps number,
reversibility, covariance and the lone carrier (checked word by word).

## 4. Non-autonomy is enough for two-way binding, not (here) for motion (PREREG_q8.md)
96 such gates x 48 onsite turns, every interacting 3-carrier orbit (complete): 24,576 two-way bound orbits, all resting,
periods 2, 4, 8, 12, 24; 49,152 escape; **0 moving**. Predictions: two-way 0.6 met; moving at installed q 0.2 not met.
So the minimum block for two-way binding in this family is **8 channels** (4: impossible, section 1; 8: found).

## 5. Stability
A reversible map has no attractor: a perturbed state never settles back onto a periodic orbit. "Stable" can only mean
that all states of some neighbourhood are themselves bound, which needs a conserved quantity that the escaping states
do not have. These gates have none beyond number: disturbed bound orbits stay two-way bound in 59 of 5,888 cases (1.0%).
The PC's speed-1/2 structure (two full pairs blocking each other) lives in the z-fixed sector of section 2 and depends
on an exact relative phase; a disturbance leaves that sector or misses the phase. This paragraph is an argument, not a
check of the PC's states.

**Not covered.** 4+ carriers, the 16-slot block beyond the PC's runs, gates that change the lone carrier. No
PHYSICS.md row moves. Predictions about moving structures on 8 slots with more carriers are open.
