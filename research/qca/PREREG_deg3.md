# Deg-3: can a gate inside the degree-3 contract bind two ways? Registered 2026-12-25, before running
**Covered already (analytic).** Every number-conserving covariant quartet gate with a free lone carrier (32; degrees 1
and 3): no mutual action (PC one-way theorem, checked here). So the quartet case is closed.
**Gap.** Blocks of 8 (Q8) and 16 (whole edge) slots. Assumed: one disjoint covariant block partition per edge, block
contains the lone partner, gate then free crossing; S = gate relative to free motion, S(lone) = lone; S and S^-1 of
degree <= 3; number conserved; reversible; any onsite turn. Not covered: other partitions, several stages, gates that
change the lone carrier or number.
**Method.** A degree-3 gate is fixed by its values on words of weight <= 3: F(w) = sum_{j<=3} (-1)^(3-j)
C(|w|-j-1, 3-j) sum_{T in w, |T|=j} F(T). Backtrack over equivariant bijections of weights 2 and 3, pruning when a
heavier word is not 0/1; then require bijectivity at every weight and degree of S^-1. Complete for 8 slots if it finishes.
**Then.** For every gate found: all 3-carrier orbits from single-block words, strict criterion (no subset evolves alone,
even modulo g/zg); control: the installed gate (acting on the block's two quartets) is found and does not bind.
**Stop.** Time one sample, cap 2x. A binding degree-3 gate: verify independently, reviewer, report. None and complete: a
theorem for 8 slots; 16 slots only if the same method is timed under 8 h.
**Predictions.** Degree-3 gates beyond quartet products exist on 8 slots: 0.5. One of them binds: 0.2.

## Result, 8 slots (2026-12-25). Reviewed (one subagent): holds for positions, narrower wording
Backtracking could not finish; replaced by a complete all-SAT enumeration (experiments/deg3_sat.py, 71 s). **200** gates
with S of degree <= 3, **136** with S^-1 too; the reviewer's independent encoding gives the identical sets. 104 of the
136 are not quartet products on the lone-partner cosets.
**Allowed wording.** Within one disjoint left-covariant partition into the 8-slot Q8 blocks that contain the lone
partner, gate then free motion, number conserved, lone carrier unchanged: all 136 gates with S, S^-1 of degree <= 3 move
the pair-occupancy counts one way (one of u, d, s by a fixed permutation, its complement by a permutation depending only
on the first). So there is **no two-way positional binding, for any number of carriers and any onsite turn**. (Narrowed after the
16-slot review: a co-located pair may still be deflected as a unit, so "no two-way action on positions" is not claimed.)
**Not covered by this:** the g/zg label of half pairs. 24 gates act on it by a three-carrier XOR and at some onsite turns
(found at q = 23) this is two-way over time; it changes no position or count. **Withdrawn:** "no two-way interaction".
**Not covered:** the other Q8 and the one-node block, blocks without the lone partner (that is an assumption), 16 slots,
other or mixed partitions, several stages or a clock-dependent gate, laws that are not disjoint block gates, gates with
deg S > 3 whose second-order sum U + U^-1 cancels to degree <= 3.
Predictions: gates beyond quartet products 0.5, met; one binds (positions) 0.2, not met.

## 16 slots (2026-12-25): OPEN, stopped under the stop rule (not timed under 8 h); not reviewed
SAT with lazy constraints (experiments/deg3_sat16.py), asking for a degree-3 gate with S, S^-1 where a chosen set of
u, d, s is not autonomous. Found one gate with s not autonomous (u unchanged, 5196 s) and one with u not autonomous
(s unchanged, 2018 s): the 16-slot class is larger than the 8-slot one. In both, for each of the 256 patterns of the
unchanged variable, d is moved by a position permutation (deg3_cond16.py): one-way again, no positional binding from
either. The run asking for all of u, d, s non-autonomous (2 solvers) returned nothing in 7457 s and was stopped by me:
no verdict either way.

## Deg-3b, registered 2026-12-25 before running: 16 slots with an extra internal symmetry (a subclass)
S also commutes with right multiplication x -> x k, k in K, K each subgroup of the order-16 edge stabilizer not inside
{1, z}. Fewer word orbits, so the solver can finish. Per K: ask for a degree-3 gate (S, S^-1) with none of u, d, s
autonomous; UNSAT is a verdict for that subclass only. A found gate is then tested with the 3-carrier strict criterion.
Positive control: K trivial found single-variable gates above. Stop: 1800 s per K, 4 at once; no retry. Predictions:
some K gives a gate with no autonomous variable 0.25; one binds two ways 0.1.

## Deg-3b result and Deg-3c (registered 2026-12-25 before the binding run; exploratory)
Deg-3b: K1, 3, 4, 6, 7, 8, 9: UNSAT (no degree-3 S, S^-1 gate with all of u, d, s non-autonomous in that subclass).
K2, K5: hit the cap; they printed 13 bijective gates with S of degree 3, no autonomous variable, **S^-1 of degree 5**,
so outside the class. Deg-3c: test those 13 for two-way binding anyway (deg3_bind16.py): starts = changed 3-words and
changed 2-words plus a third carrier within radius 1; strict criterion (no proper subset evolves alone, modulo g/zg);
installed turn first, then all 48; 4 jobs, 900 s each, no retry. Prediction: some gate binds 0.3, moving 0.05.
A hit would be a changed law whose rewind is not degree 3: a lead, not a candidate inside the contract.

## Deg-3c result (2026-12-25, not reviewed): no binding
Installed turn: 0 hits in 217,920 starts. Turns 0..8 (cap 900 s per shard, then stopped): 1,912 logged hits of the strict
criterion (moving ones at q = 6, resting at q = 0). **All** have positions identical to free motion at every tick
(deg3_hitall.py): at q = 6 every lone carrier already travels at speed 1 along an axis; the gate only exchanges labels.
The strict criterion counts that as two-way, so it is not enough alone; a hit must also change positions. Turns >= 9 and
unlogged hits were not tested.

## Deg-3d, registered 2026-12-25 before running: K2 and K5 with inverse-degree cuts
Same subclasses; add the necessary constraints S^-1(y)_i in {0,1} for violated heavy words (lazy, INV=1). K2 and K5,
solvers cd15 and g4, 1800 s each, no retry. UNSAT closes that subclass. Prediction: both UNSAT 0.7.

## Deg-3d result (2026-12-25, not reviewed)
K2: **UNSAT** with both solvers (1,682 s and 1,529 s). K5: no verdict in 1,800 s. So 8 of 9 symmetric subclasses have no
degree-3 (S, S^-1) gate with all of u, d, s non-autonomous. This says nothing about the 16-slot class without the extra
symmetry.

## Deg-3e, registered 2026-12-25 before running: K5 once more, longer
Same constraints, four solvers (cd15, g4, m22, cd19), cap 7200 s each (about 4x the time K2 needed); first UNSAT or FOUND
decides. No further run of this subclass. Prediction: a verdict within the cap 0.7; UNSAT given a verdict 0.95.

## Deg-3e result (2026-12-25, not reviewed): all 9 symmetric subclasses closed
K5: **UNSAT** (cd15, 1,826 s; the other three solvers were then stopped). So no 16-slot edge gate with any of the nine
extra right-multiplication symmetries has degree-3 S and S^-1 with all of u, d, s non-autonomous. **Not covered:** the
16-slot class without such a symmetry (no verdict); an autonomous variable does not by itself exclude two-way action, it
was checked gate by gate only for the gates found. UNSAT verdicts have no independent second encoding.

## Deg-4 (registered 2026-12-25 before running): the whole 16-slot class, no extra symmetry
**Reduction (to be reviewed).** Left covariance over the 16 slots: S_g(x) = f(g^-1 x), one Boolean f = S_e of degree <= 3.
Write F = 1-2f = sum (k_T/4) chi_T; k_T are integers at degree <= 3, sum k_T^2 = 16, k_empty = 0 (balanced, by number
conservation), sum over singletons of k_j = 4, hence b = sum k_j^2 >= 4. Total influence sum |T| k_T^2 / 16 <= (48-2b)/16
<= 40/16. A relevant variable has influence >= 1/4 (its derivative has degree <= 2). So **f depends on at most 10 slots**,
e among them (lone carriers fly freely).
**Search.** For each 10-set J containing e, up to Aut(N): all f on J with degree <= 3 (every 4th difference zero),
S_e(lone)=lone, and number conservation on all words of weight <= 3 (hence all). Then filter for bijective S, inverse
degree, and structure: some A of u, d, s autonomous and position-permuted, and B position-permuted for each A. Gates
failing the structure test go to the strict binding test **with changed positions**. Controls: free motion and the
installed quartet gate must be found. Needs degree <= 3 of S only; S^-1 is reported, not assumed.
**Stop:** time 1 class, cap the whole run at 2x the projection, at most 8 h; unfinished classes are reported as open.
**Predictions:** all classes finish 0.8; a degree-3 S, S^-1 gate fails the structure test 0.1; one binds 0.05.

### Deg-4 method change, before the full run (same question, same stop rule)
pysat needed 389 s for one first solution. Replaced by CP-SAT over f's integer monomial coefficients (deg4_cp.py), with
reversibility on 2 and 3 carriers added as a necessary condition (every output word has one source). Timed classes: 7 s,
35 s, > 100 s. Projection 2 h on 4 cores; **cap 4 h**, 900 s per class (a class that hits it is reported open).

## Deg-4 result (2026-12-25). Reviewed (one subagent): holds, with the wording below
All **209** input-set classes complete, none open (CP-SAT; one container restart, resumed from the class logs).
584 distinct reversible number-conserving gates on the class representatives; free motion and both quartet rotations found.
**All 288 with S and S^-1 of degree <= 3 are one-way** (some pair variable autonomous and position-permuted, the other
position-permuted given it). 56 gates fail the structure test; all have S^-1 of degree > 3. Predictions: all classes
finish 0.8, met; an in-class gate fails structure 0.1, not met.

**Allowed wording (replaces "one-way" read loosely).** Within one disjoint left-covariant partition into 16-slot edge
blocks, gate then free motion, number conserved, lone carrier unchanged: every reversible gate with S, S^-1 of degree
<= 3 (288; complete CP-SAT enumeration) moves one of u, d, s by a fixed position permutation and its complement by a
permutation depending only on it. Hence carriers at different pair positions never act on each other two ways, and
co-located pairs never split or merge: **no two-way positional binding, for any number of carriers and any onsite turn.**
A co-located pair can be deflected as one unit (178 of the 288: its two members act on each other); g/zg labels are not
covered. Do not write "no two-way interaction" or "no two-way action on positions".
**Review notes.** Reduction checked line by line; Aut closure (604 images) contains all 8-slot, quartet and subclass-run
gates; the nine subclass verdicts are consistent with the list. Independent encoding (same CP-SAT solver) matched on two
classes, the others timed out: no second-solver confirmation. The 56 gates outside the class had only the finite test.

## Deg-4b, registered 2026-12-25 before running: binding test of the 56 failing gates (outside the class: S^-1 > 3)
All their images under Aut(N). Starts: changed 3-carrier words. Hit = strict criterion AND positions differ from free
motion within 24 ticks; "holds" = free motion separates them as well. Installed turn first, then the other 47; 3 jobs,
3600 s cap. Predictions: a position-changing two-way hit 0.3; one that holds what free motion separates 0.1; moving 0.05.

## Deg-4b result (2026-12-25, not reviewed): complete, no binding
All 48 turns, 56 gate images, 1,277,952 one-node starts. Strict two-way hits that change positions: 49,152 (2,048 moving).
In **none** does free motion separate the carriers ("holds" = 0): the gate changes where they go among carriers that would
stay close anyway. Predictions: position-changing two-way hit 0.3, met; holds 0.1, not met; moving (positions changed,
free also close) 0.05, met in the weak sense only. These gates have S^-1 of degree 5, so they are outside the contract.
Not tested: starts on two nodes, 4+ carriers.

## Second-solver check of Deg-4, registered 2026-12-25 before running
SAT (cadical), independent encoding (4th differences on all 1,024 points, no coefficient variables): per class, block every
listed gate supported on J; any further model must be irreversible overall; the class passes on UNSAT. deg4_sat_check.py,
2 jobs, 600 s per class; class 0 timed at 100 s, projection 3 h, cap 6 h. Unfinished classes: reported unconfirmed.
Change while running (2026-12-26): the 600 s per-class cap could not be enforced (CaDiCaL has no interrupt in pysat), and
classes take about 400 s on average. Continued on 4 jobs instead of 2, skipping finished classes; the 6 h overall cap stays.

**Second-solver result (2026-12-26, cap reached).** 71 of 209 classes finished, all UNSAT (complete): no reversible
degree-3 gate missed by CP-SAT in those classes. The other 138 classes are unconfirmed by a second solver. No claim
changes: Deg-4 stays a one-solver result with a partial (71/209) independent check.

**Second-solver continuation, registered 2026-12-26 before running.** The 138 unconfirmed classes, same script, 4 jobs,
resumed in 2 h slices (projection 10 h, cap 14 h). Finished classes are skipped; any missed gate stops the run.
Change while running (2026-12-26): classes take about 1,600 s and each 2 h slice lost its four unfinished ones, so the
rest runs as one detached job inside the same 14 h cap. After the first slice: 83 of 209 confirmed, none missed.
