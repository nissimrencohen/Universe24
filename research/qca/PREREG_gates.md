# G1: which minimal gate change allows bound finite sets? Registered 2026-12-24, before any run
**Proof step being broken.** The free-occupancy theorem needs the quartet gate never to change which of its two pairs
are occupied. Research-only variants change the gate, keeping lattice, channels, onsite turn, one update and reversibility.

**Class (complete).** Gates that conserve number, commute with the quartet's cyclic symmetry (covariance) and leave a
lone carrier moving as now: shift s of the occupied slots by word type: adjacent pair s in {0,1,2,3}, opposite pair
{0,1}, triple {0,1,2,3}: **32 gates**. The installed law is (1,1,0). No variant is Universe24.

**Definition.** Finite carriers on empty Z^3. Bound set: state repeats up to translation and some step in the period
differs from free motion. Moving if the drift is non-zero.
**Method.** N = 2: every interacting orbit passes through a shared quartet: complete enumeration (proof per gate).
N = 3: bounded search (interacting pair plus a third nearby). Escape is decided by solving future meetings exactly.
Outcome per start: bound / escape / open (2000 ticks).
**Predictions.** P(some gate has a 2-carrier bound set) = 0.5; P(a moving one) = 0.3.
**Stop rule and next.** Moving bound sets found: verify independently (tick simulation on a torus, reversibility, degree
of gate and inverse <= 3), then stage 2 (registered then): period against drift (clock), collisions (bodies).
None for N <= 3: record, widen the class (next prereg). Cap this stage 1 CPU-h.

## G1 result (2026-12-24): no moving bound set
N=2 (complete per gate): 16 gates with the opposite pair held have a resting pair; no other bound set; none moves.
N=3 (bounded, third within radius 3): no bound set. N=4,5,6 (40,000 random starts per gate, radius 2): only resting
pairs (two of them at N=4; at N=5,6 non-recurring starts are two resting pairs after the singles left).
Predictions: resting 2-carrier set exists (P 0.5, yes); moving (P 0.3, no). Implementation errors, fixed before the
recorded runs: the escape test counted a pair's own shared quartet. Controls: installed gate = installed step;
rotation covariance; 1,499 escape verdicts against long tick simulation, 0 contradicted.
The 32 gates are all covariant number-conserving 4-slot gates that leave a lone carrier unchanged.

## G2: soup search for self-holding structures. Registered before running
Random clusters (N = 4..24 carriers in a box of side 2..3) under each of the 16 gates with adjacent-pair or triple
behaviour different from the installed one and opposite pair swapping (opp = 1; opp = 0 pins pairs), plus the 16 opp = 0.
Run 600 ticks, split carriers into groups farther than 12 apart, evolve each group of 2..12 carriers alone: a hit is a
state repeating up to translation (period <= 1200) with at least one non-free step, that is not only resting pairs and
parts that do not interact. **Prediction:** P(a moving hit) = 0.15; P(a resting hit beyond pairs) = 0.25.
**Stop:** a moving hit: verify in Python independently, then report. Otherwise run to 8 h wall on 4 cores, record counts
per gate, then widen the class under a new registration.

## G2 result (2026-12-24): no hit
8 h, 4 cores, all 32 gates: 10.8-11.0 million soups per gate, 43.6-45.4 million evolved groups per gate (1.43e9 total).
Moving hits 0, resting hits beyond pairs 0. Predictions (0.15, 0.25): neither happened. Limits: random box starts, groups
of at most 12 carriers, period at most 1200; this is no proof, and the method had no positive control for a moving
bound set (none is known in this class). Stage result: in the 32-gate class nothing was found to bind.

## G3: vary the onsite turn as well. Registered 2026-12-24, before any run
**Assumption broken next.** The lone-carrier law. The onsite turn q is right multiplication, so every q in 2O keeps
covariance, reversibility, the lattice and the quartets. Free step: x -> x+n_g, g -> g h q^-1 (installed q = ONSITE).
For some q a lone carrier closes a loop (zero velocity); a moving bound structure would then be carried by interaction.
**Class (complete).** 48 q x 32 gates = 1,536 research laws, none but the installed one is Universe24.
**Method.** G2 soup search (same parameters and hit rule), 20 s per law for a first pass, about 2.2 h on 4 cores.
**Predictions.** P(some law has a moving interacting hit) = 0.6. P(such a hit on a q whose lone carrier is at rest) = 0.4.
**Stop.** Moving hits: verify independently with gates.step, then report and register stage 2 (which laws; period against
drift; collisions). No hit: longer passes under a new registration.

## G3 result (2026-12-24): no moving hit
All 1,536 laws, 20 s each (one container restart after 140 laws; resumed). 99.5 million soups, 272 million groups.
Moving hits 0. Resting interacting hits: 480 of the 512 laws whose lone carrier is at rest (1.04 million), 13 of the
1,024 others (15). All 975 printed hits reproduced with gates.step (experiments/soup_q_hits.py); 4-12 carriers.
Control: installed turn q = 5 has none, as the theorem requires. Predictions: moving 0.6, not met; moving on an
at-rest q 0.4, not met. Weak spot: in at-rest laws carriers do not spread, so most clusters exceeded 12 and were dropped.

## G4: small sparse clusters in the at-rest laws. Registered 2026-12-24, before running
The 512 laws (16 q x 32 gates) with a resting lone carrier. Start: 3..8 carriers in a box of side 2..3, pre-run 0 or 40
ticks, group cap 24, same hit rule and period cap. 15 s per law, about 35 min on 4 cores.
**Prediction:** P(a moving hit) = 0.2. **Stop:** moving hit: verify with gates.step, report. None: stop enlarging this
class by soups; next step is an obstruction proof or a larger quartet, chosen on the scorecard.

## G4 result (2026-12-24): no moving hit; an exact obstruction for 12 onsite turns
1.14e9 small clusters in the 512 at-rest laws, 36.4 million resting hits (960 printed, all reproduced by gates.step), 0
moving. Prediction 0.2: not met.
**Exact (experiments/g4_reach.py, exhaustive, any shift s in 0..3 chosen freely each tick):** for
q in {0,1,3,7,9,14,23,29,30,33,43,44} a carrier never gets more than 2 steps (L1) from its start. So no rule of the form
g -> g h^s q^-1, x -> x+n_g [s odd], with any occupancy dependence and any number of carriers, moves a structure.
The other at-rest turns {2,13,24,45}: not confined for free s; observed at most 4 steps under the 32 gates
(16 carriers, 4,000 ticks, 12 starts per gate): observation only. All of this concerns variants; installed q = 5.

## G5: deep search on the laws with a travelling lone carrier and resting composites. Registered before running
The 13 laws with lone_rest 0 and at least one G3 resting hit: [256, 258, 352, 354, 376, 378, 682, 866, 874, 880, 882, 1024, 1026]. 450 s per law in both modes
(large soups, small clusters), about 1 h on 4 cores. **Prediction:** P(a moving hit) = 0.15.
**Stop:** moving hit: verify with gates.step, report. None: the soup line ends here.

## G5 result (2026-12-25): no moving hit
13 laws, 450 s per mode each: 25 resting hits (all reproduced), 0 moving. Prediction 0.15: not met. Soup line ends.
