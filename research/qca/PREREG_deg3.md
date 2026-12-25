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
on the first). So carrier positions show no two-way action, hence **no two-way positional binding, for any number of
carriers and any onsite turn**.
**Not covered by this:** the g/zg label of half pairs. 24 gates act on it by a three-carrier XOR and at some onsite turns
(found at q = 23) this is two-way over time; it changes no position or count. **Withdrawn:** "no two-way interaction".
**Not covered:** the other Q8 and the one-node block, blocks without the lone partner (that is an assumption), 16 slots,
other or mixed partitions, several stages or a clock-dependent gate, laws that are not disjoint block gates, gates with
deg S > 3 whose second-order sum U + U^-1 cancels to degree <= 3.
Predictions: gates beyond quartet products 0.5, met; one binds (positions) 0.2, not met.
