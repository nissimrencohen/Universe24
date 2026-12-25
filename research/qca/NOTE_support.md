# Covariant blocks larger than the quartet (research-only variants). 2026-12-25. Reviewed (one subagent)
Scripts: experiments/support_check.py, q8.py, q8_controls.py, q8_modpair.py. Nothing here is about Universe24 except section 1.

## 1. The PC's one-way theorem (THEOREM_LOCAL_oneway.md): independent check, holds
All 32 gates, all 16 words: the stated variable A is autonomous and, for fixed A, one permutation moves B. This is a
complete finite check of the per-quartet proof (the PC's script sampled random states). No counterexample.

## 2. Which blocks are possible
Assume reversibility is kept by a gate on disjoint blocks of one edge, covariant under left action, with the lone
carrier moving as now (g -> g h), with one disjoint partition per edge. Blocks are cosets gH, H a subgroup of the edge stabilizer (order 16) that contains h.
Such H have order 4 (the quartet), 8 (a Q8) or 16 (the whole edge). No other sizes.
**Invariant of every covariant gate.** The central element z = -1 lies in every such H and fixes node and direction.
So a gate maps z-fixed words (unions of central pairs) to z-fixed words: states made of full pairs only stay so, on any
block. No covariant gate turns one full pair into two single bits when nothing else is in the block.

## 3. Non-autonomy starts at 8 slots
On a number-conserving quartet one of u (pair occupied), d (pair full), s (pair half) is always autonomous (section 1).
On the Q8 block, swapping one orbit (full pair + single) <-> (three singles) leaves none of u, d, s autonomous and keeps
number, reversibility, covariance and the lone carrier (all 96 such swaps).

## 4. Three carriers under the 96 swaps (PREREG_q8.md, complete for this family)
Criterion, after review: no carrier subset may evolve alone inside the orbit, **even ignoring the g / zg label**
(q8_modpair.py). Quartet gates (control): **0**. Q8 swaps: **1,024** (gate, q, start) cases, all resting, at 4 of the
48 onsite turns, **none at the installed turn**. Moving: 0 under every test used.
**Not shown:** that 8 slots is the minimum in the sense of the quartet theorem, or that non-autonomy implies binding.
A carrier-subset test alone is not that sense: it also "finds" binding on quartets, because a full pair counts there as
one object for the theorem and as two carriers for the test. A definition covering full pairs and hidden autonomous
variables is needed first.
**Withdrawn:** the first version's "24,576 two-way orbits" and "minimum block is 8" (the test accepted one-way
composites; then full pairs). Predictions: moving at installed q 0.2, not met; two-way somewhere 0.6, met only in the
narrow sense above.

**Position check, 2026-12-25 (q8_positions.py, not reviewed).** In **none** of the 1,024 cases does the gate hold
together what free motion separates: 512 move exactly as free carriers (only channel labels are exchanged), 512 differ in
positions while the free carriers also stay close. Read "two-way" here as a label or in-place effect, not as binding.

## 5. Stability
A reversible map has no attractor: a perturbed state never settles back onto a periodic orbit. Robustness therefore
needs every state of some neighbourhood to be bound, heuristically by a conserved quantity the escaping states lack.
None was identified here. Disturbing one carrier of bound orbits (150 sampled, one seed, weaker subset test): 20 of
5,888 stay bound (0.3%). The PC's speed-1/2 structure (two full pairs blocking each other) lives in the z-fixed sector of
section 2 and depends on an exact relative phase. This last sentence is an argument, not a check of the PC's states.

**Not covered.** 4+ carriers, other Q8 gates than single swaps, the 16-slot block beyond the PC's runs, gates that
change the lone carrier. No PHYSICS.md row moves.
