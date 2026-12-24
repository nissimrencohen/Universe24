# Extra bits never interact with each other (capacity-scatter48). PC session, 2026-12-24. Reviewed (one subagent): holds, narrower wording
**Scope.** `model.sector_map` on prepared Boolean states, any L >= 3 and the infinite lattice. Not arbitrary Engine
(a,b,r) states, not other rules.
**Setup.** Central pair {g, zg}: u = OR, d = AND of the two bits. A quartet is two pairs, p at one end and p' at the
other. The blocking theorem: u moves by free flight, so every u-occupied pair is a "carrier" on a fixed free path.
## Statement
In one update, d moves between carriers by a permutation that depends **only on u**: in every quartet where both
carriers are present, swap their d values; otherwise d stays on its carrier.
## Proof
Weight 3 (both carriers present, d_p != d_p'): the quartet is held. The held place of p is the free destination of p',
so in carrier terms the two d values are swapped. Weight 4, or weight 2 with both carriers (d_p = d_p'): the quartet
moves; d stays on its carrier, and swapping two equal values is the same thing. One carrier only (weight 1 or 2): it
moves freely with its d. These are all cases. QED
## Consequences (wording after review)
For a fixed u history, each d follows a path set by u alone, so d's never bind or act on each other. u itself is free
transport and nothing acts on it. So **no set of carriers or d's is held together by mutual (two-way) interaction**, in
empty or filled space. u can still steer or localize a d (for example u = 1, where d does not move): that is one-way.
- "Union = union" holds for d added on **existing** carriers. A new bit that creates a carrier changes u, and so changes
  other d paths.
- It covers the uniform-background composite searches for every N and every B: a bound d set's drift is a member's
  lone velocity, because tagged paths are lone paths.

**Not said.** Nothing about waves, probabilities or other rules (changed gates can couple d to d).
**PHYSICS.md.** Narrows "massive bodies" and "material proper clocks" (no d-d binding or d-d composite period, also on
filled backgrounds). Closes no row. A short corollary of the blocking theorem; no earlier statement found in the repo.

## Check
`experiments/dlinear_check.py`: 1,800 updates of random states (L = 3,4,5, density 0.05-0.95): formula mismatch 0,
union mismatch 0. Reviewer's independent test: 0 mismatches, 120 states each at L = 3,4,5,6; one Engine step =
sector_map on prepared states (L = 3, 6 steps).
Reviewer's independent test: 0 mismatches, 120 states each at L = 3,4,5,6; one Engine step = sector_map on
prepared states (L = 3, 6 steps).
