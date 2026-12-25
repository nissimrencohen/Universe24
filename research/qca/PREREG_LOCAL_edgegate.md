# Bound pairs under gates on a whole edge (16 slots). Registered 2026-12-24, before any run (PC session)
**Claim of work.** The PC session runs this "larger neighbourhood" item. The cloud's G1/G2 use the 4-slot quartet only.

**Variant laws, NOT Universe24.** An edge carries 16 slots (the channels g with F[g] on that axis; 4 quartets).
Tick = S on every edge word, then the free step. S keeps the number, is reversible, is covariant under the 48-element
group, and leaves a lone carrier unchanged. S is chosen on demand, only for words that are met (exact over the whole
family for a given start). All 32 quartet gates of G1 are members.

Two classes. **A:** no further rule. **B:** S keeps the sum of the hop vectors at each of the 3 phases, so the centre
of mass moves as free.

**Definitions.** Bound = state returns up to translation, some S(w) != w for a word with >= 2 carriers. Binding = at some
tick the carriers have unequal 3-step velocity labels. Moving = non-zero translation.
**Domain.** N=2: all 2-carrier edge words up to symmetry (every interacting orbit passes through one: complete).
N=3 (only if the estimate is under 30 min): such a pair plus a third carrier within 1 step.
**Bar.** B: a bound binding pair = PASS (then an independent check and a reviewer before any claim). N=2 none = FAIL.
A is descriptive only: a moving pair is expected, because a free choice of S can glue by construction.
**Predictions.** A moving bound pair: 0.95. B bound binding pair: 0.2 (moving: 0.15).
**Controls.** (1) My stepper with each of the 32 quartet gates equals the cloud's gates.step on random clusters.
(2) The same search restricted to the G1 quartet class finds no moving pair (G1's verdict). (3) S = identity: no bound.
**Cap.** Time a sample first; wall cap 2x the estimate, never over 1 h.

**Amendment (after the first A2 and B runs).** The first A2 hit was two carriers with the same velocity at the same
place; they stay together with no rule at all, so it shows nothing. A now also requires **binding** (unequal labels) and
moving. B already required binding, so B does not change.

## Result (not reviewed)
Controls: stepper vs gates.step 0/640 mismatches (32 gates); quartet class: no moving pair; identity: none bound;
meeting test vs brute force 0/3000 (only 9 meeting cases).
**B (centre of mass moves as free): FAIL.** N=2 (8 starts, 49 branches) and N=3 (10,324 starts, 68,564 branches):
no bound set; every branch ends exactly (escape, free, or free parts). Exact over the whole family for these starts.
**A, N=2** (free choice): 8 starts, 2,384 branches, all exact: no binding bound pair at all. Every bound pair has equal
velocity labels. My prediction (0.95) was wrong.
**A, N=3:** the full domain was not run (estimate 13,603 s over the gate). A sample of 225 starts, run after the gate
(post hoc, to get a positive control), found binding bound sets. One replayed by `edge_verify3.py`: period 6, drift
(2,-2,2), largest gap 2 over 600 ticks; with S = identity the gap is 401. 24 words chosen; covariant, number kept, injective.
**Reading.** In this variant law (not Universe24) a whole-edge gate allows a moving 3-carrier bound set. The 4-slot
quartet gates had none in G1 (N<=3, bounded). The rule was chosen to make it, and it does not keep momentum.

## RETRACTION (2026-12-24): the 3-carrier "bound mover" of 5e7c726 is not bound
The third carrier never shares an edge with the pair. "Pair alone" plus "third carrier with no rule" equals the whole
system on 600 of 600 ticks. It is a same-place pair steered by S, with a free carrier flying beside it. My BOUND test
did not ask that the carriers are linked by interactions, so a parallel spectator passed (and gave the "unequal labels").
The same hit was my only positive control, so the class A search has no positive control yet. The B and A N=2 "none"
results are unaffected: a stricter test cannot add hits.

**Prereg 2 (before the next runs). What counts as a mover.**
1. Linked: over 2 periods, interactions (S(w) != w on a shared edge) join **all** carriers into one group.
2. No split of the carriers into two parts that evolve alone reproduces the whole.
3. Returns up to translation with non-zero drift (this repeats forever, exactly; a long run is only a code check).
4. Speed: |dx|+|dy|+|dz| per period. A lone carrier has 1 per tick, the maximum. "Below light cone" means < 1.
5. Perturbations (one carrier moved by one step or given another channel; rule completed with S = identity wherever
   that stays reversible): counts as sturdy if >= 50% stay within span 10 for 10^4 ticks.
6. Collisions (one or two free carriers aimed at it): sturdy if in >= 50% a linked set with the same period remains.
**Search.** Class A, N=3, full domain (10,324 starts, branch limit 200,000, wall cap 27,000 s). Then, only if a
genuine mover exists, the classes that keep more of Universe24: M (3-step velocity-label sum kept), C (number per side
kept), W (number per quartet kept). Reversibility and covariance are part of every class; dropping them only adds rules.
**Predictions.** A genuine 3-carrier bound set: 0.4. A genuine mover with speed < 1: 0.15.

## Two-carrier fact (`edge_remeet.py`, checked over all 360 two-carrier edge words, not reviewed)
With no rule acting, a pair on one edge is ever on one edge again only if its two labels are equal (24 words, again at
the next tick). The 336 words with unequal labels never meet again (600 ticks). So under **any** edge rule, covariant or
not, a pair that stays linked is always a same-velocity pair. A mover with unequal velocities needs 3 or more carriers.
Positive control: the linked test accepts real interacting pairs ('comoving_moving', 16 cases) and rejects the old
spectator hit. A hand-built bound set with unequal labels does not exist yet (the fact above rules out 2 carriers).

## First full class-A run: BUG, results invalid as a whole (found by the array replay)
The class-A list of images included words on other edges. Then carriers leave their edge and the rule is not reversible.
7 of the 9 hits use such words (rejected). Hits 2 and 4 keep every carrier on its edge. The B "none" results still hold
(their search covered a superset of the valid rules and found nothing). The N=2 "equal labels" results hold likewise.
Fix: images keep the axis of their word. Class A is rerun in full.

Hits 2 and 4 (valid; drift (0,0,4) per 12 ticks, speed 1/3): periodic for 10^5 ticks; no split; array replay with
d4_delay.step(free=True): 0 mismatches; free carriers separate. **Sturdiness: fails the bar.** Perturbations stay: 11/153
(7%). Collisions, mover left: 130/300 and 144/300 (one carrier), 113/300 and 130/300 (two) — all under 50%.

## Fixed class-A run (N=3, 10,324 starts, 4,108,777 branches, not reviewed yet)
7 valid linked bound sets, 6 moving, all speed 1/3 (drift (0,0,4) type per 12, or (0,-8,0) per 24); 1 at rest. All pass
split test, array replay (0 mismatches), 10^5 ticks. All fail sturdiness: perturbations 7%, collisions 21-47%.
0 starts hit the branch limit; 1,364 starts have "spread/undecided" branches, so the list of movers is not complete.

**Before the class runs.** M keeps the sum of 3-step velocity labels; C keeps the number per side of the edge; W keeps
the number in each quartet. Same domain, same test. Predictions for a linked mover: M 0.4, C 0.1, W 0.2.

## Result: which constraint kills the mover (N=3, same domain; review pending)
| class | S keeps | linked bound sets | exhaustive? |
|---|---|---|---|
| A | number only | 7 (6 moving) | 1,364 starts have open branches |
| C | number on each side of the edge (S never moves a carrier, only its channel) | 7 (7 moving) | 1,364 open |
| W | number in each quartet | none found | no: 1,328 starts have "spread" branches |
| M | sum of 3-step velocity labels | none | yes for this domain: 0 open, 0 unfinished |
| B | hop sums at all 3 phases | none | yes |
The C movers also fail sturdiness (perturbations 7%, collisions 37-49%).
**Reading.** Keeping momentum kills it (M, B). Moving carriers between quartets is needed in what was searched (W, not
proved). Moving carriers across the edge is not needed (C). Reversibility and covariance are part of every class.
Predictions: M 0.4 (none), C 0.1 (found), W 0.2 (none found).

## Review (one subagent) and closing verdict
Confirmed by the reviewer: the tick is covariant (also with positions rotated) and reversible; an independent stepper
reproduces the hits; random rules rarely keep these starts together. Corrected (and rechecked by `edge_review_check.py`):
- **One mover, not six.** All 7 class-A hits lie on one orbit up to rotation; the 7 class-C hits also form one orbit.
- **Structure:** a same-place pair that would stay together with no rule, plus one follower held by S. Alone under S the
  pair runs at speed 1; the follower slows the whole to 1/3.
- **Sturdiness is zero, not 7%:** every "stayed within span 10" case is the same orbit or has a free carrier flying
  along. No real one-carrier change stays bound (identity completion only). The collision percentages were not reviewed.
**CLOSED: the mover exists but fails the sturdiness bar.** In a variant law (not Universe24), a hand-selected covariant,
reversible, number-keeping edge rule without momentum lets such a pair plus follower move periodically at L1 speed 1/3.
No PHYSICS.md row moves.

## Recheck with the fixed two-way test, registered 2026-12-25 before running (`edge_mom.py`)
The "linked" test dropped interaction by blocking (PREREG_LOCAL_distance.md). Momentum-keeping "none" results used it.
Rerun classes M (3-step velocity-label sum kept) and B (hop sum kept at each phase), rule S chosen freely within the class:
3 carriers (10,324 starts) and 4 carriers on one node (4,064 states). Hit = returns, moves, unequal labels, two-way.
Positive control: class A, 4 carriers, must find a mover. Negative: S = identity has none.
**Prediction:** a moving two-way set with momentum kept (M or B): 0.35; sturdy: 0.03. Cap 2x the sample estimate, 3 h.
Control note, before the run: 56 random starts in class A gave 0 (no evidence). The positive control is class A from the
4 known mover starts: 4/4 found, identity 0. Sample estimate for M4, B4, M3, B3: about 1,800 s in total.

**Result (not reviewed; negative).** M and B, 3 carriers (10,324 starts) and 4 one-node carriers (4,064): **no moving
two-way set**. Every branch ends exactly (escape, free forever, or free periodic): no interacting periodic set at all, so
the flawed test had not hidden one here. Prediction 0.35: not met. Exact for these starts only; 4 carriers on more than
one node and 5 or more carriers are not covered. No PHYSICS.md row moves.

**Completion, registered before running:** the same for classes W (number per quartet kept) and C (number per side kept),
3 and 4 carriers. Prediction, a moving two-way set: W 0.4, C 0.85. Cap 1,800 s each.

**Completion result (not reviewed).** Moving two-way sets: **C, 3 carriers: 7 starts, speed 1/3** (periods 12, 24; the
known mover family's class; prediction 0.85 met). W 3 and 4: none. C 4: none. The W and C4 "none" are **not exact**:
"spread" branches stay open (W3 1,874; W4 3,440; C4 77,158). W4 and C4 have many resting two-way sets. M and B above had
no open branch. Line closed; no PHYSICS.md row moves.

**Review (one subagent).** M and B: holds (own stepper and rule generator; open branches separate); scope is these starts
only, and the class-A positive control does not test the M/B restriction. W and C: say "no MOVING two-way set found" (W4
and C4 have many resting ones), not exhaustive (spread open), and W has no positive control of its own (read, not rerun).
