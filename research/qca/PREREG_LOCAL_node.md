# Prereg: does any whole-node collision rule give bound interacting sets? (2026-12-24)

**Why.** Every one-end map fails (PREREG_LOCAL_family). The cloud's scorecard covers edge gates; this is not them.
**Family.** F_S = free step after S, S any bijective, 2O-covariant permutation of the occupation word of all 48
channels of one node that conserves N and P (P = sum of the three-step displacement). Contains the one-end family.
A lone slot's action is part of free motion (6 cases). Not Universe24.
**BOUND.** Returns up to translation, a word of >= 2 slots was changed in the period, and irreducible (no slot can be
removed leaving a smaller BOUND set plus a spectator).
**Method.** On-demand branching as in PREREG_LOCAL_family amendment (exact over the family for each start).
**Domain.** N=2: all one-node pairs (complete for two-body interaction, one per orbit). N=3: all one-node triples per
orbit, then pair + third slot at |x_i| <= 1 if the sample says it fits in 1 h.
**Controls.** Momentum dropped: must find BOUND sets. S = identity on multi-slot words: none. Any hit is replayed on
the array stepper.
**Prediction:** P(pass, N<=3) = 0.55. **Cap:** 1 h total; 20,000 branches per start, else reported unfinished.
A pass is a candidate rule for bound states, not a PHYSICS.md row, and needs a reviewer before any claim.
