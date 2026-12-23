# Prereg: smallest degree of a one-end momentum-exchange fix (2026-12-23)

New question, not a change to the cloud's degree-3 contract.
**Family.** S permutes the 8 bits at one edge end (the other end by covariance), conserves N and P, is covariant
under that end's stabiliser. Bijective by construction (binary orbit-image variables).
**Question.** Smallest integer-multilinear degree d of S - identity for which some S fills an empty (site, direction)
class, i.e. b does not move freely.
**Method.** MILP feasibility for d = 3, 4, ... 8; for a solution, verify bijection, covariance, N, P, b change, degree
of S and of its inverse by direct enumeration of all 256 words.
**Prediction.** d = 3 none (matches the 12-bit result); smallest d between 4 and 7.
**Cap.** Estimate 10 min, hard cap 20 min.

## Result (before review)
227 binary choices, 36 orbits. d <= 3: none. d <= 4: none. d <= 5: found; verified on all 256 words: bijective,
covariant, N and P conserved, degree 5, inverse degree 5, 192 words changed, 56 of them change b.
"None" at 3 and 4 is HiGHS (max fill 0 is optimal, identity feasible), not an exact certificate; brute force is too large
(3e18 maps). Prediction (d between 4 and 7) holds. Not checked: the variant law on a lattice.
