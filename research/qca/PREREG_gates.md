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
