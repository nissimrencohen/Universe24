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

## Result, 8 slots (2026-12-25), review pending
Backtracking could not finish; replaced by a complete all-SAT enumeration (experiments/deg3_sat.py, python-sat, 71 s):
weight-4 words force 0/1 linear counts; every model then checked at all weights and for bijectivity. **200** gates of
degree <= 3, **136** with inverse degree <= 3 too; all 133 distinct gates from the earlier samples are among them.
All 136 (deg3_struct.py): one pair variable A moves by a fixed permutation and, for each A, the other variable B moves by
a permutation (112 with A unchanged, 24 with A permuted). So A carriers are never acted on and B carriers never act on
each other: **no two-way binding, for any number of carriers, at any onsite turn.** Predictions: gates beyond quartet
products exist 0.5 (see reviewer); one binds 0.2: not met. 3-carrier orbit tests of 133 sampled gates: none bound.
