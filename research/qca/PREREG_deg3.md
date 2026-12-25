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
