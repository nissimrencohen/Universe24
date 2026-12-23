# Can retained cycles serve as clocks? (PHYSICS.md row "Operational material proper clocks")
Registered 2026-12-23, before any simulation. Installed law, unchanged, on Z^3, finitely many occupied slots.

## Derived before registration (not predictions)
A carrier at (x, g) has one quartet: edge {x, x+n_g}. If exactly 3 slots are occupied it stays at x and turns to
g h^-1 T; otherwise it goes to x+n_g in channel g T. Free motion shifts by R_g(1,1,1) every 3 ticks. With fewer than
3 carriers nothing is ever held, so 1 or 2 carriers can never form an interacting cycle.

## Definition
Material cycle: a finite set of carriers whose state repeats up to a translation, with at least one hold per period.
(Free carriers moving in parallel also repeat but do not interact; they are excluded.)

## Questions
- Q1 (N = 3, complete): does a material cycle exist? Every such orbit passes through a held state, and up to translation
  there are finitely many. After a hold the three are within one edge, so relative free motion either stays 3-periodic
  or separates for good; 30 hold-free ticks decide escape. The enumeration is therefore a proof either way.
- Q2 (N = 4..6, bounded search, NOT a proof): held triple plus extra carriers nearby.
- Q3 (only if a cycle is found): are there cycles of the same carrier number with different drifts, and how do their
  periods depend on drift? Criterion for this step is registered before it is run.

## Predictions
P(Q1 finds a cycle) = 0.3. P(a cycle exists for some N <= 6) = 0.45.

## Stop rule
Cap 1 CPU-h or 60k tokens. No cycle: record the result (Q1 exact, Q2 bounded) and stop. A positive result alone does
not close the row: proper-time calibration is still required. The simulator is checked against `model.sector_map`.

## Result (2026-12-23)
- Q1 (exhaustive, proof by enumeration): **no 3-carrier material cycle**; all 192 held states escape.
- Q2 (bounded, not a proof): no cycle in 589,248 (N=4), 1,075,028 (N=5, random, 600 s cap) and 873,276 (N=6, same) starts.
  Escape is declared after 60 hold-free ticks.
- Both predictions (0.3, 0.45) resolved as "nothing found". Stop rule applied. The PHYSICS.md row stays open.

## Next item (registered before computing): can finite material cycles exist at all?
Route: in a drift-free finite cycle, take the plane x = M of largest x ever occupied. No carrier there may face +x
(its quartet has at most 2 occupied slots, so it would leave). If no sequence of held/free turns leads from entering
that plane to facing -x while never facing +x, no drift-free finite cycle exists. Prediction: P(route proves it) = 0.15.
Stop: if such a sequence exists, the route fails; record and stop (20k tokens).

### Result: the route fails
On the plane, 32 frame states are reachable without facing +x, 8 of them facing -x, so an entering carrier can leave
(k2 check: experiments/plane_route.py; it ignores the other carriers each hold needs). Existence stays undecided.

## N = 4, exact event test (registered before running)
**Derived first (not a prediction):** a held triple holds two slots at one node, channels g and g h^2. h^2 is central, so
under both free and held turns the two keep the same node and differ by h^2 forever: a permanent pair D. Two pairs make
quartets of 4, never 3. So a 4-carrier material cycle is D plus two singles c, d, and each hold is D with one single.
**Test:** start from hold (D, c); D runs free for tau ticks; place d in a free slot of D's quartet (hold 2), then follow
exactly (event driven: between holds motion is free, and the next meeting is solved, not cut off by an idle limit).
All tau <= 3000. Outcome per start: cycle, escape (no meeting ever), or open after 200 holds.
**Scope:** complete for orbits with some hold gap tau <= 3000 before the single changes; larger gaps are not covered.
Also check that escape patterns stop depending on tau (largest tau giving more than the typical number of holds).
**Prediction:** P(a 4-carrier cycle is found) = 0.15. **Stop:** cycle found: verify with model.sector_map; none: record.
Estimate 0.1 CPU-h, 20k tokens; cap 2x. Rows: "proper clocks", "massive bodies". A negative narrows them, closes neither.

### Result: no 4-carrier material cycle exists (proof for every tau)
- Lemma (192 held states): after a hold, the pair and that single never share a quartet again (free motion, solved exactly).
- After holds (D,c) then (D,d), the meeting condition D-c is linear in (m, k), tau = r + 6m: **no integer solution in any of
  the 2304 classes** (7680 conditions; experiments/clock4_all_tau.py).
- So any 4-carrier configuration on Z^3 has **at most 2 holds in its whole history**; with 3 carriers, at most 1. No
  material cycle with N <= 4. Independent bounded run: 1,152,000 starts (tau <= 3000), all escape after the second hold;
  the follower matches tick-by-tick simulation on 1500 starts. Solver control: 3000 planted solutions, 0 missed.
- Prediction 0.15 resolved: none. Narrows the "proper clocks" and "massive bodies" rows for N <= 4; closes neither.

## N = 5 with two pairs and one single (registered before running): a "light clock"
The single s could bounce between pairs D1 and D2. Same event follower, holds counted when a quartet has exactly 3.
Start: hold (D1, s), then D2 placed where it makes s's next hold after tau <= 3000 ticks. Outcome: cycle / escape /
open (200 holds). Bounded search, not a proof. Prediction P(cycle) = 0.15. Stop: found: check with model.sector_map;
none: record. Estimate 0.05 CPU-h, 15k tokens; cap 2x.

### Light clock (5 carriers: two pairs + one single): none, tau <= 3000
First launch void (implementation error: the follower held the pair that was not in the quartet). Fixed; matches the
tick simulation on 1500 starts. 576,000 starts: all escape, no further hold. Prediction 0.15 resolved: none.

## General claim (registered before the dense-state test; the argument below was found first and is disclosed)
Class c = {g, g h^2} at node x, n = number occupied (0..2), u = [n >= 1], w = [n = 2].
A quartet is two classes A, B. A hold needs (n_A, n_B) = (2,1) or (1,2); there u_A = u_B = 1, so keeping and rotating
give the same u. h^2 is central, so the onsite turn maps classes to classes. **Claim C1: u evolves by free transport,
for every state.** Two classes of one quartet have different velocities R_g(1,1,1). Hence:
- **C2:** N_v = number of occupied classes with velocity v is conserved for each of the 8 v (degree-2 local account).
- **C3:** no finite set of carriers on Z^3 stays bounded up to a translation while ever holding: bounded requires equal
  velocity for all classes, and equal-velocity classes never share a quartet. No material cycle, for any N.
- **C4:** w stays in place where both classes of its quartet have u = 1, and rides with its class otherwise. In the
  filled background (u = 1 everywhere), w' = onsite turn of w: a point of w is localized, periodic and immobile.
**Falsifier:** one state where the installed law's next u differs from free transport of u, or C4 fails.

### Result of the general claim: C1-C4 hold (one independent reviewer: sound with limits)
Installed Engine: 20 dense runs, 2,400 steps, C1/C2 exact; C4 in 20 filled-background runs. The reviewer re-derived the
channel map from single-carrier Engine runs: 0 failures in 2,800 random states (C1) and 600 (general C4 rule).
**Limits:** C3 is for finitely many carriers on an empty Z^3 (not tori, not infinite backgrounds; a filled background has
localized periodic w points). C2 counts occupied classes, not carriers; nothing exchanges it, so it is not physical
momentum or stress-energy. **All three PHYSICS.md rows stay Unestablished**; clocks and massive bodies are narrowed.
General C4 rule: each w stays iff its partner class is occupied, else rides; w never affects u or another w.
Corollary for node load: with U(x) = occupied classes (free transport), U(x) <= Q(x) <= 2 U(x) for every state.
