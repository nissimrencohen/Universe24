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
## Consequences
1. d is linear on a given u: the evolution of a union of d sets is the union of their evolutions. Two d excitations
   never bind, scatter or exchange anything, on any background, for any number.
2. The law is a one-way cascade: u is free; u alone steers d; d (with u) changes only which member of a single-bit pair
   is set. Nothing acts back on u or on d from d.
3. So no body in this law can be held together by interaction, in empty **or filled** space. Any bound motion of two
   d's is two independent motions that happen to coincide. d carries no back-reaction on u.
**Not said.** One d on a patterned u can have a period or a speed below 1: that is motion on a background, not a
composite. Nothing here about waves, probabilities, or other rules (changed gates can couple d to d).
## Check
`experiments/dlinear_check.py`: 1,800 updates of random states (L = 3,4,5, density 0.05-0.95): formula mismatch 0,
union mismatch 0. Reviewer's independent test: 0 mismatches, 120 states each at L = 3,4,5,6; one Engine step =
sector_map on prepared states (L = 3, 6 steps).
