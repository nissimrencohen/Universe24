# Degree-3 momentum exchange on the whole 16-slot edge. Registered 2026-12-25, before the full run

**Question** (PREREG_momentum, left "not settled"): is there a covariant gate on one edge (16 slots) with degree <= 3,
conserving number and momentum P = sum R_g(1,1,1), that changes the counts per (site, direction)?
**Reduction** (cloud PREREG_deg3, checked here by hand). Covariance: S_{a.0}(x) = f(a^-1 x), one Boolean f of degree
<= 3. F = 1-2f has integer Fourier numbers k_T/4 with sum k^2 = 16; number conservation gives sum of the linear k = 4;
so total influence <= 40/16, and a used variable has influence >= 1/4: f uses at most 10 slots. Momentum forces a lone
carrier to stay or flip its lift; the flip commutes with everything, so take it unchanged: slot 0 is one of the 10.
**Run.** All C(15,9) = 5005 slot sets. Per set: all f values binary (HiGHS MILP), conservation linear, maximise the number
of 2- and 3-carrier words where an empty (site, direction) class gets a bit. Zero optimum with bound 0 = no exchange.
Degree <= 3 makes words of weight <= 3 enough. Reversibility and the inverse degree are not imposed (weaker assumptions).
**Controls.** Same code (1) without conservation of momentum, (2) with momentum x only: both must find exchange.
**Seen before writing this:** sets 700 and 4600 give optimum 0, control (1) gives 62.
**Stop.** Cap 600 s per set, 3 h total; unsolved sets are reported as open. Any exchange: verify on all 65,536 words.
**Limits fixed now.** Solver-based (floating point), not an exact certificate. One edge, one stage, this additive momentum.
**Prediction.** No exchange in any set 0.95.

## Result (2026-12-25): no exchange. Reviewed (one subagent): holds as worded; now exact
HiGHS: 5005/5005 sets optimum 0 (230 s). Control with momentum x only finds exchange (set 700: 37; set 4600: 0).
The plain LP relaxation is **not** 0 (652 sets positive), so integer branching is needed.
**Exact proof** (reviewer's code, experiments/mom3_exact/; rerun by me): 8 momentum-compatible symmetries give 762 set
classes; all 762 proved zero by branch and bound, each leaf closed by an integer-arithmetic dual bound (about 90 s).
Independent rebuild of slots and momenta; the known degree-5 gate is reported as exchanging by the same pipeline.
**Completeness of the test** (reviewer): the 8 momenta are cube corners, no three in a line, so any count change on 2 or
3 carriers fills an empty class; degree <= 3 then covers all words.
**Theorem.** A map on the 16 bits of one edge that is covariant, of degree <= 3 and conserves number and momentum
sum R_g(1,1,1) leaves every (site, direction) count unchanged. Reversibility is not used. Gates on sub-blocks of one
edge (quartet, Q8 cosets, one end) are special cases. So within degree 3 a one-edge gate then free crossing exchanges no
momentum, and there is no sound-like mode of this momentum. Prediction 0.95: met.
**Not covered:** other block supports (all channels of a node, face blocks), several stages or clock-dependent gates,
laws that are not block gates, gates that change number, other momenta (non-additive, non-onsite), degree >= 4 (the known
exchange has degree 5).
**Proposed for MIN_LAW_CHANGE rank 3 (cloud file, not edited):** "one-edge gates of degree <= 3 cannot exchange momentum
(PREREG_LOCAL_mom3, exact)". PHYSICS.md Maxwell row stays Unestablished, narrowed.

## Other block shapes (registered 2026-12-25 before running)
Blocks of a disjoint left-covariant partition are cosets gH of a subgroup H of 2O, at any positions. The equations depend
only on the channels and their momenta. H inside an axis stabiliser (order 16): covered above, also when the block sits
at one node. H = 2T (24): its momenta are 4 tetrahedron corners, so number and momentum fix every count (no exchange at
any degree); likewise order 3, 6. Left: H = line stabiliser of a diagonal (order 12, 6 momenta, not inside order 16)
and the whole node (48). **Run:** order 12, all 2^12 words, degree <= 3, MILP. A solution: verify on all words,
bijectivity and inverse degree, then reviewer. **Prediction:** an exchanging degree-3 map exists 0.3; one with inverse
degree 3: 0.15.

## Other blocks, result (2026-12-25, not separately reviewed)
Order 12 block, degree <= 3: no exchange. HiGHS bound 0, and exact by branch and bound with integer dual bounds (5 nodes,
experiments/mom3_block12_exact.py). Controls: a hand-built covariant conserving bijection that exchanges exists on this
block (degree 11) and satisfies the same constraint system with positive objective; a non-conserving degree-1 map is
rejected by the momentum rows. Prediction (exists 0.3): not met. Degree 4: the solver found none but did not report
optimality, so no claim.
**So, for one disjoint left-covariant block partition:** no degree-3 momentum exchange for any block except possibly the
whole node (48 channels).

## Whole node (48), search. Registered 2026-12-25 before running
The <= 10 reduction holds (one f, regular action of 2O); C(47,9) sets is too many to enumerate. Sample slot sets built
from translates that can balance momentum, solve each with HiGHS as above (lone carrier may rotate about its momentum).
**Stop:** 6 h on 10 processes. A hit: verify on words, bijectivity, degrees, then reviewer. No hit: report the number of
sets; **not** a proof. Prediction of a hit: 0.05.

## Whole node, first run (2026-12-25): failed run, partial data only
No hit in about 19,500 sets (counts flushed every 50, so a lower bound): 19,285 zero, 210 no solution space, 26 no point.
These came from the first 35 minutes only. **The 6 h run did not happen:** all 10 workers died, `Pool.map` then waited
for their lost tasks until stopped by hand after more than 14 h. Replaying one seed gives an access violation inside HiGHS
(`scipy.optimize.milp`) at its set 427. The 6 h limit was checked only inside the workers, so nothing enforced it.
**Fix:** `mom3_node.py` now has a parent that owns the wall limit, runs each seed as its own process, restarts it after a
crash or a 300 s stall past the offending set, and counts both. Tested: 180 s on 6 processes gave 2,874 sets, 1 crash
recovered, no hit, no process left. Sets that crash the solver are **not judged**. The registered search stays open.

## Whole node, registered 6 h run (2026-12-26, commit 3b009d9): no hit
Ran the full 21,600 s on 10 processes: 327,758 set draws (repeats across processes not removed).
323,300 zero (solver reports optimal), 2 zero without optimality, 538 no point within the time limit, 3,918 no solution
space, 128 solver crashes and 8 stalls (not judged). **No degree-3 momentum exchange found.** This is a sampled search
with a floating-point solver: **not** a proof. Prediction (hit 0.05): not met. The whole-node case stays open.
This closes the registered search; more sampling of the same kind is not planned.

## Review of the other-blocks result (2026-12-26): holds
All 35 subgroups of 2O enumerated; independent MILP on every subgroup of order <= 12 with dependent momenta gives bound 0
(it does find exchanges with x-momentum only on order 8). One order-12 group (axis (1,1,1)) has only two momenta: trivial.
The 12-block exact proof reruns (5 nodes). It has no degree-3 positive control; the exact certificate does not rest on one.
**Wording to use:** for ONE stage of one disjoint left-covariant block partition, a block gate of degree <= 3 that conserves
number and the momentum sum R_g(1,1,1) cannot change the number of carriers per momentum in a block, for every block type
except possibly the whole 48-channel node (searched, no hit, not a proof). Other momenta, degree >= 4 and several stages
are not covered.
