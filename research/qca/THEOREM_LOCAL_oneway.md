# No 4-slot quartet gate gives mutual binding: pair counts evolve triangularly. PC session, 2026-12-25. Reviewed
**Scope.** Prepared Boolean states, Z^3 or a torus L >= 3. The class: the 4-slot quartet gate conserves number, commutes
with the quartet's cyclic symmetry C4 (this is what the 48-element covariance imposes on one quartet) and moves a lone
carrier as now. These are the 32 gates of G1 (shift s for adjacent pair: 4; opposite pair: 2; triple: 4). Any onsite
right turn q (48), so also the 1,536 laws of G3.

## Why the class is complete
C4 acts on the six weight-2 words in two orbits: four adjacent (free orbit), two opposite (stabilizer C2). An equivariant
bijection preserves stabilizers, so no gate in this class turns "two single pairs" into "one double pair" or back.
Weight 1, 2 adjacent, 3 are free orbits (4 shifts each), opposite has 2.

## Statement
Per central pair {g, zg}: u = OR, d = AND, s = u xor d. Every gate has one variable A that evolves alone without
interaction, and the rest B evolves by a rule that is linear in B (union of B = union of evolutions) for a fixed A.

| gate | A | motion of A | B, driven by A |
|---|---|---|---|
| opposite pair moves (s_opp = 1), 16 gates incl. installed | u | free flight | d |
| opposite held, triple shift even, 8 gates | d | stays on its site | s |
| opposite held, triple shift odd, 8 gates | s | free flight | d |

## Proof
u changes only if a word with one occupied pair stays one pair on the same end: only the opposite word. So for
s_opp = 1, u is free. For s_opp = 0 look at d. Words: lone, adjacent: d = 0 before and after. Opposite (held) and full
(fixed): d unchanged. Triple: the doubled end stays (even shift) or moves to the other end (odd shift). So for even
triple shift d never moves. For odd triple shift look at s: lone moves across; adjacent keeps one single at each end;
opposite and full have none; triple: double and single exchange ends, so the single moves across. So s is free.
B given A: in each quartet the B values of the two ends are kept, exchanged, or (s given d) moved as the d values of
that quartet say. Two B carriers in one quartet never change each other's result. QED

## What follows
In all 32 gates at any q: B never acts on A, and B carriers never act on each other (A fixed). So **no set is held in
position by mutual action** between A and B parts or among B parts; A carriers are never acted on. One-way composites
stay possible. Collisions that change **both objects** relative to their separate evolution still occur: in the installed
gate a doubled pair and a single in one quartet are both held. In u/d terms d is handed over; as objects it is two-body
scattering. So this result does not deny scattering. The g/zg label of a single pair is a third, passive variable: set
by the counts, never affecting them; two singles can flip each other's labels (adj shift != 1).
It is consistent with G2's null; it does not explain why no one-way composite was found. A soup hit under G1/G2/G3
cannot be a mutually bound one.

## What a change must break
At least one of: (a) the 4-slot neighbourhood (a gate on more slots), (b) number conservation, (c) covariance.
The onsite turn (G3) is not enough. This PC search takes (a) and keeps number, reversibility and all covariance.

## Check
`experiments/oneway_check.py`: all 32 gates x 48 turns x L = 3,5, random states, 4 updates each (12,288 updates):
autonomy mismatches 0 (autonomy only); the check stepper equals `model.sector_map` for the installed gate (0 bits differ).
Reviewer (own code, 32 gates x 48 turns): autonomy 0 fails, union of B 0 fails, counts depending on g/zg 0. The first
wording ("no two parts can act on each other") was wrong and is fixed above.
